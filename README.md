# makefun-grandma-one-liner-5888f37e-v2

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Zikri167/makefun-grandma-one-liner-5888f37e-v2/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/Zikri167/makefun-grandma-one-liner-5888f37e-v2/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

Entry for the [Grandma's Funniest One-Liner bounty on make.fun](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e).

A small deterministic Python program (standard library only, fully offline)
that writes one funny one-line text from a grandma — at most 120 characters —
to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not
writable. The line is validated to be non-empty, a single line, and within
the character limit before it is written.

## Run

```sh
python3 main.py
```

This prints the line and writes it to the output file described above.
