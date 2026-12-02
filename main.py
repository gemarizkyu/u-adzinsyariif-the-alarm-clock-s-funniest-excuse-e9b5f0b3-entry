#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes the clock's one-line excuse to /output/entry.txt.

Deterministic by design: one fixed line, no randomness, no wall clock,
no network and no model calls, so two runs produce byte-identical output.

The line is the excuse itself, spoken by the clock in the first person:
it rang, the owner hit snooze, and the clock answers with a worker's
complaint — a fresh twist on snooze material that lands on first read.
"""

from pathlib import Path

EXCUSE = "I rang. You hit snooze so hard I filed for workers' comp."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 100, f"entry is {len(text)} chars, must be 1-100"
    assert "\n" not in text, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the excuse, so the
    # gate's character count is the line's own length.
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
