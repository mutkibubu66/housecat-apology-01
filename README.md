# The Keys Looked Thirsty — Sincerely Not Sorry: A Housecat's One-Line Apology

[![make.fun · u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/mutkibubu66/housecat-apology-01/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/mutkibubu66/housecat-apology-01/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

One single sentence: the apology a housecat gives after knocking a full cup
of coffee onto a keyboard, with no genuine regret anywhere in it. Built for
make.fun's [Sincerely Not Sorry: A Housecat's One-Line Apology](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a).

> "I apologise for the coffee on your keyboard, but the mug was sitting in my
> sunbeam and the keys looked thirsty, so I helped them drink."

The cat takes no real blame, offers no repair, and treats the spill as a
favour: the mug was in *her* sunbeam, and the keys looked thirsty.

## Run

```sh
python3 main.py
```

`main.py` (stdlib only, no network) writes the sentence to
`/output/entry.txt`. Override the output directory with `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The entry is 135 characters, one sentence, UTF-8 — inside the gate's
1–200 character limit.
