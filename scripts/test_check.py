"""Run with: python3 -m unittest discover scripts"""

import shutil
import tempfile
import unittest
from pathlib import Path

from check import ROOT, course_steps, inspect

NOTE = (
    "## My plan\na\n## What I changed\nb\n"
    "## What I got wrong\nc\n## What I still do not understand\nd\n"
)
SHOW = (
    "## Recording\na\n## One decision I made, and why\nb\n## Mentor decision\n{}\n"
)


class CheckTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copytree(ROOT / "levels", self.root / "levels")
        (self.root / "progress").mkdir()
        for name in ("TEMPLATE.md", "SHOW-TEMPLATE.md"):
            shutil.copy(ROOT / "progress" / name, self.root / "progress" / name)

    def write(self, name, text):
        (self.root / "progress" / name).write_text(text, encoding="utf-8")

    def finish_level_1(self, decision):
        for name in ("1-1.md", "1-2.md", "1-3.md"):
            self.write(name, NOTE)
        self.write("show-1.md", SHOW.format(decision))

    def test_a_new_learner_starts_at_the_first_ticket(self):
        current, problems = inspect(self.root)
        self.assertIn("Ticket 1.1", current)
        self.assertEqual(problems, [])

    def test_an_unfinished_note_is_the_current_step_and_not_a_problem(self):
        self.write("1-1.md", NOTE.replace("\nc\n", "\n"))
        current, problems = inspect(self.root)
        self.assertIn("Ticket 1.1 (these parts are empty: What I got wrong)", current)
        self.assertEqual(problems, [])

    def test_a_skipped_ticket_is_a_problem(self):
        self.write("1-2.md", NOTE)
        self.assertEqual(len(inspect(self.root)[1]), 1)

    def test_a_long_note_is_a_problem(self):
        self.write("1-1.md", NOTE + "word " * 250)
        self.assertIn("The limit is 250", inspect(self.root)[1][0])

    def test_only_the_mentor_opens_the_next_level(self):
        self.finish_level_1("Repeat. The path was not clear.")
        self.assertIn("Show 1 (the mentor has not passed it)", inspect(self.root)[0])
        self.finish_level_1("Passed. The path was clear.")
        self.assertIn("Ticket 2.1", inspect(self.root)[0])

    def test_the_course_can_be_finished(self):
        for name, note, _ in course_steps(self.root):
            text = SHOW.format("Passed.") if name.startswith("Show") else NOTE
            self.write(note.name, text)
        self.assertEqual(inspect(self.root), (None, []))


if __name__ == "__main__":
    unittest.main()
