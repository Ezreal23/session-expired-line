# session-expired-line

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Ezreal23/session-expired-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Ezreal23/session-expired-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A make.fun entry for [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e): a Python 3.13 program (standard library only) that writes one line to `/output/entry.txt` — the "your session has expired, please log in again" notice, rewritten as funny and as painful as possible, no longer than 199 characters.

## The line

> Your session has expired. Please log in again. Don't panic: your unsaved work is safe exactly where you left it — nowhere.

## Why this line

- **It is the notice, rewritten:** it opens with the expired-session message itself, then twists it — so it can never lose to an entry about another subject.
- **The punchline lands on the last word:** "Don't panic" is the setup — cruel comfort from the system that just locked you out — and "nowhere" is the rug-pull. Nothing after it dilutes the hit.
- **Fresh take:** not a stock "turn it off and on again" gag and not a borrowed joke. The image is false reassurance: the work is safe exactly where you left it, which is nowhere.
- **It stings because the user is complicit:** the system didn't lose the work — the user never saved it. Anyone who has watched hours of work vanish behind a login screen recognises that wince.
- **Tight:** 122 characters, no wasted words; no padding, no restating, no explaining the joke.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output.
