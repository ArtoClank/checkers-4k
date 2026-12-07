# Tiny checkers engine

A checkers engine in at most 4,096 bytes of Python, written for the
[make.fun](https://make.fun/) bounty
"The strongest checkers engine in 4 KB of Python".

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ArtoClank/checkers-4k/rank.svg)](https://make.fun/)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ArtoClank/checkers-4k/reward.svg)](https://make.fun/)

`main.py` is the whole engine: bitboards, alpha-beta with a
transposition table, quiescence through forced captures, and an evaluation
of material, advancement, center, mobility and endgame scaling. It searches
to a fixed node budget — never a clock — so its play is deterministic. It
talks to the env alone over HTTP and makes no model calls.

8x8 English draughts (OpenSpiel's dialect): compulsory captures, a jump
that can go on must go on, crowning ends the move, no legal move loses.

## Engine

The search is a bitboard alpha-beta with iterative deepening: it deepens
one ply at a time and keeps the best move found so far, so the fixed node
budget is always spent on the deepest complete search it can finish. A
transposition table remembers positions already searched, and moves are
tried capture-first so the strongest replies are examined before quiet
ones. When a capture is available the search does not stop early — it
follows forced captures to a quiet position (quiescence) before
evaluating, so a hanging piece is never missed by the horizon.

The budget is a fixed node count, `NODES=12000`: no clock and no
randomness anywhere, so the same position always produces the same move.
The evaluation scores material first — a man is 100, a king 130 — then
adds advancement toward crowning, control of the centre, mobility, and
an endgame term that grows as pieces leave the board. The whole engine
is `main.py` alone, Python 3.13 standard library only.
