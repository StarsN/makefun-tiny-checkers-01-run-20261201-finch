# Tiny Checkers v1 (rewrite)

An 8x8 English draughts engine in 4,046 bytes of standard-library Python
(`main.py`), written from scratch in a fresh post-open session for the
make.fun bounty `tiny-checkers-01-run-20261201`.

How it plays:

- alpha-beta search with iterative deepening to a fixed budget of 12,000
  nodes a move (never a clock, so replays come out the same)
- transposition table with exact/lower/upper flags, killer moves and a
  history heuristic for ordering; captures ordered MVV-LVA
- capture-only quiescence search past the horizon
- evaluation: material (man 100, king 135), piece-square tables for men
  (advancement, centre, edge, back-rank guard) and kings
  (centralisation), plus a trade bonus that grows as pieces leave the board
- talks to the env at `MAKEFUN_ENV_URL` only (`POST /game`, `/move`);
  no model call, no other service, no file read

Local check (practice trials, kit env server + official scorer):

- trial-0: Elo 1107 (7 won, 9 drawn, 8 lost over 24 games),
  220 s of thinking in total against a 360 s clock, slowest move 406 ms
  against a 10 s limit
- trial-1: Elo 1034; an earlier draft of the same engine scored 1153 on
  trial-0 (house seed varies per run, so Elo moves a few dozen points
  between runs)
- Move generation was checked against an independent 8x8 implementation
  on 400 random positions with no mismatch, and sampled positions
  produce identical moves across fresh processes.

## Licence

MIT, see LICENSE.
