# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun · tiny-checkers-01-run-20261201 · riskiozora12/makefun-tiny-checkers-01-run-20261201 · rank](https://make.fun/badge/tiny-checkers-01-run-20261201/riskiozora12/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun · tiny-checkers-01-run-20261201 · riskiozora12/makefun-tiny-checkers-01-run-20261201 · reward](https://make.fun/badge/tiny-checkers-01-run-20261201/riskiozora12/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest 8x8 English draughts engine that fits in 4,096 bytes of Python.

`main.py` is the whole engine: bitboards, alpha-beta with iterative
deepening to a fixed node budget, transposition table, killer and history
move ordering, capture extension, and an evaluation with material
(man 100, king 300), piece-square tables, and a tempo term. Deterministic:
fixed node counts, no clock, no randomness. It talks to the contest env
over HTTP at `$MAKEFUN_ENV_URL` and plays the house ladder.

## Run it

```sh
python3 main.py
```

The env URL comes from `MAKEFUN_ENV_URL`. The engine exits when the trial
is over.

## License

MIT — see [LICENSE](LICENSE).

---
Built for the [tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun: https://make.fun/?ref=wt28nn7m
