# Tiny Checkers Engine

The strongest checkers engine in 4 KB of Python: 32-square bitboards,
negamax alpha-beta with a transposition table, killer/history move ordering,
capture quiescence and iterative deepening to a fixed node budget.
Deterministic — no clock, no unseeded randomness.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bangfadli121-arch/tiny-checkers-01-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bangfadli121-arch/tiny-checkers-01-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Entry for [The strongest checkers engine in 4 KB of Python](https://make.fun/c/tiny-checkers-01-run-20261201).
`main.py` (4,086 bytes) is the whole engine, Python 3.13 standard library only.
It plays the house ladder through the env at `MAKEFUN_ENV_URL`.
