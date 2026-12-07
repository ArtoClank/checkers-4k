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
