import contextlib
import io
import json
import os
import tempfile
import unittest

from tests.fixtures import claude_export, zip_bytes
from ai_wrapped.cli import main
from ai_wrapped.render import render_html

EXPORT = claude_export([
    ("c1", "Belajar Python", [("human", "2026-03-01T01:00:00Z", "halo python"),
                              ("assistant", "2026-03-01T01:02:00Z", "halo juga")]),
    ("c2", "Resep </script> rendang", [("human", "2026-04-01T13:00:00Z", "resep rendang")]),
])


class Cli(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.zip = self.path("export.zip")
        with open(self.zip, "wb") as f:
            f.write(zip_bytes({"conversations.json": EXPORT}))

    def tearDown(self):
        self.tmp.cleanup()

    def path(self, name):
        return os.path.join(self.tmp.name, name)

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_builds_html_stats_and_titles(self):
        code, out, _ = self.run_cli(self.zip, "--year", "2026", "--tz", "+07:00", "--name", "Sari",
                                    "--out", self.path("w.html"), "--stats-out", self.path("s.json"),
                                    "--titles-out", self.path("t.json"))
        self.assertEqual(code, 0)
        with open(self.path("s.json"), encoding="utf-8") as f:
            stats = json.load(f)
        self.assertEqual(stats["totals"]["conversations"], 2)
        self.assertEqual(stats["user"]["display_name"], "Sari")
        with open(self.path("t.json"), encoding="utf-8") as f:
            self.assertEqual(len(json.load(f)["conversations"]), 2)
        with open(self.path("w.html"), encoding="utf-8") as f:
            html = f.read()
        self.assertIn('"conversations": 2', html)
        self.assertNotIn("</script> rendang", html)   # title cannot break out of the data block
        self.assertIn("2 conversations", out)           # summary line, numbers only

    def test_narrative_is_applied(self):
        with open(self.path("n.json"), "w", encoding="utf-8") as f:
            json.dump({"schema": "ai-wrapped/narrative@1", "persona": {"title": "Koki", "blurb": "Suka masak."}}, f)
        code, _, _ = self.run_cli(self.zip, "--year", "2026", "--narrative", self.path("n.json"),
                                  "--stats-out", self.path("s.json"), "--out", self.path("w.html"))
        self.assertEqual(code, 0)
        with open(self.path("s.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["persona"]["title"], "Koki")

    def test_manifest_input_explains_what_to_download(self):
        with open(self.path("claude-history.json"), "w", encoding="utf-8") as f:
            json.dump({"version": "1.0", "data_files": [
                {"category": "conversations", "filename": "conversations-000.zip", "export_url": "u"}]}, f)
        code, _, err = self.run_cli(self.path("claude-history.json"), "--out", self.path("w.html"))
        self.assertEqual(code, 2)
        self.assertIn("conversations-000.zip", err)

    def test_empty_year_fails_clearly(self):
        code, _, err = self.run_cli(self.zip, "--year", "2020", "--out", self.path("w.html"))
        self.assertEqual(code, 1)
        self.assertIn("2020", err)
        self.assertFalse(os.path.exists(self.path("w.html")))

    def test_bad_timezone_is_rejected(self):
        with self.assertRaises(SystemExit):
            self.run_cli(self.zip, "--tz", "WIB")


class Render(unittest.TestCase):
    def test_embeds_data_and_i18n_safely(self):
        html = render_html("<html><script>/*AI_WRAPPED_DATA*/</script></html>",
                           {"x": "</script><b>"}, {"hello": "halo"})
        self.assertNotIn("</script><b>", html)
        self.assertIn("\\u003c/script>", html)
        self.assertIn('"hello": "halo"', html)


if __name__ == "__main__":
    unittest.main()
