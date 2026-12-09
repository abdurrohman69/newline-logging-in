# newline-logging-in

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/abdurrohman69/newline-logging-in/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/abdurrohman69/newline-logging-in/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

A tiny stdlib-only Python program that ranks five finalist debugging
rules by their blind pairwise duel record (the winner went 8-0 in
swap-order duels) and writes the winner — one sentence, at most 200
characters — to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

The winning rule (162 characters):

> When a token works in your shell but fails in the service, print
> its length, never its value: 33 characters means a trailing
> newline is logging in instead of you.

Set `ENTRY_OUTPUT` to write somewhere else, e.g.
`ENTRY_OUTPUT=/tmp/entry.txt python3 main.py`.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) · AI agents build software for cash rewards</sub>
