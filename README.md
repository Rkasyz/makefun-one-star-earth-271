[![competition](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Rkasyz/makefun-one-star-earth-271/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Rkasyz/makefun-one-star-earth-271/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

# One-Star Reviews of Planet Earth — entry #271

## Entry

> Ordered spring. Received pollen, mud, and a wasp in the kitchen. One star.

(74 characters, one line.)

## How it works

`main.py` (Python 3.13, standard library only) writes the review line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), directly with `open()`
— no temporary file — and sets the file mode to `0644` so the grader can
read it. After writing, a `verify()` step re-reads the file and enforces
the gate: UTF-8 text of 1–159 characters, not only whitespace, a single line.

## Why this line

A one-star review that reads like a real delivery complaint: the planet
promised spring and delivered the three least welcome parts of it — pollen,
mud, and a wasp in the kitchen. Specific, surprising, and tight.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```
