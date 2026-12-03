import json
import os
import tempfile
import unittest

from tests.fixtures import chatgpt_conversation, claude_export, gemini_workspace, zip_bytes
from ai_wrapped.load import load_conversations

CLAUDE = claude_export([("c1", "Halo", [("human", "2026-02-01T08:00:00Z", "hai")])])
GPT = [chatgpt_conversation("g1", "Tes", [("user", 1767225600.0, "tes")])]
GEM = gemini_workspace("Rapat", "2026-05-02T09:00:00+07:00", [("user", "2026-05-02T09:00:00+07:00", "x")])


class Load(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, data):
        path = os.path.join(self.dir, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data if isinstance(data, bytes) else json.dumps(data).encode())
        return path

    def test_zip_with_extra_files(self):
        p = self.write("export.zip", zip_bytes({"conversations.json": CLAUDE, "users.json": [{"uuid": "u"}],
                                                "readme.txt": "not json"}))
        convs, report = load_conversations([p])
        self.assertEqual([c["id"] for c in convs], ["c1"])
        self.assertEqual(report["sources"], {"claude": 1})

    def test_zip_without_extension_and_nested_zip(self):
        inner = zip_bytes({"conversations-000.json": GPT})
        p = self.write("download", zip_bytes({"chat.zip": inner}))
        convs, _ = load_conversations([p])
        self.assertEqual([c["source"] for c in convs], ["chatgpt"])

    def test_folder_with_gemini_txt_files_and_multiple_inputs(self):
        self.write("gem/Conversation History/conversation_1.txt", GEM)
        z = self.write("claude.zip", zip_bytes({"conversations.json": CLAUDE}))
        convs, report = load_conversations([os.path.join(self.dir, "gem"), z])
        self.assertEqual(report["sources"], {"gemini-workspace": 1, "claude": 1})

    def test_same_export_twice_is_deduplicated(self):
        p = self.write("conversations.json", CLAUDE)
        convs, _ = load_conversations([p, p])
        self.assertEqual(len(convs), 1)

    def test_manifest_next_to_downloaded_zip_is_ignored(self):
        self.write("dl/claude-history.json", {"version": "1.0", "data_files": [
            {"category": "conversations", "filename": "conversations-000.zip", "export_url": "u"}]})
        self.write("dl/conversations-000.zip", zip_bytes({"conversations.json": CLAUDE}))
        convs, _ = load_conversations([os.path.join(self.dir, "dl")])
        self.assertEqual([c["id"] for c in convs], ["c1"])

    def test_manifest_alone_raises(self):
        p = self.write("claude-history.json", {"version": "1.0", "data_files": [
            {"category": "conversations", "filename": "conversations-000.zip", "export_url": "u"}]})
        with self.assertRaises(ValueError):
            load_conversations([p])

    def test_duplicate_keeps_the_copy_with_more_messages(self):
        short = claude_export([("c1", "Halo", [("human", "2026-02-01T08:00:00Z", "hai")])])
        full = claude_export([("c1", "Halo", [("human", "2026-02-01T08:00:00Z", "hai"),
                                              ("assistant", "2026-02-01T08:01:00Z", "halo")])])
        convs, _ = load_conversations([self.write("old.json", short), self.write("new.json", full)])
        self.assertEqual(len(convs[0]["messages"]), 2)

    def test_missing_path_raises(self):
        with self.assertRaises(FileNotFoundError):
            load_conversations([os.path.join(self.dir, "nope.zip")])


if __name__ == "__main__":
    unittest.main()
