#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun entry.

Writes one line to /output/entry.txt: the text a fridge sends its
owner at 3am. Deterministic: the same message on every run.

Drafting notes (judged funny first, then relatable, then fresh):
  - "we need to talk" is how a partner opens a 3am conversation, so
    the fridge borrowing it makes the appliance instantly needy and
    a little wounded, which is the voice the brief asks for.
  - The cucumber paying rent in mold is specific and visual: every
    kitchen has that one forgotten vegetable liquefying in the
    crisper drawer, and rent turns neglect into a tenancy dispute.
  - "you only visit me at 3am" lands the relatable habit — nobody
    opens the fridge with purpose at 3am, they just visit — and
    gives the fridge its grievance without explaining the joke.
  - Lowercase throughout, like a real text sent half-asleep.
"""

import os

LINE = (
    "we need to talk: the cucumber's been in my drawer so long it's "
    "paying rent in mold, and you only visit me at 3am."
)

MAX_CHARACTERS = 160
EXPECTED_CHARACTERS = 113


def main() -> None:
    assert len(LINE) == EXPECTED_CHARACTERS, len(LINE)
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    print(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
