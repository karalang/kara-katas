# 3283. Maximum Number of Moves to Kill All Pawns

There is a 50 x 50 chessboard with one knight and some pawns on it. You
are given two integers `kx` and `ky` where `(kx, ky)` denotes the
position of the knight, and a 2D array `positions` where `positions[i]
= [xi, yi]` denotes the position of a pawn. Alice and Bob play a
turn-based game, where Alice goes first. In each player's turn, the
player selects a pawn that still exists on the board and captures it
with the knight in the fewest possible moves. The player may select any
pawn, not necessarily the one that can be captured in the least number
of moves. In the process of capturing the selected pawn, the knight may
pass other pawns without capturing them. Alice tries to maximize the
sum of the number of moves made by both players until there are no more
pawns on the board, whereas Bob tries to minimize them. Return the
maximum total number of moves made during the game that Alice can
achieve, assuming both players play optimally.

```
kx = 1, ky = 1, positions = [[0,0]]              ->  4
kx = 0, ky = 2, positions = [[1,1],[2,2],[3,3]]  ->  8
kx = 0, ky = 0, positions = [[1,2],[2,4]]        ->  3
```

**Constraints:** `0 <= kx, ky <= 49`, `1 <= positions.length <= 15`,
`positions[i].length == 2`, `0 <= positions[i][0], positions[i][1] <=
49`, all `positions[i]` are unique, the input is generated such that
`positions[i] != [kx, ky]` for all `0 <= i < positions.length`.

## Approaches

Every capture is a shortest knight path, so the game needs only the
distances between the pawns and the knight's start, and a state is the
set of pawns taken with the pawn the knight stands on; whose turn it is
follows from how many are taken.

| file | mechanism |
|---|---|
| `pawns.kara` ★ | one breadth-first search over a `VecDeque` from every pawn and the start, then the game top down, remembered in a table indexed by (mask, pawn). O(n 2500 + 2^n n^2) |
| `pawns_table.kara` | the same game filled bottom up, every mask from the full set down to none, so each successor is done first. O(n 2500 + 2^n n^2) |
| `pawns_map.kara` | top down with a `Map` keyed by (mask, pawn), the turn passed down as a flag, the distances grown a frontier at a time. O(n 2500 + 2^n n^2) expected |
| `pawns_layers.kara` | bottom up by layers: the masks with `k` pawns taken walked with Gosper's hack, `k` from `n - 1` down to 0. O(n 2500 + 2^n n^2) |
| `pawns_solution.kara` | a Rust solution as LeetCode's Rust users write it: a 3-D table of distances per pawn and cell, and a nested recursive `dfs` over the last pawn, the pawns left and whose turn it is; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and one
more (a pawn in the far corner from a knight at (0, 0)), on one line;
15 pawns, the constraints' most, on one random board and 10 on two
more, on one line; then 300 random boards of 1 to 6 pawns, folded into
a sum and a checksum. `pawns.py` mirrors the ★ arm, and its output is
byte-identical.

```
[4, 8, 3, 34]
[188, 113, 123]
300 random boards: move sum 13775, checksum 840911896
```

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each knight distance as the first move count whose set of
reachable cells, grown a move at a time, holds the target, and the whole
game tree played out, every order of captures, Alice taking the larger
total and Bob the smaller at each turn, with nothing remembered. It
draws 200 random boards with the knight and 1 to 5 pawns inside a 10 by
10 square placed anywhere on the board, so that edges and corners are
reached, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer is at least the number of pawns and at most that many times the longest distance between two points |
| P3 | the board mirrored top to bottom: the same answer |
| P4 | the pawns listed in reverse order: the same answer |
| P5 | the board transposed: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `200 boards, move sum 1999: checksum 250453891, 6000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same boards, over the whole game tree, gives the same sum
and checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: Bob moving first | P1 112, P6 112 |
| M2 | ★: each capture one move longer | P1 200, P2 81, P6 200 |
| M3 | table: the game with no pawn taken never filled in | P1 200, P2 200, P6 200 |
| M4 | table: the rest of the game read from where the knight stood | P1 163, P2 27, P6 163 |
| M5 | map: the turn never passed on | P1 103, P6 103 |
| M6 | map: each result remembered without the knight's pawn | P1 50, P4 66, P6 50 |
| M7 | layers: Bob moving first | P1 112, P6 112 |
| M8 | layers: the opening position taken as pawn 0, not the knight's square | P1 200, P2 200, P6 200 |
| M9 | solution: Alice taking the shorter total | P1 200, P2 200, P6 200 |
| M10 | solution: each distance measured from the pawn being taken | P1 200, P2 200, P6 200 |

M8 was at first Gosper's hack shifting one place too few, `>> 1` for `>>
2`. Under both backends the program stopped on the overflow check at
`gap[at][next] + rest[mask | 1 << next][next]`, a crash rather than a
failed property, so it was replaced by the M8 above.

## Benchmarks

The bench runs the ★ arm on 6 boards of 15 pawns, the constraints'
most, with the knight placed at random, all drawn before any is
answered, in all five languages. Rust and Python use their `VecDeque`
and `deque` for the search; C and Go a plain array as the queue. Every
implementation prints `6 boards of 15 pawns: move sum 1068, checksum
535361333`.

BENCHTAB

## Verification

All five arms print the same output as `pawns.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

The four arms of my own use `while let Some((cx, cy)) =
queue.pop_front()` on a `VecDeque[(i64, i64)]`, `mask.count_ones()`, a
recursive `play` taking the table as `mut ref Vec[Vec[i64]]`, a
`Map[(i64, i64), i64]` read with `if let Some(known) = seen.get((mask,
at))`, and `*totals.iter().max().unwrap()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 63 fixes; a second run found nothing left. The nested `fn dfs`
was moved above the `impl`, since Kāra has no nested items, its `usize`
parameters becoming `i64` and its `&Vec<..>` and `&mut Vec<..>`
parameters `ref Vec[..]` and `mut ref Vec[..]`; the `use
std::collections::VecDeque;` line gave way to `struct Solution {}`; the
two nested `vec![..]` tables became nested `Vec.filled(..)`; the
knight's steps took `i32` suffixes on their first pair;
`VecDeque::new()`, `i32::MAX` and `Solution::` took `.`; `&&` became
`and`; the `as usize` casts inside index brackets were dropped and the
two on the pawn's coordinates in `dfs` became `as i64`; `&positions,
&dist, &mut f` at the call became `positions, dist, mut f`; and in the
glue the closing `as i64` and `|&v|`'s `&` were dropped.
