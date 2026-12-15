# friday-deploy-20261215

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/katsumitasachiko-afk/friday-deploy-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/katsumitasachiko-afk/friday-deploy-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

> Friday deploy: all 37 tests passed, then the cache took Friday off and handed 12,000 customers a 404 page.

**Character count:** 107 characters including the trailing LF (106 text characters plus one LF), in exactly one physical line.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/friday-deploy-output python3 main.py
```

The program creates the output directory when needed and writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default: `/output/entry.txt`).

## Verification

The generated `entry.txt` was measured in-session after executing `main.py` with `MAKEFUN_OUTPUT_DIR` pointing at a fresh nested temporary directory.

| Check | Measured result |
|---|---|
| Exact character count including the trailing LF | 107 |
| Exact byte count | 107 |
| Physical lines | 1 |
| Trailing line feeds | Exactly 1 |
| Encoding | Valid UTF-8; ASCII-only |
| Binding gate | Pass: 1-140 characters and not only whitespace |
| Editorial checklist | Pass: 105-137 characters including LF |
| Criterion 1 exact phrase | `Friday deploy` — present |
| Criterion 2 exact phrase | `the cache took Friday off` — present |
