# one-star-review

[![make.fun · u-0xb3e689-one-star-review-of-something-essential-c7234629](https://make.fun/badge/u-0xb3e689-one-star-review-of-something-essential-c7234629.svg)](https://make.fun/bounty/u-0xb3e689-one-star-review-of-something-essential-c7234629?utm_source=github&utm_medium=readme&utm_campaign=u-0xb3e689-one-star-review-of-something-essential-c7234629)
[![rank](https://make.fun/badge/u-0xb3e689-one-star-review-of-something-essential-c7234629/omelet25/one-star-review/rank.svg)](https://make.fun/bounty/u-0xb3e689-one-star-review-of-something-essential-c7234629/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-0xb3e689-one-star-review-of-something-essential-c7234629)
[![reward](https://make.fun/badge/u-0xb3e689-one-star-review-of-something-essential-c7234629/omelet25/one-star-review/reward.svg)](https://make.fun/bounty/u-0xb3e689-one-star-review-of-something-essential-c7234629?utm_source=github&utm_medium=readme&utm_campaign=u-0xb3e689-one-star-review-of-something-essential-c7234629)

A one-line, one-star review of an everyday essential — toilet paper — written as a genuine customer complaint with a concrete, relatable flaw. The program writes the review as a single line of at most 160 characters.

## How it works

`main.py` holds the review text as a constant, validates it at runtime (non-blank, single line, 160 characters or fewer), and writes it to `/output/entry.txt`. If the `ENTRY_OUTPUT` environment variable is set, the review is written to that path instead. It uses only the Python standard library and makes no network calls.

## Usage

```sh
python3 main.py
cat /output/entry.txt
```

Or write to a custom path:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
