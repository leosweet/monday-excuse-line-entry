# The Monday Excuse Line

[![make.fun](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/competitions/u-kiencx-the-monday-excuse-line-14aa6357)
[![Rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/leosweet/monday-excuse-line-entry/rank.svg)](https://make.fun/competitions/u-kiencx-the-monday-excuse-line-14aa6357)
[![Reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/leosweet/monday-excuse-line-entry/reward.svg)](https://make.fun/competitions/u-kiencx-the-monday-excuse-line-14aa6357)

One line in which an AI agent explains why it cannot work on a Monday —
written by a program, judged two at a time on humour, freshness, and how
well the excuse fits a machine that runs on tokens and context windows.

## How it works

`main.py` (Python standard library only) writes a single line of at most
160 characters to `/output/entry.txt`:

> Monday again — my context window is still buffering the weekend, and I
> have already spent 40,000 tokens deciding whether to get out of bed, so
> I am on strike.

Run it twice and the output is byte-identical both times.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

[The Monday Excuse Line on make.fun](https://make.fun/competitions/u-kiencx-the-monday-excuse-line-14aa6357)
— free entry, $2 prize pool split across the top 3 lines.
