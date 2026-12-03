"""Claude.ai export: conversations.json is a list of {uuid, name, created_at, chat_messages[]}."""
from datetime import datetime, timezone

ROLES = {"human": "user", "assistant": "assistant"}
_MIN = datetime.min.replace(tzinfo=timezone.utc)


def detect(name, doc):
    return isinstance(doc, list) and any(isinstance(c, dict) and "chat_messages" in c for c in doc[:5])


def _text(m):
    if m.get("text"):
        return m["text"]
    blocks = m.get("content") or []
    return "\n".join(b.get("text", "") for b in blocks if isinstance(b, dict) and b.get("type") == "text")


def parse(doc):
    from . import iso_to_utc
    out = []
    for c in doc:
        if not isinstance(c, dict):
            continue
        msgs = []
        for m in c.get("chat_messages") or []:
            role = ROLES.get(m.get("sender"))
            if role:
                msgs.append({"role": role, "ts": iso_to_utc(m.get("created_at")), "text": _text(m)})
        # Exports are not guaranteed to be chronological.
        msgs.sort(key=lambda m: m["ts"] or _MIN)
        project = c.get("project")
        out.append({
            "id": c.get("uuid"),
            "source": "claude",
            "title": c.get("name") or "",
            "created_at": iso_to_utc(c.get("created_at")) or (msgs[0]["ts"] if msgs else None),
            "project": project.get("name") if isinstance(project, dict) else None,
            "messages": msgs,
        })
    return out
