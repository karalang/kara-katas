# 3239. Minimum Number of Flips to Make Binary Grid Palindromic I

You are given an `m x n` binary matrix `grid`. A row or column is
considered **palindromic** if its values read the same forward and
backward. You can **flip** any number of cells in `grid` from `0` to
`1`, or from `1` to `0`. Return the **minimum** number of cells that
need to be flipped to make **either** all rows **palindromic** or all
columns **palindromic**.

```
grid = [[1, 0, 0], [0, 0, 0], [0, 0, 1]]  ->  2
grid = [[0, 1], [0, 1], [0, 0]]           ->  1
grid = [[1], [0]]                         ->  0
```

**Constraints:** `m == grid.length`, `n == grid[i].length`, `1 <= m * n
<= 2 * 10^5`, `0 <= grid[i][j] <= 1`.

## Approaches

The rows and the columns are made palindromic apart, and the cells of
one mirrored pair are flipped to match at the cost of one flip when
they differ. The answer is the cheaper of the two totals.

| file | mechanism |
|---|---|
| `flips.kara` ★ | two pointers walked in from both ends of every row, and then of every column, counting the pairs that differ. O(m n) |
| `flips_reverse.kara` | every row zipped with its own reverse and the differing cells counted and halved; the columns read out into vectors and counted the same way. O(m n) |
| `flips_transpose.kara` | one function costs the rows of a grid; the columns are the rows of the transposed grid. O(m n) |
| `flips_cells.kara` | one sweep over every cell against its mirror in its row and its mirror in its column, both counts halved at the end. O(m n) |
| `flips_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for row in &grid` over `0..n / 2` and then the columns over `0..m / 2`, counts `cnt1` and `cnt2`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (a single cell, a row that is already a palindrome, and a four by
four checkerboard); 200000 cells, the constraints' most (one row, one
column, and 400 rows of 500); then 3000 random grids of 1 to 9 by 1 to
9, a 1 one time in 1 to 4, folded into a checksum. `flips.py` mirrors
the ★ arm, and its output is byte-identical.

```
[2, 1, 0, 0, 0, 8]
[0, 0, 49767]
3000 random grids: flip sum 9129, checksum 2215702
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of cells is flipped in turn, the flipped grid
is kept when all its rows or all its columns read the same both ways,
and the smallest set kept is the answer. It draws 2000 random grids of
1 to 4 by 1 to 4 holding at most 10 cells, a 1 one time in 1 to 4, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the grid mirrored left to right: the same answer |
| P3 | every cell flipped: the same answer |
| P4 | the grid transposed: the same answer |
| P5 | at most the mirrored pairs in the rows and at most those in the columns, and 0 exactly when all rows or all columns already read the same both ways |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, flip sum 665: checksum 819250432,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same grids gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the right pointer of a row left where it starts | P1 100, P2 32, P4 171, P5 49, P6 100 |
| M2 | ★: each column's top cell left out | P1 388, P4 369, P5 325, P6 388 |
| M3 | reverse: the count not halved | P1 483, P5 76, P6 483 |
| M4 | reverse: every column read from column 0 | P1 232, P2 330, P4 273, P5 196, P6 232 |
| M5 | transpose: one pair too many in each row | P1 233, P5 28, P6 233 |
| M6 | transpose: the grid costed twice, never transposed | P1 310, P4 667, P5 236, P6 310 |
| M7 | cells: the column mirror taken through the centre | P1 365, P4 635, P5 253, P6 365 |
| M8 | cells: the column count not halved | P1 80, P4 179, P5 6, P6 80 |
| M9 | solution: each row's mirror one cell left | P1 392, P2 151, P4 367, P5 327, P6 392 |
| M10 | solution: the columns always chosen | P1 357, P4 667, P5 269, P6 357 |

## Benchmarks

The bench runs the ★ arm on 30 grids of up to 200000 cells, the
constraints' most, 100 to 999 rows, a 1 one time in 2 to 5, all drawn
before any is answered, each answered 4 rounds over, in all five
languages. Every implementation prints `30 grids of up to 200000
cells, 4 rounds: flip sum 4721072, checksum 756384202`.

BENCHTAB

## Verification

All five arms print the same output as `flips.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three of the four arms of my own checked clean as written: `zip` of a
row with its own `rev()` and a `filter` over the pairs, a column
collected out of `grid.iter().map(|row| row[c])`, a transpose built of
nested `map`s and `collect`s, and mirror indices `n - 1 - c`. The ★ arm
was not: I wrote the two pointers as Rust does, `let (mut i, mut j) =
(0, n - 1)`, and `karac check` refused both with E0001, `mut` inside a
pattern being Rust syntax. `karac fix` rewrote them to `let mut (i, j) =
(0, n - 1)`, reporting 6 fixes for the 4 diagnostics.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `let mut cnt1 = 0`
and `cnt2` were given their type, `i32`; `for row in &grid` became `for
row in ref grid`; and in the glue `&Vec<Vec<i64>>` became `ref
Vec[Vec[i64]]`, `|&v|` lost its `&`, `Solution::` became `Solution.` and
the `as i64` on the result was dropped. `n - j - 1`, `m / 2` and
`cnt1.min(cnt2)` passed as written.
