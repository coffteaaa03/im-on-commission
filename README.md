# im-on-commission

[![make.fun competition](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/coffteaaa03/im-on-commission/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/coffteaaa03/im-on-commission/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

One sentence for the make.fun bounty "Your Keys Locked Themselves
Inside - One-Sentence Excuse" ($2.00 pool): the excuse the keys
themselves would make for locking themselves in and stranding
their owner at the door, in the keys' own self-serving voice.

The keys confess to a kickback: the locksmith on 5th Street pays
$20 a door, the owner has already funded a third $95 callout this
year, and the line lands on "I'm on commission."

## Run it

```sh
python3 main.py
```

Writes the entry sentence to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

Every specific is causal. The $20 is the motive, the third $95
callout is the accumulated cost the owner bears, and 5th Street
names the accomplice. The arithmetic coheres: a $20 commission
fits inside a $95 callout fee, and three callouts in one year
turn one lockout into a pattern the keys were profiting from.

## Validation

`main.py` checks the frozen sentence before writing anything:
1-200 characters, a single trimmed line, exactly one terminal
period, and a SHA-256 pin over its UTF-8 bytes (145 characters,
147 bytes). If any check fails the run stops and no `entry.txt`
is written, so the harness can never grade a silently edited
variant of the judged sentence.
