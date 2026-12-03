# 3257. Maximum Value Sum by Placing Three Rooks II

You are given an `m x n` 2D array `board` representing a chessboard,
where `board[i][j]` represents the value of the cell `(i, j)`. Rooks in
the same row or column attack each other. You need to place three rooks
on the chessboard such that the rooks do not attack each other. Return
the maximum sum of the cell values on which the rooks are placed.

```
board = [[-3, 1, 1, 1], [-3, 1, -3, 1], [-3, 2, 1, 1]]  ->  4
board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]               ->  15
board = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]               ->  3
```

**Constraints:** `3 <= m == board.length <= 500`, `3 <= n ==
board[i].length <= 500`, `-10^9 <= board[i][j] <= 10^9`.

This is kata 3256 with boards up to 500 by 500, which rules out the
O(m^3) triple of rows there; every arm here is near O(m n).

## Approaches

In any best placement each rook can be moved to one of the three best
cells of its own row: the other two rooks block at most two columns, so
one of the row's top three is free and no worse. The same holds for
columns.

| file | mechanism |
|---|---|
| `rooks.kara` ★ | kata 3256's middle arm: for each row that could hold the middle rook, the top three of the per-column maxima over the rows above and over the rows below, kept as running maxima, against the middle row's own top three. O(m n) |
| `rooks_columns.kara` | the same by columns: for each middle column, the top three of the per-row maxima over the columns to its left and to its right, against the column's own top three rows. O(m n) |
| `rooks_filter.kara` | two filters, then a pruned search: only cells among the three best of their row survive, then among those only the three best of their column, at most `3 min(m, n)` cells; sorted best first, a search over triples stops as soon as the best sum still reachable cannot beat the best found. O(m n log(m n)) |
| `rooks_pruned.kara` | kata 3256's pruned arm unchanged: the same search over every cell of the board, sorted best first |
| `rooks_solution.kara` | a Rust solution as LeetCode's Rust users write it: a top-level `fn update(row: &[i32], p: &mut [(i32, usize); 3])` keeping the three best columns by hand-written insertion, a suffix array `vec![[(0, 0); 3]; m]`, and every cell of each middle row tried against the prefix and suffix tops; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's three examples and one
more (a board whose best cell is in no best placement), one line each;
five boards at the constraints' edges (500 by 500 with values from
-10^9 to 10^9, all -10^9, and from -50 to 50; 3 by 500 and 500 by 3),
on one line; then 3000 random boards of 3 to 8 by 3 to 8 with values
from -20 to 20, folded into a sum and a checksum. `rooks.py` mirrors
the ★ arm, and its output is byte-identical.

```
4
15
3
109
221212613 -3000000000 150 218802086 211953147
3000 random boards: best sum 144553, checksum 313328424
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every triple of cells, kept when its rows and its
columns are all different. It draws 2000 random boards of 3 to 6 by 3
to 6 with values from -9 to 9, so that ties are common, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the transposed board has the same answer |
| P3 | every cell raised by 5: the answer raised by 15 |
| P4 | rows and columns both reversed: the same answer |
| P5 | no less than the main diagonal's first three cells, no more than the three largest cells together |
| P6 | each arm agrees with at least three of the other four |

The differential is kata 3256's with the arms swapped and the boards
one larger. It prints `2000 boards, best sum 39253: checksum 335881779,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same boards, over every choice of three rows
and an ordered choice of three columns, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the rows above kept as per-column minima | P1 894, P2 1329, P4 1327, P6 894 |
| M2 | ★: the rows below a middle row taken to include it | P1 364, P2 601, P4 501, P6 364 |
| M3 | columns: the columns right of a middle column taken to include it | P1 359, P2 601, P4 536, P6 359 |
| M4 | columns: the columns to the left remembered only one column back | P1 478, P2 779, P4 779, P6 478 |
| M5 | filter: two cells kept per row and per column, not three | P1 154, P2 123, P3 31, P4 93, P5 38, P6 154 |
| M6 | filter: each group's worst cells kept, in ascending order | P1 1999, P2 465, P4 1062, P5 1770, P6 1999 |
| M7 | pruned: the cells searched worst first | P1 1999, P2 445, P4 1099, P5 1761, P6 1999 |
| M8 | pruned: the last cell in order never searched | P1 2, P4 1, P5 1, P6 2 |
| M9 | solution: the rooks above and below allowed one column | P1 523, P2 840, P6 523 |
| M10 | solution: the rows above taken to include the middle row | P1 1384, P2 1661, P4 1614, P5 61, P6 1384 |

## Benchmarks

The bench runs the ★ arm on 16 boards of 500 rows by 500 columns, the
constraints' most, with values from -10^9 to 10^9, all drawn before any
is answered, in all five languages. Each language builds a small
growable list of top cells for every row's suffix, every row and every
prefix, as the Kāra arm does. Every implementation prints `16 boards of
500 by 500: best sum 3539134785, checksum 876486085`.

BENCHTAB

## Verification

All five arms print the same output as `rooks.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written; two of them are kata
3256's. The columns arm's `column(board, c)`, a `board.iter().map(|row|
row[c]).collect()` into a `Vec[i64]`, and the filter arm's
`best_three_by(best_three_by(all, m, true), n, false)`, which clones and
sorts a borrowed vector of tuples and keeps a count per group in a
`Vec.filled(groups, 0)`, passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 36 fixes; a second run found nothing left. `row: &[i32]` became
`row: Slice[i32]` and `p: &mut [(i32, usize); 3]` became `p: mut ref
Array[(i32, i64), 3]`; `vec![[(0, 0); 3]; m]` became `Vec.filled(m, [(0,
0); 3])`; `update(&board[i], &mut p)` became `update(board[i], mut p)`;
`i32::MIN` and `i64::MIN` became `i32.MIN` and `i64.MIN`; each `for &(y,
k) in &p` became `for (y, k) in ref p`; `&&` became `and`; and `struct
Solution {}` was added. In `x as i64 + y as i64 + z as i64` the last
cast was removed by the `lossless_cast` lint (W0310): with the left side
already an `i64`, an `i32` on the right widens implicitly in the
operator, as design.md §5 specifies. The lint does not flag `y as i64`,
whose partner `x as i64` is itself a cast, so the first two casts stay.
The suffix array `suf[i] = p` copy of a fixed array and the in-place
`p[2] = p[1]` shifts passed as written.
