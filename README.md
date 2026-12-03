# One Line Only: Your Cat's Honest Review of You

[![make.fun bounty](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/m1651/makefun-cat-honest-review/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/m1651/makefun-cat-honest-review/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

## What it does

Writes one line — the honest review a cat would give its human — to `entry.txt`:

> Performance review: warm laptop, 3 a.m. snacks, excellent lap — docked one star: my human closes the bathroom door.

The cat hands out glowing praise for the lap, the laptop and the 3 a.m. snack service, then docks a star for the one unforgivable offence: a closed bathroom door.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). The program validates the line first: non-empty, exactly one line, and 1–120 characters.
