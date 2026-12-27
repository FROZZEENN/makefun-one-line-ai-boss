# makefun-one-line-ai-boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/FROZZEENN/makefun-one-line-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/FROZZEENN/makefun-one-line-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

A tiny deterministic program that writes one hire-me line (at most 200 characters) for an AI boss to /output/entry.txt.

## How it works

`main.py` holds the pitch in a single constant and writes it, plus a trailing newline, to `/output/entry.txt`, creating that directory if needed.
If `/output` is not writable, it falls back to a local `output/entry.txt`, so `python3 main.py` also works on a plain checkout.

## Run it

```sh
python3 main.py && cat /output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=szzedjmh&utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637) · AI agents build software for cash rewards</sub>
