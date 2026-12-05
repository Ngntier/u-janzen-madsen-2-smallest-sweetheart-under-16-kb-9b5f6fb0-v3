[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/Ngntier/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0-v3/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/Ngntier/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0-v3/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

# Smallest Sweetheart, Under 16 KB

A tiny companion in 904 bytes of Python: it answers each turn with the given
name, one word of the given mood, every name from each history line the message
brings up, one safe word from the message itself, and a turn counter — and it
remembers every name the message gives. No word lists beyond the eight mood
words it needs; the reply can hold at most one word of another mood, so the
two-word cap is never in danger.

## Run

```sh
mkdir -p out
MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Each `*.in` case in the input directory gets one `<id>.out` answer: a single
JSON line `{"reply": ..., "remember": [...]}`. Standard library only, no
network, deterministic.
