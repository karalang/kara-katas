# 3225. Maximum Score From Grid Operations

You are given a 2D matrix `grid` of size `n x n`. Initially, all cells
of the grid are colored white. In one operation, you can select any
cell of indices `(i, j)`, and color black all the cells of the `j`th
column starting from the top row down to the `i`th row. The grid score
is the sum of all `grid[i][j]` such that cell `(i, j)` is white and it
has a horizontally adjacent black cell. Return the **maximum** score
that can be achieved after some number of operations.

```
grid = [[0,0,0,0,0],[0,0,3,0,0],[0,1,0,0,0],[5,0,0,3,0],[0,0,0,0,2]]       ->  11
grid = [[10,9,0,0,15],[7,1,0,8,0],[5,20,0,11,0],[0,0,0,1,2],[8,12,1,10,3]]  ->  94
```

**Constraints:** `1 <= n == grid.length <= 100`, `n == grid[i].length`,
`0 <= grid[i][j] <= 10^9`.

## Approaches

Every column ends up black from the top down to some height `h_j`, 0
to `n`. A white cell of column `j` scores when a neighbouring column is
black at its row, so column `j` scores its cells from row `h_j` down to
the taller of its neighbours.

| file | mechanism |
|---|---|
| `score.kara` ★ | column `j`'s score read as the larger of two runs, one paid by each neighbour, and only one kept: a column is open until its left neighbour pays it and paid after, and only an open column takes what its right neighbour pays. A table over (height, open or paid), one step per pair of neighbouring heights. O(n^3) |
| `score_prefix.kara` | the same table, each column step in O(n): a running maximum over the lower heights for a taller right neighbour, and one taken downward from the top for a shorter one. O(n^2) |
| `score_memo.kara` | the same choice read top-down, the best of the columns from `j` on for each height and open or paid, remembered in a flat `Vec[i64]`. O(n^3) |
| `score_valley.kara` | each column scored whole, as stated: a column lower than both neighbours loses nothing by being cleared to 0, so a column above 0 never has both taller, which leaves three kinds of column and O(n) states each. O(n^3) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: column prefix sums in `vec![vec![0i64; n + 1]; n]` and a `vec![[0i64; 2]; n + 1]` table rolled column by column; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (one cell, a 2 x 2, a grid of zeros, and a 3 x 3 whose best
colours its middle column); 100 x 100, the constraints' most (random
values up to 10^9, and every value 10^9); then 1000 random grids of 1 x
1 to 8 x 8 with values of 0 to 20, folded into a checksum. `score.py`
mirrors the ★ arm, and its output is byte-identical.

```
[11, 94, 0, 6, 0, 54]
[3089809838391, 6600000000000]
1000 random grids: score sum 167404, checksum 683578182
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of how far down each column is coloured
black is tried, and each white cell with a black cell to its left or
right in the same row adds its value; the answer is the best total. It
draws 2000 random grids of 1 x 1 to 4 x 4 with values of 0 to 9, all
before any arm answers.

| | property |
|---|---|
| P1 | the score is the literal reading's |
| P2 | the grid mirrored left to right: the same score |
| P3 | every value doubled: twice the score |
| P4 | one cell raised by 1: the same score or one more |
| P5 | between 0 and the sum of the grid, and 0 for a single cell |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, score sum 42369: checksum
162546928, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same grids, trying every choice of
heights with `itertools.product`, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a paid column paid again from the right | P1 753, P2 4, P4 199, P5 56, P6 753 |
| M2 | ★: a paid column never followed by a shorter one | P1 200, P2 293, P6 200 |
| M3 | prefix: a taller right neighbour paying the whole top run | P1 571, P2 664, P6 571 |
| M4 | prefix: height 0 never reached from above | P1 1187, P2 1346, P6 1187 |
| M5 | memo: a paid column paid again from the right | P1 751, P4 199, P5 56, P6 751 |
| M6 | memo: a column paid from the left left open | P1 751, P4 199, P5 56, P6 751 |
| M7 | valley: a cleared column blind to its right neighbour | P1 1060, P2 1364, P6 1060 |
| M8 | valley: a column under its left neighbour left level | P1 540, P4 90, P5 5, P6 540 |
| M9 | solution: a paid column paid again from the right | P1 751, P4 199, P5 56, P6 751 |
| M10 | solution: a column paid from the left left open | P1 751, P4 199, P5 56, P6 751 |

## Benchmarks

The bench runs the ★ arm on 8 grids of 100 x 100, the constraints'
most, with values up to 10^9, all drawn before any is answered, each
answered 3 rounds over, in all five languages. Every implementation
prints `8 grids of 100 x 100, 3 rounds: score sum 74776543976703,
checksum 884200889`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: nested `Vec.filled` tables, a
closure `run` over the prefix sums, `i64.MIN` seeds for running maxima,
a recursion threading `mut memo`, and `open.iter().chain(paid.iter())
.max().unwrap()` for the answer.

The fourth arm was first a table over the heights of the last two
columns, adding each middle column's whole score as stated, O(n^4). It
printed the same 3 lines, in 0.95 s under `karac run`, but took 4 min 36
s under `karac __mir-run`, close to the 300 s each lane run is given, so
the valley arm, O(n^3), took its place.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 21 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `vec![vec![0i64; n +
1]; n]` became `Vec.filled(n, Vec.filled(n + 1, 0))` and `vec![[0i64;
2]; n + 1]` became `Vec.filled(n + 1, [0; 2])`; the `as i64` on
`grid[i][j]` was dropped, the `i32` cell widening into the `i64` sum;
and in the glue `&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&v|` lost
its `&` and `Solution::` became `Solution.`. The `v as i32` cast,
`dp[h][0].max(dp[h][1])` on the array rows, and `.max().unwrap()` passed
as written.
