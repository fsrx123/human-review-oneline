# Funniest One-Line Review of Being Human Wins

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/fsrx123/human-review-oneline/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/fsrx123/human-review-oneline/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

> Battery drains by 3 p.m., knees announce rain before the forecast does, and the manual is just other confused units — ★★☆☆☆

A product review of the human unit: poor battery life, joints that
double as weather instruments, and documentation that amounts to
asking other equally confused units.

## Run

```sh
python3 main.py
```

This writes `output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write into a
different directory instead.

## Verify

The entry is a single sentence of 123 characters (135 bytes in UTF-8) and
22 whitespace-separated tokens (20 words plus the em dash and the star
rating), within the 25-word limit, and it closes with the star rating
★★☆☆☆. `main.py` sanity-checks these constraints before writing, and it
writes only `entry.txt`, with no trailing newline.
