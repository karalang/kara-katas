# 3071. Minimum Operations to Write the Letter Y on a Grid

You are given a **0-indexed** `n x n` grid where `n` is odd, and
`grid[r][c]` is `0`, `1`, or `2`.

We say that a cell belongs to the Letter **Y** if it belongs to one of
the following:

- The diagonal starting at the top-left cell and ending at the center
  cell of the grid.
- The diagonal starting at the top-right cell and ending at the center
  cell of the grid.
- The vertical line starting at the center cell and ending at the
  bottom border of the grid.

The Letter **Y** is written on the grid if and only if:

- All values at cells belonging to the Y are equal.
- All values at cells not belonging to the Y are equal.
- The values at cells belonging to the Y are different from the values
  at cells not belonging to the Y.

Return *the **minimum** number of operations needed to write the letter
Y on the grid given that in one operation you can change the value at
any cell to* `0`, `1`, *or* `2`.

```
grid = [[1,2,2],[1,1,0],[0,1,0]]                                         ->  3
grid = [[0,1,0,1,0],[2,1,0,1,2],[2,2,2,0,1],[2,2,2,2,2],[2,1,2,2,2]]     ->  12
```

**Constraints:** `3 <= n <= 49`; `n == grid.length == grid[i].length`;
`0 <= grid[i][j] <= 2`; `n` is odd.

## Approaches

The Y takes one value a and the rest another value b, six ordered
pairs in all; every arm prices each pair by the cells that hold
something else and keeps the cheapest.

| file | mechanism |
|---|---|
| `letter.kara` ★ | one pass counts each value on the Y and off it, a cell on the Y when it is on a diagonal above the centre row or in the centre column below; each pair's cost comes from the six counts. O(n^2) |
| `letter_scan.kara` | a predicate `on_letter(n, i, j)`, and the grid walked once per pair, counting the cells that would change. O(n^2), six times over |
| `letter_strokes.kara` | the Y's cells collected into a `Set[(i64, i64)]` by drawing its three strokes, counts over the whole grid and over the set, and the cells kept made as many as possible. O(n^2) |
| `letter_pairs.kara` | the counts gathered by `filter` over every cell's coordinates through two closures, the six pairs written out as tuples and their costs reduced by `min`. O(n^2) per pair |
| `letter_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `[i32; 3]` counts, a three-part test `a \|\| b \|\| c` for the Y, the six pairs searched from `i32::MAX`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; a 49 x 49
grid, LeetCode's largest, of zeros (the 73 cells of the Y change), and
one whose value is (i + 2j) % 3; then the total and a checksum over
5000 random grids of odd size 3 to 25, values from 0 up to 1 or 2, one
in four with a Y already drawn. `letter.py` mirrors the ★ arm and its
output is byte-identical.

```
3 12
73 1576
5000 random grids: 659086 operations, checksum 475003714
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the three strokes walked cell by cell, the top-left
diagonal and the top-right diagonal each until it reaches the centre
and the centre column down to the bottom border, marking a grid of
flags, then every pair of different values tried and the changes
counted cell by cell. It draws 2000 random grids of odd size 3 to 9,
values from 0 up to 1 or 2, one in four with a Y already drawn, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the grid mirrored left to right: the same answer |
| P3 | every value v made (v + 1) % 3: the same answer |
| P4 | the Y drawn in one value and the rest filled with another: 0 |
| P5 | the cell at row 0, column 1, off the Y, changed: the answer moves by at most 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, 39372 operations: checksum
328131027, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same grids gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M1 replaces a mutant that left the centre row
out of the diagonals' test: the centre cell is in the stem too, so it
changed nothing.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the stem drawn one column left | P1 1406, P2 1300, P4 2000, P6 1406 |
| M2 | ★: the Y and the rest allowed one value | P1 603, P6 603 |
| M3 | scan: the right diagonal one cell off | P1 1399, P2 1422, P4 2000, P6 1399 |
| M4 | scan: the cells that match counted, not those that differ | P1 1993, P6 1993 |
| M5 | strokes: the Y's own cells of b counted as kept | P1 1594, P6 1594 |
| M6 | strokes: the top corners left off the Y | P1 1315, P4 2000, P6 1315 |
| M7 | pairs: the Y one cell short | P1 2000, P4 2000, P6 2000 |
| M8 | pairs: the pair 2 then 1 never tried | P1 167, P3 788, P6 167 |
| M9 | solution: the right diagonal run to the bottom | P1 1412, P2 1338, P4 2000, P6 1412 |
| M10 | solution: the rest's count read for the Y's value | P1 1618, P4 2000, P6 1618 |

## Benchmarks

The bench builds 2000 grids of 49 x 49, LeetCode's largest, values 0 to
2, all first, then answers each 10 times by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `2000 grids of 49 x 49, 10 rounds: checksum 798420683`.

BENCHTAB

## Verification

All five arms print the same output as `letter.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `let in_y = if i <=
half { .. } else { .. };` as a bool, `on_y[grid[i][j]] += 1` into a
fixed array, a `Set[(i64, i64)]` walked by `for (i, j) in
cells.iter()`, and closures over closures, `count_on` calling `in_y`,
mapped over a list of tuple pairs with `|(a, b)|`.

The differential's literal reading first wrote Rust's `let (mut r, mut
c) = (0, 0);`, refused (E0001) with the advice to write `let mut (r, c)
= (0, 0);`, which it does.

LeetCode's Rust template took 22 `karac fix` edits in one run, the glue
included: `struct Solution {}` came for the `impl`; `[0; 3]` became
`[0i32; 3]`, its element type named; `&&` and `||` became `and` and
`or`; `i32::MAX` became `i32.MAX`; `Vec<Vec<i32>>` became
`Vec[Vec[i32]]`, `&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&x|`
became `|x|`, `Solution::` became `Solution.` and the glue's final `as
i64` was dropped. The index `cnt1[grid[i][j] as usize]` passed as
written: neither the check nor the fix said anything about a `usize`,
though Kāra keeps that type for FFI and indexes with `i64`. That is
held for the compiler rather than changed here.
