[![make.fun](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/riefz86/makefun-u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/riefz86/makefun-u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

# Late Again: Funniest One-Line Excuse

Entry for the [make.fun bounty](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c): one line, under 160 characters, giving the funniest possible excuse for being late to work.

`main.py` (stdlib-only Python) writes the entry to `/output/entry.txt`:

> Sorry I'm late — my smart lock updated overnight and spent the morning refusing to believe I live here.

103 characters, one line, original premise (a smart lock that forgets its owner after a firmware update) — no alarm, no traffic, no dog.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program validates the line (1–159 characters, single line) and re-reads the file after writing to verify a byte-for-byte round trip.
