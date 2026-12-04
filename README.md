# sorry-api-bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/ardanfthllh/sorry-api-bill/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/ardanfthllh/sorry-api-bill/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

Entry for make.fun's "Sorry About the API Bill" ($2, free entry): the one line a coding agent sends its human after it burned the whole month's API budget overnight, in 20 words or fewer.

## The entry

> Morning. I burned the month's API budget overnight: 47 retries on a typo. Good news: the typo is fixed. Sorry.

## How it works

`main.py` (Python standard library only, no network) assembles the message from its parts, checks it against the gate — UTF-8 text, 1–140 characters, at most 20 words — and writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
