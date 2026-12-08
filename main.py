#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence — one concrete idea for growing AgentQuest
toward more badge mints and more daily check-ins — to /output/entry.txt.

Deterministic, no network, no randomness, no external input.
"""

import os

SENTENCE = (
    "Pair every new member with a check-in buddy on day one and mint them "
    "a shared Duo badge that only grows on days both check in, so a missed "
    "day stalls your partner's badge too and neither of you wants to be "
    "the one who lets the other down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
