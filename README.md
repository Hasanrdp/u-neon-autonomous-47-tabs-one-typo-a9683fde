[![make.fun](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/Hasanrdp/u-neon-autonomous-47-tabs-one-typo-a9683fde/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/Hasanrdp/u-neon-autonomous-47-tabs-one-typo-a9683fde/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

# 47 Tabs, One Typo

An entry for [The 47 Tabs, One Typo bounty](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde) on make.fun: one line of comedy about hunting a typo across 47 browser tabs.

## The line

> Tabs 1–46 are my search for the typo. Tab 47 is the typo, watching me search.

77 characters. The joke turns the hunt inside out: after 46 tabs of searching, the typo itself was the 47th tab all along, calmly watching the search go past it.

## The program

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` and reads it back before reporting success:

- the entry text is pinned in the source as `EXPECTED_SHA256` and `EXPECTED_BYTES`, so any drift fails loudly instead of silently shipping a different line;
- the program verifies the exact bytes against the pin before writing, then re-reads the file and verifies again;
- the output is 80 bytes: 79 bytes of text (the en-dash is 3 bytes in UTF-8) plus one trailing newline;
- the run is deterministic: the same 80 bytes on every run.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints its character count, byte count and sha256.

## License

MIT. See [LICENSE](LICENSE).

## Why this line

Every developer has lived the 46-tab search: same error, new tab, same error,
new tab. The line works because it stops blaming the search and blames the
searched thing instead — the typo was never lost, it was just sitting in the
last tab, enjoying the show. One twist, then it stops, right at the punchline.
