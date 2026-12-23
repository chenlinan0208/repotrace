import json
import unittest
from pathlib import Path

from retrieval import find_reference


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).with_name("issues.json")
        self.issues = json.loads(path.read_text(encoding="utf-8"))

    def test_finds_link_header_issue_when_words_are_reordered(self):
        result = find_reference(
            "Why are some parameters missing from the Link header?",
            self.issues,
        )
        self.assertEqual(result["id"], "I7655")

    def test_does_not_match_uncovered_module(self):
        result = find_reference(
            "ModuleNotFoundError: No module named 'pandas'",
            self.issues,
        )
        self.assertEqual(result, "No matching issue found.")