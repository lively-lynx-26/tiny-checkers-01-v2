# Tiny Checkers v2 — 4KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lively-lynx-26/tiny-checkers-01-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lively-lynx-26/tiny-checkers-01-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in under 4,096
bytes of Python 3.13 standard library, in a single file: `main.py`.

- Bitboard board (32 dark squares), PVS alpha-beta with a transposition table,
  LMR and capture quiescence, iterative deepening to a fixed deterministic
  node budget per move (30,000 early, stepping down late in the trial so the
  360 s clock never runs out), never a clock, so replays match move for move.
- Evaluation: material (man 100, king 140) plus man advancement, a back-rank
  guard bonus, and a king centre term.
- It plays a whole trial through the env at `MAKEFUN_ENV_URL`
  (`POST /game`, `POST /move`), within 360 s of thinking for 24 games.

Built from scratch for
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
on make.fun. MIT licensed.
