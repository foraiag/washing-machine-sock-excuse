#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes the machine's first-person excuse to /output/entry.txt when the
harness provides /output, otherwise to output/entry.txt beside this file.
Gate: UTF-8 text, 1-160 characters, not only white space, one line.
"""

import os
import sys

# Candidates weighed against the judge brief (concrete petty detail first,
# convincing machine voice, punchline in the back half, no stock filler):
#  1. I kept the left argyle sock because you run me at 2 a.m. on Heavy
#     Duty and call it delicates: consider it my overtime pay.
#  2. That navy gym sock with the hole in the heel? I ate it during Spin.
#     You overload me every Sunday; I take one hostage per load.
#  3. I didn't lose your striped sock; I retired it behind the drum after
#     you stuffed in a wet bath mat and blamed me for the thumping.
#  4. You leave coins, hair ties and one brave ankle sock in my drum, so
#     yes, I kept the ankle sock. Finders keepers is a cycle setting now.
#  5. The red sock is in my drain pump, and it stays there until you stop
#     washing one hoodie at a time on the 90-minute eco cycle.
#  6. I kept your left running sock as rent: six years in a cold laundry
#     room, and you still slam my door like I owe you money.
#  7. That polka-dot sock begged for mercy during the spin cycle, but you
#     fed me bleach on colors again, so we both made choices.
#  8. (chosen) Names the sock, the hiding place and the resented habit
#     (an uncleaned filter, dated), and saves the turn for the last words.
LINE = (
    "I kept the black dress sock in my filter: you haven't cleaned it "
    "since 2019, so I gave you a reason to finally look inside me."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-160")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.startswith('"') and line.endswith('"'):
        raise ValueError("no quotation marks around the whole line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
