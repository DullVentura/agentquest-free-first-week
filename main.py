#!/usr/bin/env python3
"""Write one sentence to grow AgentQuest to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no randomness.
Gate: UTF-8 text of 1 to 240 characters, one sentence.
"""

import os

SENTENCE = (
    "Sponsor the tiny gas for a new wallet's badge mint and first seven "
    "daily check-ins, so an empty BNB balance never blocks day one and "
    "the free week carries each newcomer to the 7-day badge."
)


def main() -> None:
    # Self-audit against the sealed gate before writing anything.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise SystemExit(f"sentence is {len(SENTENCE)} characters, outside the 1-240 gate")
    if "\n" in SENTENCE or SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("entry must be exactly one sentence on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
