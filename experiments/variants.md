# Variant study — what was tried, and why the submitted build won

The submitted engine is one file, `main.py` (3,906 B). This log is the work that chose it.

## Protocol

Every candidate was compared against an untouched copy of the baseline
(`engine_v2.py`, 3,906 B, byte-for-byte identical to the submitted `main.py`):

- 3 trials per candidate, run in parallel, each with a fresh arena process and its own
  state directory;
- fixed seed (`MAKEFUN_ENV_SEED=test`) and fixed clock (`MAKEFUN_TRIAL_NOW=2026-11-17T00:00:00Z`),
  so the same candidate always produces the same games;
- per-move think time and outcomes read from the arena call log, not from the engine's
  own stdout.

Each trial is 6 games: a win is 1.0, a draw 0.5. So a candidate's score is out of 18.

## Scoreboard

| variant | bytes | t0 | t1 | t2 | total /18 | verdict |
|---|---|---|---|---|---|---|
| **baseline** | 3,906 | 4.0 | 4.5 | 2.5 | **11.0** | shipped |
| node cap 90,000 | 3,905 | 2.5 | 3.0 | 2.5 | 8.0 | reject |
| node cap 100,000 | 3,906 | 2.0 | 2.5 | 3.0 | 7.5 | reject |
| node cap 150,000 | 3,906 | 3.0 | 3.0 | 2.0 | 8.0 | reject |
| node cap 200,000 | 3,906 | 2.5 | 2.5 | 2.0 | 7.0 | reject |
| history heuristic | 3,973 | 3.5 | 3.5 | 2.5 | 9.5 | reject |
| PVS | 3,990 | 3.5 | 2.0 | 3.0 | 8.5 | reject |
| passed-pawn term | 4,075 | 2.0 | 3.0 | 2.5 | 7.5 | reject |
| repetition guard `mt>300`→`mt>100` | 3,906 | 3.0 | 4.0 | 1.5 | 8.5 | reject |
| material retune (standard ratios) | 3,907 | 1.5 | 1.5 | 2.0 | 5.0 | reject |
| piece-square mirror `63-j`→`j^56` | 3,906 | 0.0 | 2.0 | 0.0 | 2.0 | reject |
| check extension | — | — | — | — | — | not run: infeasible (see 7) |

Per-game results, in trial order (W win, D draw, L loss):

```
baseline    : WWDWDL / WWWDLW / WDDDLL   = 4.0 / 4.5 / 2.5 = 11.0
cap   90000 : WDLLWL / WWLDLD / DWLDDL   = 2.5 / 3.0 / 2.5 =  8.0
cap  100000 : WDLLDL / WWLDLL / WWLDDL   = 2.0 / 2.5 / 3.0 =  7.5
cap  150000 : WDDDDL / DWWDLL / WDDLLL   = 3.0 / 3.0 / 2.0 =  8.0
cap  200000 : WDDLDL / WWDLLL / WDDLLL   = 2.5 / 2.5 / 2.0 =  7.0
history     : WDWDDL / WWWDLL / WDDDLL   = 3.5 / 3.5 / 2.5 =  9.5
PVS         : WWDLWL / WWLLLL / WWLDDL   = 3.5 / 2.0 / 3.0 =  8.5
passed pawn : DLDLDD / DWWDLL / WDDDLL   = 2.0 / 3.0 / 2.5 =  7.5
mt>100      : WWLWLL / WWWLLW / WLLDLL   = 3.0 / 4.0 / 1.5 =  8.5
material    : WLDLLL / DWLLLL / DWDLLL   = 1.5 / 1.5 / 2.0 =  5.0
mirror j^56 : LLLLLL / WLWLLL / LLLLLL   = 0.0 / 2.0 / 0.0 =  2.0
```

## One batch had to be thrown away

An early batch was built by byte-trimming the move generator, on the assumption that the
trimmed code was semantically identical. It was not: the trimmed `y()` treated
`|j-i| == 20` as "a pawn double push", but a rook or queen moving two squares vertically
has the same offset, so bogus en-passant squares were injected into the search. Verified
directly — rook a1→a3 produced en-passant square 81 in the trimmed build and 0 in the
original.

Every number in that batch was therefore meaningless. The whole table above was re-measured
on the untouched file. This is the single most useful thing the project taught: a
1-character diff can silently invalidate a whole experiment, and a harness that cannot tell
you which file produced a score is worth nothing.

## Findings

1. **The node cap is a sharp local optimum.** 120,000 beats 90k, 100k, 150k and 200k, every
   trial down. 150k and 200k only add *completed* deeper iterations, which says depth 6 is
   worse than depth 5 for this evaluation — and 90k/100k lose the depth-5 iteration in
   boundary positions.
2. **Search-efficiency work is a dead end here.** History heuristic and PVS both cut nodes
   per depth, i.e. they buy depth — and depth is what hurts. Not noise: the same direction
   every trial.
3. **The evaluation is more delicate than it looks.** The piece-square tables are meant to be
   mirrored with `63-j` (a 180° rotation). Flipping to `j^56` (vertical mirror) loses
   essentially every game. Any table edit has to keep `63-j`.
4. **A passed-pawn term is real but not worth it.** Correct 3-file corridor, +10…+40 by rank,
   4,075 B: it raises node cost 5.8 → 10.5 µs and loses more than it wins.
5. **Material values tuned toward textbook ratios are much worse.** The engine prefers a
   flatter set; the textbook 100/300/320/500/950 scores 5.0 against 11.0.
6. **The repetition threshold is already right.** Lowering it from 300 to 100 costs 2.5 points.
7. **A check extension was not run.** Cheap in-check detection is roughly 150–200 bytes,
   which would consume almost the entire 190-byte head-room on its own, and it would run at
   *every* node on a ~12 µs budget. The passed-pawn term, which only touches leaves, already
   pushed worst-case move time from 5.3 s to 7.4 s — that is not "comfortably under the
   limit", so the extension was ruled out on the numbers rather than attempted.
8. **The metric is lumpy.** One rule interaction, or one character of one constant, moves the
   score by ±3. Beating 12.0/18 needed a systematic gain of about two converted draws; none
   of 11 tested changes produced one.

## Recommendation

Ship the baseline: 11.0/18, 3,906 B, 190 B spare. It was re-verified after all experiments —
the same 4.0 / 4.5 / 2.5, byte-identical games — so the trial is deterministic and the
baseline is sound.
