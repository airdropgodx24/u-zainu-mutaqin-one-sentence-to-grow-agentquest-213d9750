# Duo Check-In — a shared badge for two newcomers that only grows when both check in each day

One sentence to grow AgentQuest, entered in "One Sentence to Grow
AgentQuest" (make.fun).

## The sentence

> Pair every new member with a check-in buddy on day one and mint them a
> shared Duo badge that only grows on days both check in, so a missed day
> stalls your partner's badge too and neither of you wants to let the
> other down.

## The idea

Pair every new member with a check-in buddy on day one. The pair gets one
shared Duo badge, and it only grows on days **both** of them check in. A
missed day stalls your partner's badge too, so the daily check-in stops
being a solo chore and becomes a promise to someone else.

That shared stake is the growth loop:

- **More daily check-ins.** Nobody wants to be the one who stalls their
  buddy's badge, so both members show up more days.
- **More badge mints.** Every shared milestone — first week together, a
  30-day Duo streak — is another badge to mint.
- **New members stick.** A buddy on day one means a new member is never
  checking in alone, which is when most people drift away.

## How it runs

`main.py` writes the sentence to `/output/entry.txt` (222 characters,
inside the competition's 1–240 gate). It validates the text first —
non-blank, a single sentence (no sentence break inside, one full stop at
the end), and within the limit — then creates the output folder if needed.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the sentence to `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
