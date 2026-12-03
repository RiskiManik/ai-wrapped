"""ChatGPT export: conversations.json / conversations-NNN.json, each a list of
{id, title, create_time, current_node, mapping{node: {parent, message}}}."""

TEXT_TYPES = {"text", "multimodal_text"}


def detect(name, doc):
    return isinstance(doc, list) and any(isinstance(c, dict) and "mapping" in c for c in doc[:5])


def _thread(c):
    """Walk current_node -> root so edited/regenerated branches are ignored."""
    mapping = c.get("mapping") or {}
    node_id = c.get("current_node")
    path, seen = [], set()
    while node_id and node_id in mapping and node_id not in seen:
        seen.add(node_id)
        path.append(mapping[node_id])
        node_id = mapping[node_id].get("parent")
    return reversed(path)


def parse(doc):
    from . import epoch_to_utc
    out = []
    for c in doc:
        if not isinstance(c, dict):
            continue
        msgs = []
        for node in _thread(c):
            m = node.get("message")
            if not m:
                continue
            role = (m.get("author") or {}).get("role")
            content = m.get("content") or {}
            meta = m.get("metadata") or {}
            if role not in ("user", "assistant") or content.get("content_type") not in TEXT_TYPES:
                continue
            if m.get("recipient", "all") != "all" or meta.get("is_visually_hidden_from_conversation"):
                continue
            text = "\n".join(p for p in content.get("parts") or [] if isinstance(p, str)).strip()
            if text:
                msgs.append({"role": role, "ts": epoch_to_utc(m.get("create_time")), "text": text})
        out.append({
            "id": c.get("conversation_id") or c.get("id"),
            "source": "chatgpt",
            "title": c.get("title") or "",
            "created_at": epoch_to_utc(c.get("create_time")) or (msgs[0]["ts"] if msgs else None),
            "project": None,
            "messages": msgs,
        })
    return out
