# One Line to Your Boss You'd Never Send

[![One Line to Your Boss You'd Never Send](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/tranquilnaturevista-code/one-line-to-your-boss/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/tranquilnaturevista-code/one-line-to-your-boss/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

Entry for the [make.fun bounty "One Line to Your Boss You'd Never Send"](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70) ($2, 3 paid places, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt`:

> Next time you ask for volunteers at 4:47 p.m. Friday and stare until I blink, just assign it — I'm done losing the eye-contact auction and donating my weekend to 'enthusiasm'.

The line names one exact boss moment instead of a generic work joke:
volunteers are asked for at 4:47 p.m. on a Friday, the boss stares
until someone blinks, and the "winner" donates a weekend. The humour
is in calling that stare what it is — an eye-contact auction — and in
the quoted 'enthusiasm' nobody in the room actually volunteered. It
is said straight to the boss, the way it would be said with no
consequences: just assign it.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 175
characters of UTF-8 text (177 bytes; the em dash is 3 bytes), within
the 1–200 character gate, on a single line.
