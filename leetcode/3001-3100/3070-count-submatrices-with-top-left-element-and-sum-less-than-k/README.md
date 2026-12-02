# 3070. Count Submatrices with Top-Left Element and Sum Less Than k

You are given a **0-indexed** integer matrix `grid` and an integer `k`.

Return *the **number** of submatrices that contain the top-left element
of the* `grid`, *and have a sum less than or equal to* `k`.

```
grid = [[7,6,3],[6,6,1]], k = 18          ->  4
grid = [[7,2,9],[1,5,0],[2,6,6]], k = 20  ->  6
```

**Constraints:** `m == grid.length`; `n == grid[i].length`; `1 <= n, m
<= 1000`; `0 <= grid[i][j] <= 1000`; `1 <= k <= 10^9`.

## Approaches

A submatrix that holds the top-left element starts at (0, 0), so it is
a prefix (0, 0)..(i, j), one for each cell, and every arm counts the 2D
prefix sums at most k.

| file | mechanism |
|---|---|
| `corner.kara` ★ | a `(rows + 1) x (cols + 1)` prefix table, each entry from the one above, the one to the left, the one diagonally before and the cell. O(mn) |
| `corner_columns.kara` | one array of column sums down to the current row, and a running sum across it gives the row's prefix sums. O(mn) time, O(n) space |
| `corner_staircase.kara` | with no negative values the sums grow down and across, so the prefixes at most k form a staircase; each row's run is no longer than the row above's, and one boundary only moves left. O(mn) to build, O(m + n) to walk |
| `corner_search.kara` | each row of prefix sums is sorted, so `partition_point` counts those at most k; the row's sums come from a `map` whose closure keeps a running total. O(mn) to build, O(m log n) to count |
| `corner_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![0; n + 1]; m + 1]` table indexed from 1 by inclusion-exclusion, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; a 1000 x
1000 grid, LeetCode's largest, of ones with k = 250000, and of values up
to 1000 with k = 10^8; then the total and a checksum over 3000 random
grids of 1 to 20 rows and columns, values from 0 up to 1, 10 or 1000, k
from 1 to the grid's sum plus 1. `corner.py` mirrors the ★ arm and its
output is byte-identical.

```
4 6
595850 523309
3000 random grids: 239344 submatrices, checksum 906732350
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every submatrix by its top, left, bottom and right,
kept when it contains the grid's top-left element, its cells summed one
by one. It draws 2000 random grids of 1 to 5 rows and columns, values
from 0 up to 1, 4 or 29, k from 1 to the grid's sum plus 1, all before
any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the grid transposed: the same count |
| P3 | k at the grid's sum: all rows x columns prefixes |
| P4 | every value and k doubled: the same count |
| P5 | no fewer with k + 1, no more with k - 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, 12061 submatrices: checksum
232063041, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same grids gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the overlap never taken off | P1 721, P3 1219, P6 721 |
| M2 | ★: a sum equal to k left out | P1 760, P3 2000, P6 760 |
| M3 | columns: each column sum restarted every row | P1 1174, P2 757, P6 1174 |
| M4 | columns: a sum equal to k left out | P1 760, P3 2000, P6 760 |
| M5 | staircase: a sum equal to k cut off | P1 760, P3 2000, P6 760 |
| M6 | staircase: the rows above never added | P1 1031, P2 603, P6 1031 |
| M7 | search: a sum equal to k left out | P1 760, P3 2000, P6 760 |
| M8 | search: the sums above never carried down | P1 1174, P2 757, P6 1174 |
| M9 | solution: the overlap never taken off | P1 721, P3 1219, P6 721 |
| M10 | solution: a sum equal to k left out | P1 760, P3 2000, P6 760 |

## Benchmarks

The bench builds 3 grids of 1000 x 1000, LeetCode's largest, values up
to 1000, all first, then counts each 10 times, k from 5 * 10^7 to 5 *
10^8, by the ★ arm in all five languages, a fresh table each call (one
calloc'd block in C). Every implementation prints `3 grids of 1000 x
1000, 10 rounds: checksum 185071323`.

BENCHTAB

## Verification

All five arms print the same output as `corner.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: a nested
`Vec.filled(rows + 1, Vec.filled(cols + 1, 0))`, `for (j, v) in
row.iter().enumerate()`, `row.push(across + if i > 0 { .. } else { 0
})`, and a `map` closure that adds to a captured `across` before it is
`collect`ed.

LeetCode's Rust template took 16 `karac fix` edits in one run, the glue
included: `struct Solution {}` came for the `impl`; `vec![vec![0; n +
1]; m + 1]` became `Vec.filled(m + 1, Vec.filled(n + 1, 0))`;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`, `&Vec<Vec<i64>>` became `ref
Vec[Vec[i64]]`, `|&x|` became `|x|`, `Solution::` became `Solution.`
and the glue's final `as i64` was dropped. The `for i in 1..=m` loops
and their `s[i - 1][j - 1]` reads passed as written.
