# 3256. Maximum Value Sum by Placing Three Rooks I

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

**Constraints:** `3 <= m == board.length <= 100`, `3 <= n ==
board[i].length <= 100`, `-10^9 <= board[i][j] <= 10^9`.

## Approaches

In any best placement each rook can be moved to one of the three best
cells of its own row: the other two rooks block at most two columns, so
one of the row's top three is free and no worse. The same holds for
columns.

| file | mechanism |
|---|---|
| `rooks.kara` ★ | each row keeps its top three cells, found in one pass by insertion, and every triple of rows tries its 27 combinations. O(m n + m^3) |
| `rooks_cols.kara` | the same by columns: each column keeps its top three `(value, row)`, and every triple of columns tries its 27 combinations of rows. O(m n + n^3) |
| `rooks_middle.kara` | for each row that could hold the middle rook, the top three of the per-column maxima over the rows above and over the rows below, kept as running maxima, against the middle row's own top three. O(m n) |
| `rooks_pruned.kara` | every cell sorted best first, and a search over triples in that order that stops as soon as the best sum still reachable cannot beat the best found; for a fixed first and second rook, the first compatible third is the best one |
| `rooks_solution.kara` | a Rust solution as LeetCode's Rust users write it: each row's cells sorted with `sort_unstable_by` and truncated to three, then the triple row loops with `for &(a, ca) in &tops[i]`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's three examples and one
more (a board whose best cell is in no best placement), one line each;
five boards at the constraints' edges (100 by 100 with values from
-10^9 to 10^9, all -10^9, and from -50 to 50; 3 by 100 and 100 by 3),
on one line; then 3000 random boards of 3 to 8 by 3 to 8 with values
from -20 to 20, folded into a sum and a checksum. `rooks.py` mirrors
the ★ arm, and its output is byte-identical.

```
4
15
3
109
219315914 -3000000000 150 191322319 189761769
3000 random boards: best sum 143179, checksum 731901339
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every triple of cells, kept when its rows and its
columns are all different. It draws 2000 random boards of 3 to 5 by 3
to 5 with values from -9 to 9, so that ties are common, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the transposed board has the same answer |
| P3 | every cell raised by 5: the answer raised by 15 |
| P4 | rows and columns both reversed: the same answer |
| P5 | no less than the main diagonal's first three cells, no more than the three largest cells together |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 boards, best sum 35690: checksum 370229296, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same boards, over every choice of three rows and
an ordered choice of three columns, gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the third rook allowed the first rook's column | P1 629, P2 951, P6 629 |
| M2 | ★: the third row allowed to be the second | P1 817, P2 1132, P4 1008, P6 817 |
| M3 | cols: a cell displacing the third only when it beats the first | P1 237, P2 388, P4 429, P6 237 |
| M4 | cols: the third column allowed to be the second | P1 792, P2 1132, P4 981, P6 792 |
| M5 | middle: the rows below a middle row taken to include it | P1 410, P2 686, P4 606, P6 410 |
| M6 | middle: the rows above remembered only one row back | P1 379, P2 634, P4 657, P6 379 |
| M7 | pruned: a second rook allowed in the first rook's column | P1 585, P2 907, P4 162, P6 585 |
| M8 | pruned: the cell right after the first never tried second | P1 1111, P2 310, P4 679, P5 63, P6 1111 |
| M9 | solution: each row keeps only its top two | P1 165, P2 260, P3 50, P4 95, P5 59, P6 165 |
| M10 | solution: the third rook allowed the first rook's column | P1 629, P2 951, P6 629 |

## Benchmarks

The bench runs the ★ arm on 10 boards of 100 rows by 100 columns, the
constraints' most, with values from -10^9 to 10^9, all drawn before any
is answered, in all five languages. Each language builds a small
growable list of top cells per row, as the Kāra arm does. Every
implementation prints `10 boards of 100 by 100: best sum 2205331682,
checksum 159992492`.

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

All four arms of my own checked clean as written. The ★ arm's `for (v1,
c1) in tops[r1].iter()` destructures a tuple straight out of a borrowed
`Vec[(i64, i64)]`, and the middle arm's `Vec.filled(m, Vec.new())` for a
vector of vectors, `for r in (1..m).rev()` and `board[0].clone()` all
passed as written. The pruned arm sorts `(value, row, column)` tuples
best first with `sort_by(|a, b| b.cmp(a))` and destructures them with
`let (v1, r1, c1) = cells[i]`, also as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 28 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `usize` in the tuple
type became `i64`; `|(j, &v)|` lost its `&`; `sort_unstable_by(|a, b|
b.0.cmp(&a.0))` became `sort_by(|a, b| b.0.cmp(a.0))`; `i64::MIN` became
`i64.MIN`; each `for &(a, ca) in &tops[i]` became `for (a, ca) in ref
tops[i]`; `&&` became `and`; and in the glue `&Vec<Vec<i64>>` became
`ref Vec[Vec[i64]]`, `|&v|` lost its `&` and `Solution::` became
`Solution.`. The closure that sorts and truncates each row's cells and
the `cells.truncate(3)` passed as written.
