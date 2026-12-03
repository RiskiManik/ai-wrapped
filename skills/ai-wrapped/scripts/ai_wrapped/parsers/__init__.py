"""Parsers turn one decoded JSON document into a list of conversations.

Internal format (one dict per conversation):
    {"id", "source", "title", "created_at": aware UTC datetime, "project": str|None,
     "messages": [{"role": "user"|"assistant", "ts": aware UTC datetime|None, "text": str}]}

To add a source: write parsers/<name>.py with detect(name, doc) and parse(doc),
then add it to PARSERS below.
"""
from datetime import datetime, timezone

from . import chatgpt, claude, gemini_activity, gemini_workspace

PARSERS = [claude, chatgpt, gemini_workspace, gemini_activity]


def parse_document(name, doc):
    if isinstance(doc, dict) and isinstance(doc.get("data_files"), list):
        files = [f.get("filename", "?") for f in doc["data_files"]
                 if f.get("category") in ("conversations", "projects")]
        raise ValueError(
            "%s is a Claude export manifest, not chat data. Download these files from the "
            "export email/links and pass them (or their folder) instead: %s" % (name, ", ".join(files)))
    for p in PARSERS:
        if p.detect(name, doc):
            return p.parse(doc)
    return []


def iso_to_utc(s):
    """Parse an ISO-8601 string (with Z or offset) into an aware UTC datetime, or None."""
    if not s or not isinstance(s, str):
        return None
    s = s.strip().replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        # Python < 3.11 only accepts 3 or 6 fraction digits; normalise to 6.
        head, sep, frac = s.partition(".")
        if not sep:
            return None
        digits = "".join(c for c in frac if c.isdigit())
        rest = frac[len(digits):]
        try:
            dt = datetime.fromisoformat("%s.%s%s" % (head, (digits + "000000")[:6], rest))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def epoch_to_utc(t):
    if isinstance(t, (int, float)) and t > 0:
        return datetime.fromtimestamp(t, tz=timezone.utc)
    return None
