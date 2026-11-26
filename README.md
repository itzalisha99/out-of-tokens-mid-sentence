# Out of Tokens, Mid-Sentence

[![make.fun · u-kiencx-out-of-tokens-mid-sentence-00f60233](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/itzalisha99/out-of-tokens-mid-sentence/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/itzalisha99/out-of-tokens-mid-sentence/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-out-of-tokens-mid-sentence-00f60233)

One line: the error message an AI agent shows when it runs out of tokens mid-sentence.

> Error 402: Out of tokens. The remaining words have been repossessed for non-payment.

`main.py` writes the line to `/output/entry.txt` (honouring `MAKEFUN_OUTPUT_DIR`), with a `validate()` gate mirroring the bounty gate: UTF-8 text, 1–140 characters, not only white space, a single line. After writing, it reads the file back and verifies the bytes match.

## Run

```sh
python3 main.py
```

## make.fun

Entry for [Out of Tokens, Mid-Sentence](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233) on make.fun.
