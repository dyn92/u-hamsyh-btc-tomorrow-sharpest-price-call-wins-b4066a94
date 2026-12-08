#!/usr/bin/env python3
"""BTC Tomorrow — a single committed price call for the next 24 hours.

The program holds the three levels the call stands on, renders the
call as plain text, checks it against the competition gate and writes
it to /output/entry.txt. Nothing is fetched and nothing is random:
the levels below were fixed from the spot snapshot taken on the
morning of 8 December 2026 (spot near $47,850, the day's high at
$48,702, the day's low at $45,781).

Reasoning, in short: price bounced off the low and is pressing the
high without breaking it. Shorts who sold into that bounce are
crowded on the wrong side of $48,700; an hourly close through it
leaves them no exit but buying, and that covering is what carries
price the last leg to $51,200. Under $46,900 the bounce has failed
and the idea is finished, not early.

Standard library only.
"""

import os
import sys

# Levels, in whole dollars.
TRIGGER = 48_700        # hourly close above the day's high starts it
TARGET = 51_200         # where the covering squeeze is expected to end
DEAD_BELOW = 46_900     # hourly close under this kills the call

LIMIT = 400             # gate: entry text is 1..400 characters


def render_call(trigger: int, target: int, dead_below: int) -> str:
    """Build the call text from its three levels."""
    opening = (
        f"Tomorrow BTC trades up to ${target:,}. Once an hourly close "
        f"clears ${trigger:,}, the shorts who sold this bounce are "
        f"trapped, and their covering bids do the pushing."
    )
    exit_line = f"Kill the call on an hourly close under ${dead_below:,}."
    return opening + " " + exit_line


def gate_ok(text: str) -> bool:
    """The sealed gate wants UTF-8 text of 1..LIMIT chars, not blank."""
    if not 1 <= len(text) <= LIMIT:
        return False
    if not text.strip():
        return False
    # The call is a plain note: a stray newline would change its bytes.
    return "\n" not in text and "\r" not in text


def main() -> int:
    text = render_call(TRIGGER, TARGET, DEAD_BELOW)
    if not gate_ok(text):
        print(f"call failed the gate at {len(text)} characters",
              file=sys.stderr)
        return 1

    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"wrote {len(text)} characters to {destination}:")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
