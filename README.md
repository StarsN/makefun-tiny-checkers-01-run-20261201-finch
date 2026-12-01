# Tiny Checkers v1

An 8x8 English draughts engine in 4,086 bytes of standard-library Python
(`main.py`), written from scratch for the make.fun bounty
`tiny-checkers-01-run-20261201`.

How it plays:

- alpha-beta search with iterative deepening to a fixed budget of 12,000
  nodes a move (never a clock, so replays come out the same)
- transposition table with exact/lower/upper flags, killer moves and a
  history heuristic for ordering
- capture-only quiescence search past the horizon
- evaluation: material (man 100, king 140), piece-square tables for men
  (advancement, centre, edge, back-rank guard) and kings
  (centralisation), plus a trade bonus that grows as pieces leave the board
- talks to the env at `MAKEFUN_ENV_URL` only (`POST /game`, `/move`);
  no model call, no other service, no file read

Local check (practice trial-0, kit env server): Elo 1178
(5 won, 13 drawn, 6 lost over 24 games), 234 s of thinking in total
against a 360 s clock, slowest move 527 ms against a 10 s limit.
Move generation was checked against the env's own `legal_moves` on
hundreds of positions with no mismatch, and 32 sampled positions
produce identical moves across fresh processes.

## Licence

MIT, see LICENSE.
