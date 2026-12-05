import copy
import unittest

from ai_wrapped.narrative import MAX_LINE, apply_narrative

STATS = {
    "totals": {"conversations": 4},
    "first_chat": {"id": "a", "title": "Rahasia", "date": "2026-01-01", "time": "08:00"},
    "longest": {"id": "b", "title": "Panjang", "messages": 9, "words": 99, "date": "2026-02-01"},
    "late_night": None,
    "topics": [{"label": "python", "count": 2, "share": 0.5}],
    "projects": [],
    "persona": {"id": "explorer", "source": "rules"},
}
IDS = {"a", "b", "c", "d"}


def apply(narr):
    return apply_narrative(copy.deepcopy(STATS), narr, IDS)


class Narrative(unittest.TestCase):
    def test_topic_counts_are_recomputed_from_ids(self):
        s, _ = apply({"topics": [{"label": "Kerja", "ids": ["a", "b", "zz"]},
                                 {"label": "Masak", "ids": ["c", "d", "a"]},
                                 {"label": "Kosong", "ids": ["zz"]}]})
        self.assertEqual(s["topics"], [{"label": "Kerja", "count": 2, "share": 0.5},
                                       {"label": "Masak", "count": 3, "share": 0.75}][::-1])

    def test_persona_and_lines(self):
        s, _ = apply({"persona": {"title": "Si Penjelajah", "blurb": "Kamu suka coba-coba."},
                      "lines": {"cover": "Halo!", "unknown_slide": "x"}})
        self.assertEqual(s["persona"], {"id": "explorer", "source": "ai",
                                        "title": "Si Penjelajah", "blurb": "Kamu suka coba-coba."})
        self.assertEqual(s["lines"], {"cover": "Halo!"})

    def test_long_line_is_truncated_with_warning(self):
        s, warnings = apply({"lines": {"cover": "x" * (MAX_LINE + 10)}})
        self.assertEqual(len(s["lines"]["cover"]), MAX_LINE)
        self.assertTrue(any("cover" in w for w in warnings))

    def test_long_topic_label_warns_for_poster(self):
        _, warnings = apply({"topics": [{"label": "Prompt, logo & desain", "ids": ["a"]}]})
        self.assertTrue(any("poster" in w for w in warnings))
        _, warnings = apply({"topics": [{"label": "Website & WordPress", "ids": ["a"]}]})
        self.assertEqual(warnings, [])

    def test_hide_ids_removes_titles(self):
        s, _ = apply({"hide_ids": ["a"]})
        self.assertIsNone(s["first_chat"]["title"])
        self.assertEqual(s["longest"]["title"], "Panjang")

    def test_bad_types_are_ignored_with_warnings(self):
        s, warnings = apply({"topics": "bukan list", "persona": 5, "extra": 1})
        self.assertEqual(s["topics"], STATS["topics"])
        self.assertEqual(s["persona"], STATS["persona"])
        self.assertGreaterEqual(len(warnings), 3)

    def test_control_characters_are_rejected_with_warnings(self):
        # an agent's Python re.sub("“\1”") without a raw string writes \x01, which renders as empty quotes
        s, warnings = apply({"persona": {"title": "Mandor", "blurb": "Kamu buka dengan “\x01”."},
                             "lines": {"cover": "Dibuka dengan “\x01”.", "words": "“data” juara."},
                             "topics": [{"label": "Ker\x01ja", "ids": ["a"]}]})
        self.assertEqual(s["lines"], {"words": "“data” juara."})
        self.assertEqual(s["persona"], STATS["persona"])
        self.assertEqual(s["topics"], [])
        self.assertTrue(all(any(k in w for w in warnings) for k in ("lines.cover", "persona", "topics")))

    def test_non_object_raises(self):
        with self.assertRaises(ValueError):
            apply(["not", "an", "object"])


if __name__ == "__main__":
    unittest.main()
