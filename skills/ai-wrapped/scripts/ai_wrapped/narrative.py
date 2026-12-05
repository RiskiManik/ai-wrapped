"""Validate an agent-written narrative.json and merge it into stats.

The AI layer may relabel and group, but every number is recomputed here from
conversation ids, so counts always come from the user's data."""

SCHEMA = "ai-wrapped/narrative@1"
MAX_LINE = 140
MAX_LABEL = 40
POSTER_LABEL = 20  # the poster's topic column fits about this many characters
LINE_KEYS = ("cover", "first_chat", "minutes", "topics", "projects", "longest",
             "rhythm", "words", "persona", "poster", "late_night")
KNOWN = {"schema", "lang", "topics", "projects", "persona", "lines", "hide_ids", "sensitive_reviewed"}


def _text(v):
    """A string with no control characters (a stray \x01 renders as nothing, e.g. empty quotes)."""
    return isinstance(v, str) and not any(ord(c) < 32 or 127 <= ord(c) < 160 for c in v)


def _groups(items, known_ids, total, key, warnings):
    if not isinstance(items, list):
        warnings.append("%s: expected a list, ignored" % key)
        return None
    out = []
    for g in items:
        if not (isinstance(g, dict) and _text(g.get("label")) and isinstance(g.get("ids"), list)):
            warnings.append("%s: entry needs a 'label' string (no control characters) and an 'ids' list, skipped" % key)
            continue
        count = len(set(g["ids"]) & known_ids)
        if count:
            row = {"label": g["label"].strip()[:MAX_LABEL], "count": count}
            if key == "topics":
                row["share"] = round(count / total, 3) if total else 0.0
            out.append(row)
    out.sort(key=lambda r: -r["count"])
    if key == "topics":
        # shortcut: character count stands in for rendered width; the poster cut a 21-char label in practice
        for r in out[:3]:
            if len(r["label"]) > POSTER_LABEL:
                warnings.append("topics: label '%s' is over %d characters and may be cut on the poster (top 3)"
                                % (r["label"], POSTER_LABEL))
    return out[:5]


def apply_narrative(stats, narrative, known_ids):
    """Return (stats, warnings). Raises ValueError if narrative is not a JSON object."""
    if not isinstance(narrative, dict):
        raise ValueError("narrative.json must be a JSON object")
    warnings = ["unknown field '%s' ignored" % k for k in narrative if k not in KNOWN]
    if narrative.get("schema", SCHEMA) != SCHEMA:
        warnings.append("schema '%s' is not %s; reading it anyway" % (narrative["schema"], SCHEMA))
    total = stats["totals"]["conversations"]

    for key in ("topics", "projects"):
        if key in narrative:
            groups = _groups(narrative[key], known_ids, total, key, warnings)
            if groups is not None:
                stats[key] = groups

    p = narrative.get("persona")
    if p is not None:
        if isinstance(p, dict) and _text(p.get("title")) and _text(p.get("blurb")):
            stats["persona"].update(source="ai", title=p["title"][:MAX_LABEL], blurb=p["blurb"][:MAX_LINE])
        else:
            warnings.append("persona: needs 'title' and 'blurb' strings without control characters, ignored")

    lines = {}
    raw = narrative.get("lines", {})
    if not isinstance(raw, dict):
        warnings.append("lines: expected an object, ignored")
        raw = {}
    for k, v in raw.items():
        if k not in LINE_KEYS or not _text(v):
            warnings.append("lines.%s: unknown key, not a string or has control characters, ignored" % k)
            continue
        if len(v) > MAX_LINE:
            warnings.append("lines.%s: longer than %d characters, truncated" % (k, MAX_LINE))
        lines[k] = v[:MAX_LINE]
    stats["lines"] = lines

    hide = narrative.get("hide_ids", [])
    if isinstance(hide, list):
        for key in ("first_chat", "longest", "late_night"):
            if stats.get(key) and stats[key]["id"] in hide:
                stats[key]["title"] = None
    else:
        warnings.append("hide_ids: expected a list, ignored")
    return stats, warnings
