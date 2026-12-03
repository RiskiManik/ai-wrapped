"""Gemini in Google Workspace (Takeout): one JSON object per conversation_<ts>.txt file,
{title, creation_time, conversation_turns[{user_turn|system_turn}]}. Format is undocumented;
inferred from a real sample (docs/research.md section 7c)."""


def detect(name, doc):
    return isinstance(doc, dict) and isinstance(doc.get("conversation_turns"), list)


def parse(doc):
    from . import iso_to_utc
    msgs = []
    for t in doc["conversation_turns"]:
        if not isinstance(t, dict):
            continue
        if "user_turn" in t:
            u = t["user_turn"] or {}
            msgs.append({"role": "user", "ts": iso_to_utc(u.get("turn_last_modified")),
                         "text": u.get("prompt") or ""})
        elif "system_turn" in t:
            s = t["system_turn"] or {}
            text = "\n".join(x.get("data", "") for x in s.get("text") or [] if isinstance(x, dict))
            msgs.append({"role": "assistant", "ts": iso_to_utc(s.get("turn_last_modified")), "text": text})
    created = iso_to_utc(doc.get("creation_time"))
    return [{
        "id": "gemini-" + (doc.get("creation_time") or doc.get("title") or ""),
        "source": "gemini-workspace",
        "title": doc.get("title") or "",
        "created_at": created or (msgs[0]["ts"] if msgs else None),
        "project": None,
        "messages": msgs,
    }]
