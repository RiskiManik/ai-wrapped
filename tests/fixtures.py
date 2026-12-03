"""Synthetic export builders. All data here is invented."""
import io
import json
import zipfile


def claude_export(convs):
    """convs: list of (uuid, name, [(sender, iso_ts, text), ...])"""
    return [
        {
            "uuid": cid,
            "name": name,
            "created_at": msgs[0][1] if msgs else "2026-01-01T00:00:00.000000Z",
            "updated_at": msgs[-1][1] if msgs else "2026-01-01T00:00:00.000000Z",
            "account": {"uuid": "acc-1"},
            "chat_messages": [
                {"uuid": "%s-m%d" % (cid, i), "sender": s, "created_at": ts, "updated_at": ts,
                 "text": text, "attachments": [], "files": []}
                for i, (s, ts, text) in enumerate(msgs)
            ],
        }
        for cid, name, msgs in convs
    ]


def chatgpt_conversation(cid, title, msgs, branch=None):
    """msgs: list of (role, epoch, text). branch: optional (role, epoch, text) added
    as a sibling of the last message that is NOT on the current path."""
    mapping = {"root": {"id": "root", "parent": None, "children": [], "message": None}}
    parent = "root"
    for i, (role, t, text) in enumerate(msgs):
        nid = "n%d" % i
        mapping[nid] = {
            "id": nid, "parent": parent, "children": [],
            "message": {"id": nid, "author": {"role": role}, "create_time": t,
                        "content": {"content_type": "text", "parts": [text]},
                        "recipient": "all", "metadata": {}},
        }
        mapping[parent]["children"].append(nid)
        parent = nid
    current = parent
    if branch:
        role, t, text = branch
        sib_parent = mapping[parent]["parent"]
        mapping["b"] = {"id": "b", "parent": sib_parent, "children": [],
                        "message": {"id": "b", "author": {"role": role}, "create_time": t,
                                    "content": {"content_type": "text", "parts": [text]},
                                    "recipient": "all", "metadata": {}}}
        mapping[sib_parent]["children"].append("b")
    return {"id": cid, "conversation_id": cid, "title": title,
            "create_time": msgs[0][1] if msgs else None, "update_time": None,
            "current_node": current, "mapping": mapping}


def gemini_workspace(title, created, turns):
    """turns: list of (kind, iso_ts, text) with kind 'user' or 'model'."""
    out = []
    for i, (kind, ts, text) in enumerate(turns):
        if kind == "user":
            out.append({"user_turn": {"prompt": text, "turn_index": i, "turn_last_modified": ts}})
        else:
            out.append({"system_turn": {"text": [{"data": text}], "citations": [],
                                        "turn_index": i, "turn_last_modified": ts}})
    return {"title": title, "creation_time": created, "last_modification_time": created,
            "conversation_turns": out}


def gemini_activity(entries):
    """entries: list of (iso_ts, prompt, reply_html), in Takeout order (newest first)."""
    return [{"header": "Aplikasi Gemini", "title": "Meminta " + p, "time": ts,
             "products": ["Gemini Apps"], "activityControls": ["Aktivitas Aplikasi Gemini"],
             "safeHtmlItem": [{"html": r}] if r else []} for ts, p, r in entries]


def zip_bytes(files):
    """files: dict name -> str|bytes|dict/list (json)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, data in files.items():
            if isinstance(data, (dict, list)):
                data = json.dumps(data)
            z.writestr(name, data)
    return buf.getvalue()
