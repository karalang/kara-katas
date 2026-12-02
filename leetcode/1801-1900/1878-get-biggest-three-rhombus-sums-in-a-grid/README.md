# 1878. Get Biggest Three Rhombus Sums in a Grid

You are given an `m x n` integer matrix `grid`. A rhombus sum is the sum
of the elements that form the border of a regular rhombus shape in
`grid`. The rhombus must have the shape of a square rotated 45 degrees
with each of the corners centered in a grid cell. A rhombus with area 0,
a single cell, is allowed. Return the biggest three distinct rhombus
sums in the `grid` in descending order. If there are less than three
distinct values, return all of them.

```
grid = [[3,4,5,1,3],[3,3,4,2,3],[20,30,200,40,10],[1,5,5,4,1],[4,3,2,2,5]]    ->  [228,216,211]
grid = [[1,2,3],[4,5,6],[7,8,9]]                                             ->  [20,9,8]
grid = [[7,7,7]]                                                             ->  [7]
```

**Constraints:** `m == grid.length`, `n == grid[i].length`, `1 <= m, n
<= 50`, `1 <= grid[i][j] <= 10^5`.

The arms are `fn get_biggest_three(grid: Vec[Vec[i64]]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `get_biggest_three.kara` ★ | each rhombus hung from its top corner, its border walked one edge at a time, and the three biggest distinct sums kept in a short `Vec`. O(m n min(m, n)^2) |
| `get_biggest_three_diagonals.kara` | prefix sums along both diagonals, so each edge of a rhombus is one subtraction, read through two closures, and the three biggest kept in a `SortedSet`. O(m n min(m, n)) |
| `get_biggest_three_all.kara` | every rhombus sum collected, then sorted, deduplicated, and the last three taken backwards. O(m n min(m, n)^2) |
| `get_biggest_three_rows.kara` | each rhombus summed row by row, the two cells `d` either side of the middle column, `d` growing to the size and back. O(m n min(m, n)^2) |
| `get_biggest_three_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ walk, with the sums in a `BTreeSet` trimmed to three after each cell), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples
(`[228,216,211] [20,9,8] [7]`); four edges, one cell, a column where
only the cells fit, all ones in a 3 by 3, and a rhombus whose sum equals
its middle cell (`[5] [9,4,1] [4,1] [4,1]`); the constraints' most, 50
by 50 of 10^5, of `50 r + c + 1`, and of random numbers up to 32768 (`the
most: [9600000,9200000,8800000] [122496,122400,122084]
[1708672,1685869,1679978]`); and 3000 random grids of 1 to 6 by 1 to 6,
of numbers from 1 to 20 (`3000 random grids: 266 with fewer than three,
checksum 555195672`). `get_biggest_three.py` mirrors the ★ arm, and its
output is byte-identical; a Python search that sums, for every middle
cell and distance, the cells at exactly that distance agrees with it on
the examples, the edges and 1500 more random grids. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 17 fixes by `karac fix`'s count, and its diff
is: `use std::collections::BTreeSet;` replaced by `struct Solution {}`;
`Vec<Vec<i32>>` to `Vec[Vec[i32]]` and `Vec<i32>` to `Vec[i32]`;
`BTreeSet::new()` to `SortedSet.new()`; `&&` to `and` twice; `let mut
sum = 0` to `let mut sum: i32 = 0`, as a literal beside an `i32` would
otherwise stay `i64`; `set.remove(&first)` to `set.remove(first)`; and
in the harness, `Vec<Vec<i32>>` to `Vec[Vec[i32]]` and `Solution::` to
`Solution.`. The solution takes and gives `i32`s, so its harness narrows
the grid and widens the sums. Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a rhombus is every cell at one distance, in steps along rows
and columns, from a middle cell, wholly inside the grid; every middle
and distance tried, every cell of the grid looked at for each, and the
three biggest distinct sums kept. It runs 2000 random grids drawn as the
harness draws them. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the grid turned on its diagonal holds the same rhombi |
| P3 | the grid turned half around holds the same rhombi |
| P4 | every number doubled doubles every sum |
| P5 | at most three, strictly falling, the first at least the biggest cell, and three whenever three cells differ |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 759105257, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a sum already kept kept again | P1 376, P5 376, P6 1504 |
| M2 | ★: the rhombi that reach the last column skipped | P1 825, P2 802, P3 644, P6 3300 |
| M3 | diagonals: the down-left sums built along the down-right diagonal | P1 878, P2 876, P3 875, P6 878 |
| M4 | diagonals: the bottom corner left counted twice | P1 878, P2 878, P3 875, P6 878 |
| M5 | all: the sums not deduplicated | P1 376, P5 376, P6 376 |
| M6 | all: the three smallest sums taken | P1 1938, P5 1938, P6 1938 |
| M7 | rows: the top and bottom cells counted twice | P1 2000, P2 876, P6 2000 |
| M8 | rows: four sums kept, not three | P1 1681, P5 1681, P6 1681 |
| M9 | solution: the sums returned smallest first | P1 1938, P5 1938, P6 1938 |
| M10 | solution: the bottom-left edge walked down the right side instead | P1 211, P2 210, P3 210, P6 211 |

## Benchmarks

The bench builds 100 grids of 50 by 50 numbers from 1 to 32768 once, and
makes 500 calls of the ★ arm, each call's grid drawn from the checksum
so far. Each call is handed the grid itself, not a copy. Rust and Go
keep the three biggest as Kāra does, sorting a short vector after each
new sum; C keeps them in an array of three by insertion. It checks clean
as first written. Every implementation prints `500 calls: checksum
878233597`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.33 s against Rust's 0.27 s (0.28 s with overflow checks
on), C's 0.09 s and Go's 0.50 s; Python takes 16.7 s.
