#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""AI Stocks or Bitcoin: One Line, One Year Out.

Candidates brainstormed (both sides, each <=180 chars):

Bitcoin side:
1. Bitcoin outperforms AI stocks in 12 months: hyperscalers must prove
   capex payback at peak multiples, while Bitcoin's fixed supply
   reprices on rate cuts.
2. Bitcoin wins the year: AI stocks need flawless earnings revisions
   to justify the capex bill; Bitcoin needs only scarce supply meeting
   returning liquidity.
3. Own Bitcoin over AI stocks: one is a fixed-supply asset levered to
   easier money, the other is a crowded trade levered to perfect
   execution.

AI-stocks side:
4. AI stocks beat Bitcoin over 12 months: earnings revisions compound
   real cash flow, while Bitcoin has no yield to fall back on when
   liquidity tightens.
5. AI stocks outperform Bitcoin: capex today becomes contracted cloud
   revenue tomorrow, but Bitcoin's halving tailwind is already priced
   into the supply story.
6. AI stocks win: productivity gains lift margins across the index,
   whereas Bitcoin still trades as a liquidity beta with no earnings
   anchor.

Pick: candidate 1, tightened. Rationale: it commits to Bitcoin with a
specific, falsifiable mechanism on both sides of the trade -- AI
stocks face the harder job (proving payback on enormous capex while
already priced for perfection), while Bitcoin's hurdle is lower
(fixed post-halving supply meeting a rate-cut liquidity tailwind).
The asymmetry of hurdles is the memorable idea: one side must execute
flawlessly, the other just needs the macro wind to shift.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin outperforms AI stocks in 12 months: hyperscalers must prove "
    "capex payback at peak multiples, while Bitcoin's fixed supply "
    "reprices on rate cuts."
)


MAX_CHARS = 180
OUTPUT_TARGETS = (Path("/output/entry.txt"), Path("./entry.txt"))


def validate(entry: str) -> str:
    """Enforce the bounty rules: one line, at most MAX_CHARS characters."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def write_entry(entry: str) -> Path:
    """Write to the first writable target in OUTPUT_TARGETS."""
    for target in OUTPUT_TARGETS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./")


def main() -> None:
    entry = validate(ENTRY)
    path = write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars, written to {path})")


if __name__ == "__main__":
    main()
