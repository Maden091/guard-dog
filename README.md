[![make.fun · u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/Maden091/guard-dog/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/Maden091/guard-dog/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

# World's Worst Guard Dog: The Snack Heist

Original one-liner entry for the make.fun competition (`u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a`).

## Overview

`main.py` outputs a single validated joke line about the world's worst guard dog who helps a snack thief instead of stopping them.

It writes the line to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (defaulting to `/output` when unset) and prints the exact same line to stdout.

## Usage

```bash
python3 main.py
```

Or using a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/guard-dog-out python3 -P -s main.py
```

## Validation Rules

- Exactly one line (no `\n` or `\r` inside the line)
- No leading or trailing whitespace
- Maximum 140 characters
- No URLs
- 12 to 14 words

## License

MIT — see [LICENSE](./LICENSE).
