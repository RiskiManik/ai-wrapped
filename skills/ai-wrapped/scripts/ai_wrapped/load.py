"""Find JSON documents in any mix of files, folders, zips (with or without extension)
and zips nested inside zips, then parse them into conversations."""
import io
import json
import os
import zipfile

from .parsers import parse_document

# Large binaries (attachments, audio) are skipped without being decoded.
JSON_EXTS = (".json", ".txt", "")
MAX_DEPTH = 3


def _docs_from_bytes(name, data, depth):
    if zipfile.is_zipfile(io.BytesIO(data)):
        if depth < MAX_DEPTH:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for info in z.infolist():
                    if not info.is_dir():
                        yield from _docs_from_entry(info.filename, lambda i=info: z.read(i), depth + 1)
        return
    if os.path.splitext(name)[1].lower() not in JSON_EXTS:
        return
    try:
        yield name, json.loads(data.decode("utf-8-sig"))
    except (UnicodeDecodeError, ValueError):
        return


def _docs_from_entry(name, read, depth):
    ext = os.path.splitext(name)[1].lower()
    if ext in JSON_EXTS or ext == ".zip":
        yield from _docs_from_bytes(name, read(), depth)


def _read(path):
    with open(path, "rb") as fh:
        return fh.read()


def iter_documents(paths):
    for path in paths:
        if os.path.isdir(path):
            for root, _, files in os.walk(path):
                for f in sorted(files):
                    full = os.path.join(root, f)
                    yield from _docs_from_entry(f, lambda p=full: _read(p), 0)
        elif os.path.isfile(path):
            # A file given explicitly is always inspected, whatever its extension.
            yield from _docs_from_bytes(os.path.basename(path), _read(path), 0)
        else:
            raise FileNotFoundError(path)


def load_conversations(paths):
    """Return (conversations, report). Duplicates (same source + id) are kept once."""
    seen, convs = set(), []
    report = {"sources": {}, "documents": 0}
    for name, doc in iter_documents(paths):
        parsed = parse_document(name, doc)
        if parsed:
            report["documents"] += 1
        for c in parsed:
            key = (c["source"], c["id"])
            if key in seen:
                continue
            seen.add(key)
            convs.append(c)
            report["sources"][c["source"]] = report["sources"].get(c["source"], 0) + 1
    return convs, report
