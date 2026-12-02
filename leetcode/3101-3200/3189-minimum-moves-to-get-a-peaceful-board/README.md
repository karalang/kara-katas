# 3189. Minimum Moves to Get a Peaceful Board

Given a 2D array `rooks` of length `n`, where `rooks[i] = [xi, yi]` is
the position of a rook on an `n x n` chess board, move the rooks one
cell at a time, vertically or horizontally to an adjacent cell, until
the board is peaceful: exactly one rook in each row and each column.
Return the minimum number of moves. At no point can two rooks be in the
same cell.

```
rooks = [[0, 0], [1, 0], [1, 1]]  ->  3
rooks = [[0, 0], [0, 1], [0, 2], [0, 3]]  ->  6
```

**Constraints:** `1 <= n == rooks.length <= 500`, `0 <= xi, yi <= n -
1`, no two rooks on the same cell.

## Approaches

A move changes a rook's row or its column, never both, so the two axes
are independent: along each, the rooks' lines must become `0 .. n - 1`
one each, and a sorted rook matched to the line of its rank is never
beaten by a crossing match. That the rule against two rooks on one cell
costs nothing extra is checked, not assumed: the differential's
literal reading forbids it and agrees on every board it draws.

| file | mechanism |
|---|---|
| `moves.kara` ★ | along each axis the rooks counted per line, and the running surplus of rooks over lines, which must each cross the next boundary, summed. O(n) |
| `moves_sorted.kara` | along each axis the lines sorted and each matched to its rank, the distances summed. O(n log n) |
| `moves_queue.kara` | the rows and then the columns collected into a `PriorityQueue`, popped smallest first, the k-th popped going to line k. O(n log n) |
| `moves_match.kara` | along each axis two pointers, one over the rooks counted per line and one over the targets, matching unit by unit. O(n) |
| `moves_solution.kara` | a Rust solution as LeetCode's Rust users write it: `xs` and `ys` collected, `sort_unstable`, and one loop over both; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one rook, already at peace; a column of three, 0 + 1 + 2 moves;
and a permuted diagonal, at peace); 40 boards of 500 rooks, the
constraints' largest, folded; then 3000 random boards of 1 to 9 rooks,
folded into a checksum. A board's rooks are drawn on distinct cells, a
cell drawn again while it is taken. `moves.py` mirrors the ★ arm, and
its output is byte-identical.

```
[3, 6, 0, 3, 0]
40 boards of 500 rooks: moves sum 309688, checksum 462485784
3000 random boards: moves sum 18067, checksum 417920007
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, without the independence of the axes: a breadth-first
search over whole boards, each a bit mask of the taken cells, where a
move takes one rook to a free neighbouring cell, until every row and
every column holds one rook. It draws 2000 random boards of 1 to 4
rooks, all before any arm answers.

| | property |
|---|---|
| P1 | the moves are the literal reading's |
| P2 | the board transposed: the same moves |
| P3 | the board turned upside down: the same moves |
| P4 | the rooks listed in reverse: the same moves |
| P5 | no moves exactly when the board is already at peace, and never more than 2 (n - 1) a rook |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 boards, moves sum 2998: checksum
335293925, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python search over the same boards gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a line's own rook counted as surplus | P1 2000, P3 919, P5 1269, P6 2000 |
| M2 | ★: the rows spread twice, the columns never | P1 1048, P2 1048, P5 349, P6 1048 |
| M3 | sorted: the lines never sorted | P1 1213, P3 1100, P4 1260, P5 172, P6 1213 |
| M4 | sorted: the largest line sent to line 0 | P1 1497, P5 209, P6 1497 |
| M5 | queue: every other line skipped | P1 1497, P3 584, P5 209, P6 1497 |
| M6 | queue: the columns queued as the rows | P1 1048, P2 1048, P5 362, P6 1048 |
| M7 | match: a matched rook never taken off its line | P1 1489, P3 440, P5 209, P6 1489 |
| M8 | match: a move up cancelling a move down | P1 814, P3 919, P5 717, P6 814 |
| M9 | solution: the columns never sorted | P1 900, P2 973, P4 1117, P5 121, P6 900 |
| M10 | solution: a column move up cancelling one down | P1 480, P2 739, P5 376, P6 480 |

## Benchmarks

The bench runs the ★ arm on 200 boards of 500 rooks, the constraints'
largest, on distinct cells, all drawn before any is answered, each
answered 200 rounds over, in all five languages. The C mirror marks the
taken cells in an array while it draws, C having no set; the others use
their set. Every implementation prints `200 boards of 500 rooks, 200
rounds: moves sum 286680200, checksum 923889588`.

BENCHTAB

## Verification

All five arms print the same output as `moves.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 20 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`;
`sort_unstable()` became `sort()`; `let mut ans = 0` gained `: i32`;
and in the glue `|&x|` lost its `&`, `Solution::` became `Solution.`,
and the `as i64` on the `i32` answer was dropped, a widening on its
own. The `i as i32` casts and the `x as i32` cast were kept as written.
