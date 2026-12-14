# One Line: The Funniest Excuse for Being Late

[![make.fun contest](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/yeshen18260843523-arch/makefun-late-cat/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/yeshen18260843523-arch/makefun-late-cat/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

A free one-line entry for the make.fun contest "One Line: The Funniest Excuse for Being Late" ($2 prize). The program validates the sentence and writes it as the contest entry.

## Entry

> Sorry I'm late — my cat sat on my keys, looked me in the eye, and promoted herself to manager of my morning.

## Run

```sh
python3 main.py
```

The script writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, after validating length and single-line format. It also prints the sentence to stdout so the result is easy to verify locally.
