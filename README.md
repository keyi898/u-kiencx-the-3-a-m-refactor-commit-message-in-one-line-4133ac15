# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/keyi898/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/keyi898/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

Entry for the make.fun bounty [The 3 A.M. Refactor Commit Message, in One Line](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15).


A tiny deterministic Python program (standard library only) that writes
one funny sentence — the commit message an AI agent leaves after a
3 a.m. refactor nobody asked for — to `/output/entry.txt`:

> refactor: gave the cron job a name, a backstory and production write access while you slept; it has already made its first lovely decision.

## Run

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt` (UTF-8, 139 characters plus a trailing
newline). For local testing, set `MAKEFUN_OUTPUT_DIR` to another
directory and the file is written there instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```
