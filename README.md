# tiny checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mlzl1426/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mlzl1426/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An English draughts engine in at most 4,096 bytes of Python, entered in
the make.fun bounty "The strongest checkers engine in 4 KB of Python".
It plays the house ladder through the env at `MAKEFUN_ENV_URL`: a
32-square bitboard with compulsory multi-jumps, negamax alpha-beta with
principal-variation search, a transposition table, killer and history
ordering, capture quiescence, null-move pruning and late-move
reductions under a fixed node budget (never a clock, so replays match).
Evaluation is material with a full-value king, piece-square terms,
mobility, runaway men and a trade-down term.

Run it with `python3 main.py` and `MAKEFUN_ENV_URL` set; it plays every
game of the trial and exits when the env answers `done`.
