#!/usr/bin/env python3
"""Write one sentence to grow AgentQuest to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no randomness.
Gate: UTF-8 text of 1 to 240 characters, one sentence.
"""

import os

SENTENCE = (
    "Put a 'streak with me' link on every badge profile: a visitor mints "
    "to pair badges with the owner, and both badges stay lit only on days "
    "both check in, so every holder recruits a newcomer and returns daily "
    "for their partner."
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
