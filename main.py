#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt (or the path in the
ENTRY_OUTPUT environment variable): one committed direction with a
price target, the single catalyst that can move BTC inside the next
24 hours, and an exact invalidation level where the call is dead.

The call is derived from the market snapshot below, taken on the
morning of 2026-12-08 (Asia/Jakarta) from public spot feeds that all
agreed within a few dollars of each other:

- Spot:        ~$47,850, up about 4.3% on the day
- 24h range:   $45,781 low to $48,702 high
- Day's open:  ~$46,386, so the bounce is intact but the day's high
               has not broken yet

Thesis: the bounce is a short base, not a top. A 1-hour close above
the 24h high at $48,700 leaves the shorts opened into this bounce
underwater with no nearby cover level, so their forced buying is the
fuel for a measured extension of $2,500 to $51,200. The call dies on
a 1-hour close below $46,900, back under the day's open shelf, where
the squeeze premise is gone.

Pure standard library. Deterministic: the same bytes on every run.
The program reads no network, no files and no environment besides the
optional output-path override, so the sandbox run matches this one.
"""

import os
import sys

# --- Market snapshot (2026-12-08, public spot feeds) ----------------
SPOT = 47850        # BTC/USD spot when the call was written
DAY_HIGH = 48702    # 24h high: the level the squeeze triggers above
DAY_LOW = 45781     # 24h low: the base the bounce launched from

# --- Levels derived from the snapshot --------------------------------
# Breakout trigger: the day's high, rounded to the clean hundred the
# market itself watches. A 1-hour close above it starts the squeeze.
BREAKOUT = round(DAY_HIGH / 100) * 100            # 48,700

# Target: a measured extension of $2,500 above the trigger, roughly
# the size of the base the bounce built between the low and the high.
TARGET = BREAKOUT + 2500                          # 51,200

# Invalidation: $1,800 under the trigger, below the day's open shelf.
# A 1-hour close there means the squeeze never fired and the bounce
# has failed, so the call is dead rather than merely early.
INVALIDATION = BREAKOUT - 1800                    # 46,900

MAX_CHARS = 400  # the competition gate: 1 to 400 characters


def money(value):
    """Format a USD level the way a trade note writes it: $51,200."""
    return f"${value:,}"


def build_call():
    """Assemble the two-sentence call from the derived levels."""
    first = (
        f"BTC extends tomorrow to {money(TARGET)}: a 1-hour close above "
        f"today's {money(BREAKOUT)} high forces the shorts piled into "
        f"this bounce to cover, and that liquidation flow is the fuel."
    )
    second = (
        f"The call is dead if BTC prints a 1-hour close below "
        f"{money(INVALIDATION)}."
    )
    return f"{first} {second}"


def passes_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-400 chars, not blank."""
    if not (1 <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    return True


def main():
    text = build_call()

    if not passes_gate(text):
        print(
            f"error: call is {len(text)} characters or blank, "
            f"gate allows 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
