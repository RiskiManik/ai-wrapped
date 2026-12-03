import unittest
from datetime import datetime, timedelta, timezone

from ai_wrapped.stats import build_titles, compute_stats

WIB = timezone(timedelta(hours=7))


def conv(cid, title, msgs, source="claude", project=None):
    """msgs: list of (role, 'YYYY-MM-DD HH:MM' in UTC, text)."""
    ms = [{"role": r, "ts": datetime.strptime(t, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc), "text": x}
          for r, t, x in msgs]
    return {"id": cid, "source": source, "title": title, "project": project,
            "created_at": ms[0]["ts"] if ms else None, "messages": ms}


class YearAndTimezone(unittest.TestCase):
    def test_messages_are_assigned_to_local_year(self):
        convs = [conv("a", "A", [("user", "2025-12-31 20:00", "halo"),      # 2026-01-01 03:00 WIB
                                 ("assistant", "2025-12-31 20:01", "hai")]),
                 conv("b", "B", [("user", "2026-12-31 18:00", "x")])]       # 2027-01-01 WIB
        s = compute_stats(convs, 2026, WIB)
        self.assertEqual(s["totals"]["conversations"], 1)
        self.assertEqual((s["totals"]["messages_user"], s["totals"]["messages_ai"]), (1, 1))
        self.assertEqual(s["first_chat"], {"id": "a", "title": "A", "date": "2026-01-01", "time": "03:00"})
        self.assertEqual(s["tz"], "+07:00")


class Totals(unittest.TestCase):
    def test_words_count_both_sides(self):
        s = compute_stats([conv("a", "A", [("user", "2026-03-01 01:00", "satu dua tiga"),
                                           ("assistant", "2026-03-01 01:01", "empat lima")])], 2026, WIB)
        self.assertEqual((s["totals"]["words_user"], s["totals"]["words_ai"]), (3, 2))

    def test_minutes_estimate_splits_sessions_on_30_minute_gaps(self):
        s = compute_stats([conv("a", "A", [("user", "2026-03-01 03:00", "a"), ("assistant", "2026-03-01 03:10", "b"),
                                           ("user", "2026-03-01 03:20", "c"),
                                           ("user", "2026-03-01 08:00", "d")])], 2026, WIB)
        self.assertEqual(s["totals"]["minutes_est"], 21)  # 20-min session + 1-min floor
        self.assertEqual(s["totals"]["minutes_method"], "sessions-v1")


class Rhythm(unittest.TestCase):
    def setUp(self):
        days = ["2026-01-01 02:00", "2026-01-02 02:00", "2026-01-03 02:00", "2026-01-05 13:00", "2026-01-05 13:05"]
        self.s = compute_stats([conv("a", "A", [("user", d, "x") for d in days])], 2026, WIB)

    def test_active_days_and_longest_streak(self):
        self.assertEqual(self.s["totals"]["active_days"], 4)
        self.assertEqual(self.s["rhythm"]["longest_streak"], {"days": 3, "start": "2026-01-01", "end": "2026-01-03"})

    def test_histograms_use_local_time(self):
        r = self.s["rhythm"]
        self.assertEqual(r["by_hour"][9], 3)        # 02:00 UTC -> 09:00 WIB
        self.assertEqual(r["fav_hour"], 9)
        self.assertEqual(r["by_month"][0], 5)
        self.assertEqual(r["busiest_month"], 0)
        self.assertEqual(sum(r["by_weekday"]), 5)
        self.assertEqual(r["busiest_weekday"], 0)    # 2026-01-05 is a Monday (2 msgs)


class Highlights(unittest.TestCase):
    def test_longest_conversation_by_messages(self):
        convs = [conv("a", "Pendek", [("user", "2026-02-01 01:00", "x")]),
                 conv("b", "Panjang", [("user", "2026-02-02 01:00", "x"), ("assistant", "2026-02-02 01:01", "y z")])]
        s = compute_stats(convs, 2026, WIB)
        self.assertEqual(s["longest"], {"id": "b", "title": "Panjang", "messages": 2, "words": 3, "date": "2026-02-02"})

    def test_late_night_is_latest_time_between_midnight_and_five(self):
        convs = [conv("a", "Malam", [("user", "2026-02-01 18:30", "x")]),     # 01:30 WIB
                 conv("b", "Subuh", [("user", "2026-02-02 20:45", "x")]),     # 03:45 WIB
                 conv("c", "Siang", [("user", "2026-02-03 05:00", "x")])]     # 12:00 WIB
        self.assertEqual(compute_stats(convs, 2026, WIB)["late_night"],
                         {"id": "b", "title": "Subuh", "date": "2026-02-03", "time": "03:45"})

    def test_late_night_absent_when_no_night_messages(self):
        self.assertIsNone(compute_stats([conv("c", "S", [("user", "2026-02-03 05:00", "x")])], 2026, WIB)["late_night"])


