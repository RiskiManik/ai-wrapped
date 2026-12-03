"""Command line: export(s) -> stats.json / titles.json -> ai-wrapped.html."""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

from . import __version__
from .load import load_conversations
from .narrative import apply_narrative
from .render import render_html
from .stats import build_titles, compute_stats

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets")


def _tz(value):
    m = re.fullmatch(r"([+-])(\d{1,2}):?(\d{2})?", value.strip())
    if not m or int(m.group(2)) > 14:
        raise argparse.ArgumentTypeError("use an offset like +07:00 or -05:00")
    delta = timedelta(hours=int(m.group(2)), minutes=int(m.group(3) or 0))
    return timezone(-delta if m.group(1) == "-" else delta)


def _parser():
    p = argparse.ArgumentParser(prog="wrapped.py", description="Build a yearly AI chat recap from export files.")
    p.add_argument("inputs", nargs="+", help="export .zip files, folders or .json files (any mix)")
    p.add_argument("--year", type=int, default=datetime.now().year)
    p.add_argument("--tz", type=_tz, default=None, help="UTC offset, e.g. +07:00 (default: this computer's)")
    p.add_argument("--lang", choices=["id", "en"], default="id")
    p.add_argument("--name", help="name shown on the cover")
    p.add_argument("--anon", action="store_true", help="hide name and chat titles")
    p.add_argument("--exclude-words", default="", help="comma-separated words to leave out of the word list")
    p.add_argument("--narrative", help="narrative.json written by an AI agent (optional)")
    p.add_argument("--out", default="ai-wrapped.html")
    p.add_argument("--stats-out", help="also write stats.json here")
    p.add_argument("--titles-out", help="also write titles.json (input for an AI agent) here")
    p.add_argument("--version", action="version", version=__version__)
    return p


def _write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _read_json(path):
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def main(argv=None):
    args = _parser().parse_args(argv)
    tz = args.tz or datetime.now().astimezone().tzinfo
    try:
        convs, report = load_conversations(args.inputs)
    except (ValueError, FileNotFoundError, OSError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2

    stats = compute_stats(convs, args.year, tz, name=args.name, anon=args.anon, lang=args.lang,
                          exclude_words=[w.strip() for w in args.exclude_words.split(",") if w.strip()])
    if not stats["totals"]["conversations"]:
        found = ", ".join("%s: %d" % kv for kv in report["sources"].items()) or "none"
        print("error: no conversations in %d (conversations found in the input: %s)" % (args.year, found),
              file=sys.stderr)
        return 1

    titles = build_titles(convs, args.year, tz)
    stats["lines"] = {}
    if args.narrative:
        try:
            stats, warnings = apply_narrative(stats, _read_json(args.narrative),
                                              {c["id"] for c in titles["conversations"]})
        except (ValueError, OSError) as e:
            print("error: narrative: %s" % e, file=sys.stderr)
            return 2
        for w in warnings:
            print("warning: narrative: %s" % w, file=sys.stderr)

    if args.titles_out:
        _write_json(args.titles_out, titles)
    if args.stats_out:
        _write_json(args.stats_out, stats)
    with open(os.path.join(ASSETS, "template.html"), encoding="utf-8") as f:
        template = f.read()
    html = render_html(template, stats, _read_json(os.path.join(ASSETS, "i18n", args.lang + ".json")))
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(html)

    t = stats["totals"]
    # Numbers only: chat content is never printed.
    print("%d conversations, %d messages, ~%d minutes (estimate) in %d -> %s" % (
        t["conversations"], t["messages_user"] + t["messages_ai"], t["minutes_est"], args.year, args.out))
    return 0
