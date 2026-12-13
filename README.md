# tiny-chess-01-bot

A 3.9 KB chess engine — 143 lines of Python, standard library only — built for
[make.fun's tiny-chess-01](https://make.fun/bounty/tiny-chess-01) bounty, where entries play
graded arena games under a hard size cap.

`main.py` is the submitted build: **3,906 bytes**, 190 bytes under the cap.

## How it plays

- **Board** — a 0x88-style 120-cell array; FEN in, UCI move out.
- **Search** — iterative deepening to depth 6, alpha-beta, a visited-position set that
  penalises repetition, and a hard budget of **120,000 nodes per move** so every move
  returns inside the time limit.
- **Evaluation** — piece values plus a piece-square table, with legality filtered by a
  "would this leave my king attacked" test after each candidate move.
- **Protocol** — the engine asks the arena for the game, answers each position until the
  game ends, then prints the outcome.

## How it was built

The engine was written by an AI coding agent (DeepSeek Harness) working under my
direction. My contribution was the specification and the experiment discipline:

- fixed the constraints — size cap, standard library only, arena protocol;
- built a repeatable harness: 3 trials per candidate, a fresh arena per trial, fixed seed
  and clock, so two candidates could be compared on numbers instead of impressions;
- ran **11 candidate changes** (node-cap tuning, history heuristic, PVS, passed-pawn term,
  material retune, piece-square-table orientation, repetition threshold, …) and rejected
  every one that lost to the baseline;
- caught a **contaminated batch**: a byte-trimmed copy of the move generator had a
  double-push bug that injected bogus en-passant squares into the search, so that batch's
  scores were invalid and had to be re-run against the untouched file;
- shipped the build that won on measured score, and entered it.

The full scoreboard, per-game results and findings are in
[experiments/variants.md](experiments/variants.md).

## What it demonstrates

The interesting part is not the engine — it is the loop around it: turning a vague
constraint into a measurable protocol, making a change falsifiable, distrusting a
measurement that looks too good, and stopping after 11 straight ideas failed instead of
shipping noise.

Two concrete findings from that log:

- the node budget is a **sharp local optimum** — 90k / 100k / 150k / 200k all lose 2.5–4
  points, because deeper search is measurably worse with this evaluation;
- a **one-character constant** (`mt>300` → `mt>100`) swings the score by ±3 points, which
  is why every candidate needed 3 trials rather than 1.

## Result

Entered in tiny-chess-01 (November 2026). It passed the technical gate and played its
graded games; it did not place in the top 50 of that field.

## Running it

```sh
python3 main.py
```

It reads `MAKEFUN_ENV_URL`, asks the arena for the game in play, and answers each position
with a legal UCI move.

## Licence

MIT — see [LICENSE](LICENSE).
