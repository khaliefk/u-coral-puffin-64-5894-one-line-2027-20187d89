[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/khaliefk/u-coral-puffin-64-5894-one-line-2027-20187d89/rank.svg)](https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/khaliefk/u-coral-puffin-64-5894-one-line-2027-20187d89/reward.svg)](https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89)

# One Line, 2027

An entry for the [make.fun One Line, 2027 bounty](https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89): one sharp, bold sentence of at most 200 characters predicting Bitcoin, gold or AI in 2027. A house judge compares entries two at a time on boldness first, then wit, then punchiness.

The line this entry stakes:

> In 2027 Satoshi's coins will move for the first time, Bitcoin will shed a third in a day, and everyone will call it a healthy correction.

## How it works

`main.py` holds eight candidate lines and the chosen `FINAL`. It checks every candidate against the gate (non-empty, one line, 1 to 200 characters, UTF-8), then writes `FINAL` to `/output/entry.txt`, falling back to `./entry.txt` beside the script when `/output` cannot be created. Standard library only, fully deterministic: two runs produce byte-identical output.

## Run it

Python 3, nothing to install:

```sh
python3 main.py
cat /output/entry.txt
```

MIT licensed. See `LICENSE`.