class WordsTopicsPersona(unittest.TestCase):
    def test_top_words_only_from_user_and_filtered(self):
        convs = [conv("a", "A", [
            ("user", "2026-02-01 01:00", "Tolong bantu debugging kode python yang error, debugging lagi ya"),
            ("user", "2026-02-01 01:05", "cek https://contoh.dev dan email saya@contoh.dev 12345 python"),
            ("assistant", "2026-02-01 01:06", "python python python python")])]
        words = compute_stats(convs, 2026, WIB, exclude_words=["error"])["top_words"]
        self.assertEqual(words[:2], [{"word": "debugging", "count": 2}, {"word": "python", "count": 2}])
        flat = [w["word"] for w in words]
        for banned in ("yang", "dan", "https", "contoh", "saya", "12345", "error", "ya"):
            self.assertNotIn(banned, flat)

    def test_pasted_code_is_left_out_of_top_words(self):
        convs = [conv("a", "A", [("user", "2026-02-01 01:00",
                                  "kenapa skripsi gagal?\n```python\nimport os\ndef main():\n    return self\n```\n"
                                  "lihat `const value` juga, skripsi lagi")])]
        flat = [w["word"] for w in compute_stats(convs, 2026, WIB)["top_words"]]
        self.assertEqual(flat[0], "skripsi")
        for code in ("import", "def", "main", "return", "self", "const", "value", "python"):
            self.assertNotIn(code, flat)

    def test_generic_title_verbs_are_not_topics(self):
        convs = [conv(str(i), t, [("user", "2026-02-0%d 01:00" % (i + 1), "x")])
                 for i, t in enumerate(["Membuat website toko", "Membuat logo toko", "Fix bug using React"])]
        labels = [t["label"] for t in compute_stats(convs, 2026, WIB)["topics"]]
        self.assertEqual(labels[0], "toko")
        for verb in ("membuat", "fix", "using"):
            self.assertNotIn(verb, labels)

    def test_topics_from_title_keywords(self):
        convs = [conv(str(i), t, [("user", "2026-02-0%d 01:00" % (i + 1), "x")])
                 for i, t in enumerate(["Belajar Python dasar", "Error Python di Windows", "Resep rendang"])]
        topics = compute_stats(convs, 2026, WIB)["topics"]
        self.assertEqual(topics[0], {"label": "python", "count": 2, "share": 0.667})

    def test_projects_counted_when_present(self):
        convs = [conv("a", "A", [("user", "2026-02-01 01:00", "x")], project="Skripsi"),
                 conv("b", "B", [("user", "2026-02-02 01:00", "x")])]
        self.assertEqual(compute_stats(convs, 2026, WIB)["projects"], [{"label": "Skripsi", "count": 1}])

    def test_night_owl_persona(self):
        convs = [conv("a", "A", [("user", "2026-02-01 16:00", "x"), ("user", "2026-02-02 16:00", "x"),
                                 ("user", "2026-02-03 03:00", "x")])]   # 23:00, 23:00, 10:00 WIB
        self.assertEqual(compute_stats(convs, 2026, WIB)["persona"], {"id": "night-owl", "source": "rules"})


class Privacy(unittest.TestCase):
    def test_anonymous_mode_drops_name_and_titles(self):
        s = compute_stats([conv("a", "Rahasia", [("user", "2026-02-01 18:30", "x")])], 2026, WIB,
                          name="Sari", anon=True)
        self.assertEqual(s["user"], {"display_name": None, "anonymous": True})
        for key in ("first_chat", "longest", "late_night"):
            self.assertIsNone(s[key]["title"])

    def test_name_is_kept_when_not_anonymous(self):
        s = compute_stats([conv("a", "A", [("user", "2026-02-01 01:00", "x")])], 2026, WIB, name="Sari")
        self.assertEqual(s["user"], {"display_name": "Sari", "anonymous": False})

    def test_titles_file_has_no_message_text(self):
        t = build_titles([conv("a", "Judul", [("user", "2026-02-01 01:00", "isi rahasia")])], 2026, WIB)
        self.assertEqual(t["conversations"], [{"id": "a", "title": "Judul", "date": "2026-02-01",
                                               "messages": 1, "source": "claude", "project": None}])
        self.assertNotIn("isi rahasia", str(t))


class Empty(unittest.TestCase):
    def test_no_conversations_in_year(self):
        s = compute_stats([conv("a", "A", [("user", "2024-02-01 01:00", "x")])], 2026, WIB)
        self.assertEqual(s["totals"]["conversations"], 0)
        self.assertIsNone(s["first_chat"])
        self.assertEqual(s["rhythm"]["longest_streak"]["days"], 0)


if __name__ == "__main__":
    unittest.main()
