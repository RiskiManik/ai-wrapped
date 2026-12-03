"""Write a synthetic Claude-style export for demos and screenshots. Every name, title and
message here is invented.

usage: py -3 examples/synthetic_export.py OUT.json [--sparse] [--long]
--long stretches titles and project names to test text fitting.
"""
import json
import os
import random
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from tests.fixtures import claude_export  # noqa: E402

LOCAL = timezone(timedelta(hours=7))
# (title, project, words the user tends to type in that chat)
CHATS = [
    ("Revisi bab 2 skripsi", "Skripsi", "skripsi revisi paragraf sitasi rangkum"),
    ("Rangkuman jurnal machine learning", "Skripsi", "skripsi jurnal rangkum dataset akurasi"),
    ("Email ke dosen pembimbing", "Skripsi", "dosen email sopan revisi jadwal"),
    ("Debug login React", None, "react error login token deploy"),
    ("Fix error deploy vercel", None, "deploy error vercel build react"),
    ("Ide konten jualan kopi", "Toko Kopi", "kopi caption konten promo reels"),
    ("Caption Instagram kopi susu", "Toko Kopi", "kopi caption promo diskon pelanggan"),
    ("Hitung HPP kopi literan", "Toko Kopi", "kopi harga modal margin literan"),
    ("Latihan kanji N4", "Belajar Jepang", "kanji hiragana latihan kalimat partikel"),
    ("Belajar pandas groupby", None, "pandas dataframe groupby kolom dataset"),
    ("Resep rendang padang", None, "rendang santan bumbu resep masak"),
    ("Rencana liburan ke Bali", None, "bali itinerary pantai budget hotel"),
]
MONTH_WEIGHT = [6, 3, 5, 6, 7, 8, 7, 8, 9, 12, 10, 4]
HOUR_WEIGHT = [5, 3, 1, 0, 0, 0, 0, 1, 2, 3, 4, 4, 3, 4, 5, 5, 4, 4, 5, 7, 9, 12, 14, 10]


def build(sparse=False, long=False):
    rnd = random.Random(2026)
    n = 14 if sparse else 430
    convs = []
    for i in range(n):
        title, project, vocab = rnd.choice(CHATS)
        if long:
            title += " untuk dikumpulkan besok pagi sebelum jam delapan"
            project = project and project + " dan Usaha Sampingan Keluarga"
        month = 9 if sparse else rnd.choices(range(12), MONTH_WEIGHT)[0]
        day = rnd.randint(1, 28)
        hour = rnd.choice([10, 13, 15]) if sparse else rnd.choices(range(24), HOUR_WEIGHT)[0]
        start = datetime(2026, month + 1, day, hour, rnd.randint(0, 59), tzinfo=LOCAL)
        turns = 90 if i == 7 else rnd.randint(1, 12)
        convs.append((start, title, None if sparse else project, vocab.split(), turns))
    if not sparse:
        convs.append((datetime(2026, 1, 2, 8, 14, tzinfo=LOCAL), "Resolusi tahun baru", None,
                      "resolusi target olahraga tabungan".split(), 4))
        convs.append((datetime(2026, 10, 17, 3, 12, tzinfo=LOCAL), "Kenapa build gagal terus", None,
                      "deploy error build gagal".split(), 6))

    out = []
    for i, (start, title, project, vocab, turns) in enumerate(sorted(convs, key=lambda c: c[0])):
        t, msgs = start, []
        for _ in range(turns):
            words = [rnd.choice(vocab) for _ in range(rnd.randint(6, 40))]
            msgs.append(("human", t, "tolong " + " ".join(words)))
            t += timedelta(minutes=rnd.randint(1, 4))
            msgs.append(("assistant", t, "oke " * rnd.randint(40, 160)))
            t += timedelta(minutes=rnd.randint(1, 6))
        iso = [(s, ts.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000000Z"), x) for s, ts, x in msgs]
        conv = claude_export([("synthetic-%04d" % i, title, iso)])[0]
        conv["project"] = {"name": project} if project else None
        out.append(conv)
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(build("--sparse" in sys.argv, "--long" in sys.argv), f)
