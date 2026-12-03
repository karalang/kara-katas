# 3195. Find the Minimum Area to Cover All Ones I

You are given a 2D **binary** array `grid`. Find a rectangle with
horizontal and vertical sides with the **smallest** area, such that all
the 1's in `grid` lie inside this rectangle. Return the **minimum**
possible area of the rectangle.

```
grid = [[0, 1, 0], [1, 0, 1]]  ->  6
grid = [[1, 0], [0, 0]]        ->  1
```

**Constraints:** `1 <= grid.length, grid[i].length <= 1000`,
`grid[i][j]` is either 0 or 1; the input is generated such that there
is at least one 1 in `grid`.

## Approaches

The smallest rectangle covering every 1 is the bounding box of the
ones; the arms differ in how they find its four sides.

| file | mechanism |
|---|---|
| `area.kara` ★ | one pass over the grid with `enumerate`, keeping the least and greatest row and column that hold a 1. O(rows * cols) |
| `area_edges.kara` | the four sides found by walking in from each edge until a row or a column holds a 1, with `row_has` and `col_has` closures over `any`; the walks stop at the first 1 met. O(rows * cols) at worst |
| `area_points.kara` | the ones collected as `(row, column)` points with `flat_map`, and the box read off them with `min` and `max` over each coordinate. O(rows * cols) |
| `area_projections.kara` | a flag per row and per column that holds a 1, and the sides the first and last flags set, by `position` and `rposition`. O(rows * cols) |
| `area_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let (mut x1, mut y1, mut x2, mut y2) = (m, n, 0, 0)` and `min`/`max` over a double index loop; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a lone cell, a single row with ones at both ends, a column with
one 1 in the middle); three grids of 1000 by 1000, the constraints'
largest (ones 1 in 100000, only one 1, and ones at two far corners);
then 3000 random grids of 1 to 8 by 1 to 8 cells, ones 1 in 2 to 9,
folded into a checksum. `area.py` mirrors the ★ arm, and its output is
byte-identical.

```
[6, 1, 1, 5, 1]
[912016, 913920, 990025]
3000 random grids: area sum 46294, checksum 182134547
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every rectangle of the grid tried, kept when no 1 lies
outside it, and the least area of those kept is the answer. It draws
2000 random grids of 1 to 6 by 1 to 6 cells, ones 1 in 2 to 6 and one
more 1 set at a random cell, all before any arm answers.

| | property |
|---|---|
| P1 | the area is the literal reading's |
| P2 | the grid transposed: the same area |
| P3 | the grid turned upside down: the same area |
| P4 | the grid framed by a ring of zeros: the same area |
| P5 | at least the count of ones and at most the grid, and 1 exactly when there is a single 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, area sum 18149: checksum
252829288, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same grids gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the bottom row of the box left out | P1 2000, P2 1328, P5 892, P6 2000 |
| M2 | ★: the left column of the box left out | P1 2000, P2 1328, P5 860, P6 2000 |
| M3 | edges: the top side never walked in | P1 467, P2 822, P3 685, P4 2000, P5 141, P6 467 |
| M4 | edges: the right side never walked in | P1 481, P2 786, P4 2000, P5 147, P6 481 |
| M5 | points: the top read from the columns | P1 799, P2 799, P3 685, P5 383, P6 799 |
| M6 | points: every cell taken for a 1 | P1 1277, P4 2000, P5 339, P6 1277 |
| M7 | projections: the height measured from row 0 | P1 467, P2 822, P3 685, P4 2000, P5 141, P6 467 |
| M8 | projections: the width one column short | P1 2000, P2 1328, P5 860, P6 2000 |
| M9 | solution: the right side read from the rows | P1 1578, P2 1578, P3 685, P5 1058, P6 1578 |
| M10 | solution: the bottom side starting at row 1 | P1 453, P2 596, P3 209, P4 453, P5 385, P6 453 |

## Benchmarks

The bench runs the ★ arm on 4 grids of 1000 by 1000, the constraints'
largest, with 50, 100, 150 and 200 ones set at random cells, all built
before any is answered, each answered 50 rounds over, in all five
languages. Every implementation prints `4 grids of 1000 by 1000, 50
rounds: area sum 189873900, checksum 217204276`.

BENCHTAB

## Verification

All five arms print the same output as `area.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm was first written with Rust's `let (mut top, mut bottom) =
(..)`; the check refused it (E0001), and `karac fix` rewrote both such
lines to `let mut (top, bottom) = (..)`, 6 fixes in one run. The points
arm was first written with an inner `collect` under a turbofish inside
the `flat_map`; the check refused the turbofish with no machine fix,
and the arm was rewritten without the inner `collect`, the filtered
`map` passed to `flat_map` directly. Its closure was then written
`move |(c, _)| (r, c)`; the check refused `move`, and `karac fix`
deleted it (1 fix). The edges and projections arms checked clean as
written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 18 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; the `let (mut
x1, mut y1, mut x2, mut y2)` line became `let mut (x1, y1, x2, y2)`;
and in the glue `|&x|` lost its `&`, `Solution::` became `Solution.`
and the `as i64` on the result was dropped. The `as i32` casts were
kept as written.
