"""Exercise validation using harmless local copies of an official bundle."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from check import validate

ROOT = Path(__file__).resolve().parents[1]


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.entry("baseline", section="official")
        self.child = self.entry("variant", parent="baseline")

    def entry(self, name, parent=None, section="community"):
        folder = self.root / section / name
        shutil.copytree(ROOT / "official" / "feedback-sort", folder)
        path = folder / "card.json"
        card = json.loads(path.read_text(encoding="utf-8"))
        card["id"] = name
        if parent:
            card["derived_from"] = parent
        path.write_text(json.dumps(card), encoding="utf-8")
        return folder

    def test_variant(self):
        self.assertEqual(set(validate(self.root)), {"baseline", "variant"})

    def test_duplicate(self):
        self.entry("baseline")
        with self.assertRaisesRegex(ValueError, "Repeated"):
            validate(self.root)

    def test_missing_parent(self):
        self.entry("new", "missing")
        with self.assertRaisesRegex(ValueError, "Missing parent"):
            validate(self.root)

    def test_cycle(self):
        self.entry("first", "second")
        self.entry("second", "first")
        with self.assertRaisesRegex(ValueError, "cycle"):
            validate(self.root)

    def test_extra_file(self):
        (self.child / "run.py").write_text("raise AssertionError", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Invalid community"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
