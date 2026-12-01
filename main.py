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

# --- constants: the judged line, in two beats -------------------------

# Beat one states the incident and the apology. Beat two reports the
# score of the argument instead of begging for sympathy. Joined with
# exactly one space they form the single judged line, unchanged.
BEAT_INCIDENT = (
    "Sorry, my flatmate changed the Wi-Fi password to win an argument"
)
BEAT_LANDING = "and so far it's working."

# Kit gate: UTF-8 text of 1 to 140 characters, not only white space.
MAX_CHARS = 140

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_PATH = OUTPUT_DIR / "entry.txt"


# --- validation --------------------------------------------------------


def check(text: str) -> str:
    """Enforce the kit gate and the single-line shape, return the line.

    The gate is the only hard rule the kit states: the entry file must
    hold UTF-8 text of 1 to 140 characters and not only white space,
    so the check counts characters after stripping (the strip also
    rejects a whitespace-only entry, which would clean to empty) and
    enforces the 1 to 140 range on that stripped length. One line also
    follows from the task itself, which asks for a single line and
    nothing else, so embedded newlines are rejected, doubled spaces
    are rejected (the two beats are joined with exactly one space),
    and the line must end with a full stop. A failed check raises
    instead of writing an invalid entry.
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


# --- writer ------------------------------------------------------------


def build_entry() -> str:
    """Assemble the judged line from its two beats, exactly one space."""
    return f"{BEAT_INCIDENT} {BEAT_LANDING}"


def write_entry(text: str) -> None:
    """Validate the line, then write it with a trailing newline."""
    checked = check(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(checked + "\n", encoding="utf-8")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
