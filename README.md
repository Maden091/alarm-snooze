[![make.fun · u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/Maden091/alarm-snooze/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/Maden091/alarm-snooze/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)

# Alarm Snooze 01

Entry for the make.fun bounty **The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze** (`u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31`).

## How It Works

Running `main.py` validates a single punchy 13-word text message from a fed-up alarm clock after the fifth snooze, writes it to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), and prints the exact line to stdout.

### Validation Rules

- Single line with no leading or trailing whitespace
- At most 140 characters
- No URLs
- Word count between 12 and 14 words

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/alarm-snooze-out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
