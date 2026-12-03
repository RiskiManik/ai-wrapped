import unittest
from datetime import datetime, timezone

from tests.fixtures import chatgpt_conversation, claude_export, gemini_activity, gemini_workspace
from ai_wrapped.parsers import parse_document


def utc(*a):
    return datetime(*a, tzinfo=timezone.utc)


class ClaudeParser(unittest.TestCase):
    def test_parses_conversation_and_sorts_messages(self):
        doc = claude_export([("c1", "Resep rendang", [
            ("assistant", "2026-03-01T10:05:00.000000Z", "Tentu, ini resepnya"),
            ("human", "2026-03-01T10:00:00.000000Z", "Gimana bikin rendang?"),
        ])])
        convs = parse_document("conversations.json", doc)
        self.assertEqual(len(convs), 1)
        c = convs[0]
        self.assertEqual((c["id"], c["source"], c["title"]), ("c1", "claude", "Resep rendang"))
        self.assertEqual([m["role"] for m in c["messages"]], ["user", "assistant"])
        self.assertEqual(c["messages"][0]["ts"], utc(2026, 3, 1, 10, 0))

    def test_falls_back_to_content_blocks_when_text_empty(self):
        doc = claude_export([("c1", "x", [("human", "2026-03-01T10:00:00Z", "")])])
        doc[0]["chat_messages"][0]["content"] = [
            {"type": "text", "text": "halo"}, {"type": "tool_use", "input": {}}]
        self.assertEqual(parse_document("conversations.json", doc)[0]["messages"][0]["text"], "halo")


class ChatGPTParser(unittest.TestCase):
    def test_walks_current_branch_only(self):
        conv = chatgpt_conversation("g1", "Debug Python", [
            ("user", 1767225600.0, "kenapa error"),
            ("assistant", 1767225660.0, "karena typo"),
        ], branch=("assistant", 1767225670.0, "jawaban lama"))
        c = parse_document("conversations.json", [conv])[0]
        self.assertEqual(c["source"], "chatgpt")
        self.assertEqual([m["text"] for m in c["messages"]], ["kenapa error", "karena typo"])
        self.assertEqual(c["created_at"], utc(2026, 1, 1))

    def test_skips_system_tool_and_tool_call_messages(self):
        conv = chatgpt_conversation("g1", "t", [
            ("system", 1.0, "sys"), ("user", 2.0, "hai"), ("tool", 3.0, "out"),
            ("assistant", 4.0, "halo"),
        ])
        conv["mapping"]["n3"]["message"]["recipient"] = "browser"
        self.assertEqual([m["text"] for m in parse_document("c.json", [conv])[0]["messages"]], ["hai"])


class GeminiWorkspaceParser(unittest.TestCase):
    def test_parses_turns_and_converts_offset_to_utc(self):
        doc = gemini_workspace("Ringkas rapat", "2026-05-02T09:00:00.000000+07:00", [
            ("user", "2026-05-02T09:00:00.000000+07:00", "ringkas ini"),
            ("model", "2026-05-02T09:00:30.000000+07:00", "Ringkasan: ..."),
        ])
        c = parse_document("conversation_1777777777.txt", doc)[0]
        self.assertEqual(c["source"], "gemini-workspace")
        self.assertEqual([m["role"] for m in c["messages"]], ["user", "assistant"])
        self.assertEqual(c["messages"][0]["ts"], utc(2026, 5, 2, 2, 0))


class GeminiActivityParser(unittest.TestCase):
    def test_groups_prompts_into_sessions_by_time_gap(self):
        doc = gemini_activity([  # newest first, like Takeout
            ("2026-05-02T10:00:00.000Z", "hari ini", "<p>Jawab &amp; ok</p>"),
            ("2026-05-02T08:10:00.000Z", "dua", "b"),
            ("2026-05-02T08:00:00.000Z", "satu", "a"),
        ])
        doc.append({"header": "Aplikasi Gemini", "title": "Membuat gambar", "time": "2026-05-02T08:05:00Z"})
        cs = parse_document("AktivitasSaya.json", doc)
        self.assertEqual([len(c["messages"]) for c in cs], [4, 2])
        self.assertEqual(cs[0]["source"], "gemini-activity")
        self.assertEqual(cs[0]["created_at"], utc(2026, 5, 2, 8, 0))
        self.assertEqual(cs[1]["messages"][1]["text"], "Jawab & ok")

    def test_title_is_first_line_of_first_prompt(self):
        cs = parse_document("a.json", gemini_activity([("2026-05-02T08:00:00Z", "FAQ\nQ. rahasia", "a")]))
        self.assertEqual(cs[0]["title"], "FAQ")


class Detection(unittest.TestCase):
    def test_unknown_document_yields_nothing(self):
        self.assertEqual(parse_document("users.json", [{"uuid": "x", "full_name": "A"}]), [])

    def test_claude_manifest_raises_helpful_error(self):
        manifest = {"version": "1.0", "data_files": [
            {"category": "conversations", "filename": "conversations-000.zip", "export_url": "https://x"}]}
        with self.assertRaises(ValueError) as e:
            parse_document("claude-history.json", manifest)
        self.assertIn("conversations-000.zip", str(e.exception))


if __name__ == "__main__":
    unittest.main()
