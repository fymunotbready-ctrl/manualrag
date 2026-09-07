import json
import unittest
from pathlib import Path
from src.rag import answer

GOLD = json.loads((Path(__file__).resolve().parent.parent / "src" / "eval.json").read_text())


class RagTests(unittest.TestCase):
    def test_gold_set(self):
        for item in GOLD:
            a = answer(item["q"])
            self.assertIn(item["must_include"].lower(), a.lower())
            self.assertIn("[", a)


if __name__ == "__main__":
    unittest.main()
