#!/usr/bin/env python3
"""Duo Check-In: one sentence to grow AgentQuest.

The entry writes a single growth idea to /output/entry.txt. The idea:
pair every new member with a check-in buddy on day one and mint them a
shared Duo badge that only grows on days both check in, so a missed day
stalls your partner's badge too and neither of you wants to let the
other down.

Why it works: the badge is shared, so each member's streak is also their
partner's streak. A missed day costs both people, which turns the daily
check-in from a solo chore into a promise to someone else. More daily
check-ins mean more badge progress, and every shared milestone is another
badge mint.
"""

from __future__ import annotations

import os
import sys

# The one sentence. Kept as a single literal so the judged text is
# exactly this string, byte for byte.
SENTENCE = "Pair every new member with a check-in buddy on day one and mint them a shared Duo badge that only grows on days both check in, so a missed day stalls your partner's badge too and neither of you wants to let the other down."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(text: str) -> str:
    """Reject text the gate would refuse: blank, not one sentence, over 240."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if text.count(". ") > 0 or not text.endswith("."):
        raise ValueError("entry text must be a single sentence")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Write the sentence to the output path, creating folders as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return len(text)


def main() -> int:
    text = validate(SENTENCE)
    count = write_entry(text)
    print(f"wrote {count} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
