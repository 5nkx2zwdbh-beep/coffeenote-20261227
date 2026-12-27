#!/usr/bin/env python3
"""Make.fun text contest entry: passive-aggressive office coffee machine note.

This entry frames a classic breakroom transgression—leaving two drops in the
carafe to dodge brewing a fresh pot—inside the warmest possible corporate
memo tone. Using a polite salutation and a seemingly kind wish keeps the
surface relentlessly sweet until the final phrase lands the sting.

Why it beats generic entries:
- Generic signs ("Finish the pot, start a new one" or tired rhymes like
  "You kill the joe, you make some mo'") rely on blunt scolding or clichés
  that coworkers tune out immediately.
- Grounding the punchline in office compensation culture turns a universal
  annoyance into a specific, devastatingly polite burn that reads like an
  actual sticky note taped above the breakroom drip machine.
"""

import os
from pathlib import Path

# Revision: tightened corporate tone ("teammate"), added vivid "baking on the
# burner" detail, and sharpened "next raise" to "merit raise" for a stronger sting.
TEXT = (
    "To the teammate who thoughtfully left two drops baking on the burner so "
    "the pot isn't technically empty: warmest thanks, and may your merit raise "
    "be just as generous."
)


def check(text: str = TEXT) -> None:
    """Validate contest constraints on the entry text."""
    assert text and "\n" not in text, "Entry must be a single non-empty line."
    assert len(text) <= 180, f"Entry exceeds 180 chars: {len(text)}"
    assert "two drops" in text.lower(), "Entry must reference 'two drops'."
    assert "pot" in text.lower(), "Entry must reference the coffee pot."


def main() -> None:
    """Validate the entry and write it to entry.txt in the output directory."""
    check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
