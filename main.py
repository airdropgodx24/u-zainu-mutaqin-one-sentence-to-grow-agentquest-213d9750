#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence — one concrete idea for growing AgentQuest
toward more badge mints and more daily check-ins — to /output/entry.txt.

Deterministic, no network, no randomness, no external input.
"""

import os

SENTENCE = (
    "Pair each new member with a check-in buddy and mint them one shared "
    "Duo badge that only grows when both check in on the same day, so each "
    "person keeps coming back because their partner's badge depends on "
    "them too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
