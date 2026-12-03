"""Gemini Apps "My Activity" (Google Takeout): a flat JSON list, one entry per prompt, no chat
grouping: [{header, title: "<verb> <prompt>", time, safeHtmlItem: [{html}], products, ...}].
Entries are grouped into sessions by time gap, so "conversations" here are estimated sessions."""
import html
import re

SESSION_GAP_S = 30 * 60
# Title prefixes that mean "the user typed this" (Indonesian and English Takeout).
PROMPT_PREFIXES = ("Meminta ", "Prompted ")
_TAG = re.compile(r"<[^>]+>")


def detect(name, doc):
    if not isinstance(doc, list) or not doc:
        return False
    head = [e for e in doc[:5] if isinstance(e, dict)]
    return bool(head) and all(
        "Gemini" in str(e.get("header", "")) and "time" in e and "title" in e for e in head)


def _strip_html(s):
    return html.unescape(_TAG.sub(" ", re.sub(r"<(br|/p|/li|/div)[^>]*>", "\n", s))).strip()


def parse(doc):
    from . import iso_to_utc
    entries = []
    for e in doc:
        if not isinstance(e, dict):
            continue
        ts = iso_to_utc(e.get("time"))
        title = e.get("title") or ""
        prefix = next((p for p in PROMPT_PREFIXES if title.startswith(p)), None)
        if ts is None or prefix is None:
            continue  # not a typed prompt (image creation, app use...)
        items = e.get("safeHtmlItem") or []
        reply = _strip_html(items[0].get("html") or "") if items and isinstance(items[0], dict) else ""
        entries.append((ts, title[len(prefix):].strip(), reply))
    entries.sort(key=lambda x: x[0])  # Takeout lists newest first

    sessions = []
    for ts, prompt, reply in entries:
        if not sessions or (ts - sessions[-1][-1][0]).total_seconds() > SESSION_GAP_S:
            sessions.append([])
        sessions[-1].append((ts, prompt, reply))

    out = []
    for s in sessions:
        msgs = []
        for ts, prompt, reply in s:
            msgs.append({"role": "user", "ts": ts, "text": prompt})
            if reply:
                msgs.append({"role": "assistant", "ts": ts, "text": reply})
        # The "title" is the start of the user's first prompt; keep only its first line.
        first = s[0][1].split("\n", 1)[0].strip()
        out.append({
            "id": "gemini-activity-" + s[0][0].strftime("%Y%m%dT%H%M%S"),
            "source": "gemini-activity",
            "title": first if len(first) <= 60 else first[:57] + "...",
            "created_at": s[0][0],
            "project": None,
            "messages": msgs,
        })
    return out
