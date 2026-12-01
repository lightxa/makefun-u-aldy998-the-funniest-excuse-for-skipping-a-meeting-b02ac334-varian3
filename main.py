"""The Funniest Excuse for Skipping a Meeting (variant 3).

Writes one original excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The line is a single deadpan excuse in the voice of a flat incident
report: one concrete domestic incident, no setup beyond the apology,
and the punchline is a status update, "so far it's working", which
quietly admits the flatmate's tactic is winning. Pure stdlib,
deterministic, no network, no clock, no randomness.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_PATH = OUTPUT_DIR / "entry.txt"

MAX_CHARS = 140

# One original line. The excuse is airtight as a reason to miss a
# meeting (no Wi-Fi, no call), the incident is a petty domestic power
# move everyone recognises, and the landing reports the score of the
# argument instead of begging for sympathy.
EXCUSE = (
    "Sorry, my flatmate changed the Wi-Fi password to win "
    "an argument and so far it's working."
)


def check(text: str) -> str:
    """Enforce the kit gate and the single-line shape, return the line.

    The gate is the only hard rule the kit states: the entry file must
    hold UTF-8 text of 1 to 140 characters and not only white space.
    One line also follows from the task itself, which asks for a
    single line and nothing else. A failed check raises instead of
    writing an invalid entry.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("excuse must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError("excuse must be 1-140 characters")
    if "  " in cleaned:
        raise ValueError("excuse must not contain doubled spaces")
    if not cleaned.endswith("."):
        raise ValueError("excuse must end with a full stop")
    return cleaned


def main() -> None:
    text = check(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
