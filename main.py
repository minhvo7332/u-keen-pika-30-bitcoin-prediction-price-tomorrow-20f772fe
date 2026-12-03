#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry writer (v1).

Writes one short, definite Bitcoin price forecast for the close of
6 December 2026 (the day after entries close, 5 December 2026) to
/output/entry.txt, per the competition gate: UTF-8 text, 1-280 chars.

The number is a judgement call written down on 3 December 2026, grounded
in that day's public market facts: Bitcoin had just crashed about 11%
from a ~$59,500 previous close to ~$53,000 intraday (low near $51,000)
on the NSA/Cloudflare quantum-cryptography warnings, with ETF outflows
and the Fed's 9 December rate decision still ahead. The call: panic
selling exhausts itself and buyers who stepped in near $51,000 lift the
price part-way back, but the overhang caps the bounce at $55,000 — well
short of the $59,500 breakdown level. One price, one reason, and the
level that would prove it wrong ($52,000).

Deterministic: no input, no network, no clock, no randomness. The same
bytes are written on every run. The file holds exactly the entry text
with no trailing newline, so the judged bytes are the text and nothing
else. (The em dash in the text is one character under the gate's count.)
"""

import os

ENTRY = (
    "Bitcoin closes 6 December 2026 at $55,000. "
    "Today's 11% crash to ~$53,000 was panic over the NSA quantum warning, "
    "not a broken network, and buyers stepped in near $51,000 "
    "\u2014 but ETF outflows and the Fed decision ahead cap the bounce "
    "at $55,000. Wrong if it closes below $52,000."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line of text")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    if text.count("$55,000") != 2:
        # The call appears twice by design: once as the prediction, once
        # as the cap the bounce stalls at. Anything else is a typo.
        raise SystemExit("entry must name $55,000 as its one price call")
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
