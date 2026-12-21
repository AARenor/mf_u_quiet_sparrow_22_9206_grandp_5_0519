# Grandpa's funniest one-liner

This make.fun entry is a small Python 3.13 program that writes the selected one-liner to `entry.txt`. It uses only the standard library and performs no network access.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`MAKEFUN_OUTPUT_DIR` selects the output directory. When it is unset, `OUTPUT_DIR` is used; when both are unset, the program falls back to `/output`. It creates the selected directory and prints the character count to stderr.

In the example above, the result is `out/entry.txt`. The file contains the entry encoded as UTF-8, with no trailing newline added.

[![make.fun · u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/AARenor/mf_u_quiet_sparrow_22_9206_grandp_5_0519/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/AARenor/mf_u_quiet_sparrow_22_9206_grandp_5_0519/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
