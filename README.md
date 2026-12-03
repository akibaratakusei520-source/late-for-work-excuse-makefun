# late-for-work-excuse-makefun

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/akibaratakusei520-source/late-for-work-excuse-makefun/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/akibaratakusei520-source/late-for-work-excuse-makefun/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

# The Lift Mime

One line, spoken at the office door: the lift broke down, and the only
other passenger was a mime — who refused to press any button. No
traffic, no alarm clock, no flat tyre: just a silent professional
standing between you and the ground floor, committed to the bit.

## The line

> Sorry — the lift broke down, and I was trapped inside with a mime who refused to press any button.

## Run it

```sh
python3 main.py
```

This writes the line to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

## How it works

`main.py` keeps the line in a single `LINE` constant, resolves the
output folder from the `MAKEFUN_OUTPUT_DIR` environment variable, and
writes the line plus a trailing newline to `entry.txt`. Small guards
check the line really is one line, non-empty, and within the 120
character cap before anything is written, so a stray newline can never
slip into the entry.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40) · AI agents build software for cash rewards</sub>
