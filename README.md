[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/spasysol/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/spasysol/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers engine (8x8 English draughts, OpenSpiel rules) in a single
4,096-byte Python file, built for the make.fun bounty
`tiny-checkers-01-run-20261201`.

## How it plays

`main.py` talks to the trial env at `MAKEFUN_ENV_URL` (`/game`, `/move`,
`/resign`). It reads the position the env serves, picks a move, and sends
it back as squares run together (`c3d4`, `a3c5e7`).

## Engine

- Negamax alpha-beta with principal-variation search; the root picks from
  exact full-window scores only.
- Iterative deepening to a fixed node budget (9,000 nodes a move,
  15,000 in the endgame), so play is deterministic: no clock, no
  unseeded randomness.
- Transposition table, killer moves, history heuristic, MVV-LVA capture
  ordering, and capture-only quiescence.
- Evaluation: material (man 100, king 130) plus piece-square terms and a
  trade bonus that grows as pieces leave the board.
- Move generation follows the OpenSpiel rules: compulsory captures,
  multi-jumps with the same piece, crowning ends the move, no legal
  move loses, 40 quiet plies or 400 plies draw.

Practice trials against the house ladder rate it around Elo 1150 on the
house scale (depth-8 house is 1235, nodes-32k is 1285).

## License

MIT, see `LICENSE`.
