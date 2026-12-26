"""Shows where the learner is, and reports notes that are missing, incomplete, or too long.

Run it from anywhere with: python3 scripts/check.py
It checks only what a script can check. It cannot tell whether the learner understands.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORD_LIMIT = 250


def sections(text: str) -> dict[str, str]:
    """Split a note into its "## " headings and the text under each one."""
    parts = re.split(r"^## +(.+?) *$", text, flags=re.MULTILINE)
    return {
        name: body.strip() for name, body in zip(parts[1::2], parts[2::2], strict=True)
    }


def missing_parts(note: Path, template: Path) -> list[str]:
    """Name the template headings that have no text in the note."""
    written = sections(note.read_text(encoding="utf-8"))
    return [
        name
        for name in sections(template.read_text(encoding="utf-8"))
        if not written.get(name)
    ]


def course_steps(root: Path) -> list[tuple[str, Path, Path]]:
    """List every ticket and show in order, with its note and its template."""
    progress = root / "progress"
    steps = []
    for level in sorted((root / "levels").glob("*.md")):
        text = level.read_text(encoding="utf-8")
        for ticket in re.findall(r"^## Ticket (\d+\.\d+):", text, flags=re.MULTILINE):
            note = progress / f"{ticket.replace('.', '-')}.md"
            steps.append((f"Ticket {ticket}", note, progress / "TEMPLATE.md"))
        if re.search(r"^## Show$", text, flags=re.MULTILINE):
            number = level.name.split("-")[0]
            show = progress / f"show-{number}.md"
            steps.append((f"Show {number}", show, progress / "SHOW-TEMPLATE.md"))
    return steps


def inspect(root: Path) -> tuple[str | None, list[str]]:
    """Return the current step and the problems. The step is None at the end."""
    current: str | None = None
    problems: list[str] = []
    for name, note, template in course_steps(root):
        if not note.exists():
            gap = "it has no note"
        else:
            if current:
                problems.append(f"{name} was started before {current} was finished.")
            text = note.read_text(encoding="utf-8")
            words = len(text.split())
            if words > WORD_LIMIT:
                problems.append(f"{name} has {words} words. The limit is {WORD_LIMIT}.")
            empty = missing_parts(note, template)
            result = sections(text).get("Result", "")
            if empty:
                gap = "these parts are empty: " + ", ".join(empty)
            elif name.startswith("Show") and not result.lower().startswith("passed"):
                gap = "the result is not Passed"
            else:
                continue
        current = current or f"{name} ({gap})"
    return current, problems


def main() -> int:
    current, problems = inspect(ROOT)
    print(f"Current step: {current}" if current else "The course is finished.")
    for problem in problems:
        print(f"Problem: {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
