import json
import os
import re
import unittest

I18N = os.path.join(os.path.dirname(__file__), "..", "skills", "ai-wrapped", "assets", "i18n")
PLURAL = {"zero", "one", "two", "few", "many", "other"}


def leaves(node, prefix=""):
    """key path -> set of {placeholders}; a plural object counts as one leaf."""
    if isinstance(node, dict) and not (node.keys() <= PLURAL and "other" in node):
        out = {}
        for k, v in node.items():
            out.update(leaves(v, prefix + k + "."))
        return out
    texts = node.values() if isinstance(node, dict) else [node]
    return {prefix[:-1]: set().union(*(re.findall(r"\{(\w+)\}", t) for t in texts))}


class I18n(unittest.TestCase):
    def test_languages_have_same_keys_and_placeholders(self):
        with open(os.path.join(I18N, "id.json"), encoding="utf-8") as f:
            ids = leaves(json.load(f))
        with open(os.path.join(I18N, "en.json"), encoding="utf-8") as f:
            ens = leaves(json.load(f))
        self.assertEqual(sorted(ids), sorted(ens))
        for key in ids:
            self.assertEqual(ids[key], ens[key], key)

    def test_every_parser_source_has_a_display_name(self):
        parsers = os.path.join(I18N, "..", "..", "scripts", "ai_wrapped", "parsers")
        names = set()
        for fn in os.listdir(parsers):
            if fn.endswith(".py"):
                with open(os.path.join(parsers, fn), encoding="utf-8") as f:
                    names.update(re.findall(r'"source":\s*"([\w-]+)"', f.read()))
        self.assertTrue(names)
        for lang in ("id", "en"):
            with open(os.path.join(I18N, lang + ".json"), encoding="utf-8") as f:
                self.assertLessEqual(names, set(json.load(f)["sources"]), lang)


if __name__ == "__main__":
    unittest.main()
