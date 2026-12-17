# Pager Woke Grandma

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/akdeaso/pager-woke-grandma/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/akdeaso/pager-woke-grandma/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty
[The Funniest Three-Word Production Outage Alert](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318).

## The line

> Pager Woke Grandma (she retired in 2019; the escalation policy didn't)

70 characters, inside the competition gate of 1-140 characters: exactly
three words of alert, then one brief parenthetical reason.

## Why it works

The alert reads like a real incident warning until its third word lands on
the wrong victim: production is down and the pager woke Grandma. That is the
unexpected human consequence, named by role, before any explanation.

The parenthetical then reclassifies the whole incident deadpan. She retired
in 2019 -- an exact year, years ago -- but the escalation policy never did,
so on-call routing still reaches her. The reason is specific production
trouble (pager, escalation policy) and it makes the alert funnier instead of
explaining it: nobody fixed the roster, so the most retired person on it is
still the last line of defense.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program validates the line (1-140 characters, single line, plain ASCII,
exactly three words before the parenthesis, one closing parenthetical)
before writing it atomically.
