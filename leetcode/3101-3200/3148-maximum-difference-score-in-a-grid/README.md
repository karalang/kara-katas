# 3148. Maximum Difference Score in a Grid

You are given an `m x n` matrix `grid` consisting of positive integers.
You can move from a cell in the matrix to any other cell that is either
to the bottom or to the right (not necessarily adjacent). The score of
a move from a cell with the value `c1` to a cell with the value `c2` is
`c2 - c1`. You can start at any cell, and you have to make at least one
move. Return the maximum total score you can achieve.

```
grid = [[9,5,7,3],[8,9,6,1],[6,7,14,3],[2,5,3,1]]  ->  9
grid = [[4,3,2],[3,2,1]]                           ->  -1
```

**Constraints:** `m == grid.length`, `n == grid[i].length`,
`2 <= m, n <= 1000`, `4 <= m * n <= 10^5`, `1 <= grid[i][j] <= 10^5`.

## Approaches

A path's total telescopes to its last cell less its first, and a first
cell reaches every other cell below and to the right of it. So each
cell's best as a last cell is itself less the least cell of the
rectangle up and to its left, not counting itself, and that least is
the smaller of the rectangles ending above it and beside it.

| file | mechanism |
|---|---|
| `score.kara` ★ | a table of rectangle minima filled row by row, each cell taking the smaller of the cell above's and the cell beside's (the cell's own rectangle less itself), scoring against it, then adding itself. O(m n) |
| `score_moves.kara` | the best path ending at each cell, built from single steps down or right only (a longer move scores the same as the steps it covers): a path either starts with the step in or extends the best path into the neighbour when that is worth more than nothing. O(m n) |
| `score_rows.kara` | one row of "least so far" values carried down the grid and a running least along the current row, so a cell sees the rows above through the carried row and its own row before it. O(m n) time, O(n) space |
| `score_suffix.kara` | from the far corner: each first cell's best is the largest cell below and to its right, not counting itself, less the cell; the maxima fill in from the bottom right. O(m n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: an `(m + 1) x (n + 1)` table of minima padded with `i32::MAX` and the answer starting at `i32::MIN`, `i32` throughout; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; grids of 316
by 316, 2 by 50000 and 50000 by 2, the constraints' largest, of values up
to `10^5`; then 3000 random grids of 2 to 6 by 2 to 6 values of 1 to 20,
totalled and folded into a checksum (each answer raised by 100 first, so
the fold stays non-negative). `score.py` mirrors the ★ arm, and its
output is byte-identical.

```
9 -1
large grids: 99996 99998 99999
3000 random grids: score sum 45804, checksum 938182410
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every path of moves to any cell strictly to the right in
the same row or strictly below in the same column, each move scoring the
new cell less the old, its best kept for each cell it ends at; a path
either begins with its last move or extends the best path into the cell
it moves from. It draws 2000 random grids of 2 to 6 by 2 to 6 values of
1 to 20, all before any arm answers.

| | property |
|---|---|
| P1 | the score is the literal reading's |
| P2 | the grid transposed: the same score |
| P3 | every value raised by 7: the same score |
| P4 | the grid turned half a turn with every value `v` made `21 - v`: the same score (each path, run backwards) |
| P5 | every value doubled: twice the score |
| P6 | each arm agrees with at least three of the other four |

P4 was first written with every value negated; the Rust solution's
`grid[i][j] - i32::MAX` against its padding then overflowed on the
negative values, which the constraints rule out, so P4 maps the values
to `21 - v` and stays within them.

The differential prints `2000 grids, score sum 30513: checksum
429513491, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same grids, the largest later
cell less earlier cell over every pair of distinct cells with the later
one below and to the right, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the cell itself counted in its own rectangle | P1 8, P6 8 |
| M2 | ★: only the cell above looked at | P1 1125, P2 1755, P6 1125 |
| M3 | moves: a path always extended, even when worth less than nothing | P1 565, P2 1133, P6 565 |
| M4 | moves: the steps from the left never taken | P1 1125, P2 1755, P6 1125 |
| M5 | rows: the carried row never lowered by its own row | P1 565, P2 1133, P6 565 |
| M6 | rows: the running least reset at every cell | P1 370, P2 701, P6 370 |
| M7 | suffix: the cell to the right never looked at | P1 1125, P2 1755, P6 1125 |
| M8 | suffix: the score taken the wrong way round | P1 1950, P4 1900, P6 1950 |
| M9 | solution: the padding taken as 0, not i32.MAX | P1 2000, P3 2000, P4 1251, P6 2000 |
| M10 | solution: the minima never carried | P1 992, P6 992 |

## Benchmarks

The bench runs the ★ arm on six grids of about `10^5` cells, the
constraints' largest, shaped 316 by 316, 2 by 50000, 50000 by 2, 100 by
1000, 1000 by 100 and 250 by 400, of values up to `10^5`; all drawn
before any is answered, each answered 20 rounds over, in all five
languages. Every implementation prints `6 grids of 10^5 cells, 20
rounds: checksum 385024067`.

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

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 17 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`;
`vec![vec![i32::MAX; n + 1]; m + 1]` became `Vec.filled(m + 1,
Vec.filled(n + 1, i32.MAX))`; `i32::MIN` became `i32.MIN`; and in the
glue the `Vec<Vec<...>>` types became `Vec[Vec[...]]`, `|&x|` became
`|x|`, `Solution::` became `Solution.`, and the `as i64` on the result
was dropped. The tuple `let (m, n) = ...` and the `as i32` cast were
kept as written.
