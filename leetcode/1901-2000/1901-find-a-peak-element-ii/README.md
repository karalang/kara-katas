# 1901. Find a Peak Element II

A peak element in a 2D grid is an element that is strictly greater than
all of its adjacent neighbors to the left, right, top, and bottom.

Given a 0-indexed `m x n` matrix `mat` where no two adjacent cells are
equal, find any peak element `mat[i][j]` and return the length 2 array
`[i,j]`.

You may assume that the entire matrix is surrounded by an outer
perimeter with the value `-1` in each cell.

You must write an algorithm that runs in `O(m log(n))` or `O(n log(m))`
time.

```
mat = [[1,4],[3,2]]                       ->  [0,1]  (or [1,0])
mat = [[10,20,15],[21,30,14],[7,16,32]]   ->  [1,1]  (or [2,2])
```

**Constraints:** `m == mat.length`, `n == mat[i].length`, `1 <= m, n <=
500`, `1 <= mat[i][j] <= 10^5`, no two adjacent cells are equal.

The arms are `fn find_peak_grid(mat: Vec[Vec[i64]]) -> Vec[i64]`. Any
peak is a right answer, and the arms find different ones, so the harness
prints whether an answer is a peak, and prints the answer itself only
for grids with one peak.

## Approaches

| file | mechanism |
|---|---|
| `find_peak_grid.kara` ★ | halving over the rows: a row's largest cell beats its row neighbours, so it is a peak unless the row above or below holds more there, and then a peak lies on that side, as a climb from the larger cell can never cross back over a row whose every cell is smaller. O(n log m) |
| `find_peak_grid_columns.kara` | the same halving over the columns, each tested at its largest cell. O(m log n) |
| `find_peak_grid_climb.kara` | a climb from the corner to the largest neighbour while one is larger; every step goes up, so it ends, and on a peak. O(m n) steps at most |
| `find_peak_grid_max.kara` | the largest cell of all, which beats every neighbour. O(m n) |
| `find_peak_grid_solution.kara` | a Rust solution as LeetCode's Rust users write it (halving over the rows with `lo < hi`, each row's largest by `max_by_key`, compared with the row below), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples, each with
two peaks, and whether each answer is one (`true true`); seven edges,
each with one peak, one cell, one row rising, one column falling, a row
with its peak inside, two by two, and a grid whose cells fall away from
one peak in the middle of three by three and at the bottom left of four
by five (`[0, 0] [0, 3] [0, 0] [0, 1] [1, 0] [1, 1] [3, 0]`); the
constraints' most, 500 by 500 with one peak, 500 by 500 at random up to
10^5 with its answer checked to be a peak, and one row and one column of
500 with one peak (`the most: [317, 123] true [0, 499] [250, 0]`); and
3000 random cases of 1 to 8 rows and columns, every second a grid of 1
to 4 at random with its answer checked to be a peak, and the rest a grid
with one peak somewhere, its answer checked to be that peak (`3000
random cases: 3000 answered with a peak, checksum 200529296`).
`find_peak_grid.py` mirrors the ★ arm, and its output is byte-identical;
Python's list of every peak holds the mirror's answer on 3000 more
random grids. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the columns and max arms check clean as first written.
The ★ arm takes one fix, from an error: `let row = mat[mid];` would move
a row out of an index (`E_INDEX_MOVE_NON_COPY`), and the fix borrows it,
`ref mat[mid]`, as it is only read. The climb arm takes four: `let (mut
i, mut j) = (0, 0)` to `let mut (i, j) = (0, 0)`, as `mut` goes before
the whole pattern (`E0001`), and the assignment `(i, j) = best` to `i, j
= best`. The harness's first draft passed its two example grids through
a helper that handed back its bare parameter, which `E0200` refused, as
a bare parameter borrows; the helper was dropped by hand, and the
harness checks clean since. The Rust solution takes 23 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added;
`Vec<Vec<i32>>` and `Vec<i32>` to `Vec[..]`; `let (mut lo, mut hi) = ..`
to `let mut (lo, hi) = ..`; `|&j|` to `|j|` twice; `vec![lo as i32, j as
i32]` to `[lo as i32, j as i32]`; and in the harness, `Vec<Vec<i64>>`,
`Vec<Vec<i32>>` and `Vec<i64>` to `Vec[..]`, `|&x|` to `|x|` twice, and
`Solution::` to `Solution.`. Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a peak is strictly greater than each of its four neighbours,
a cell outside the grid counting as -1. It runs 2000 random grids of 1
to 6 rows and columns, each cell from 1 to 4 and differing from its
neighbours. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally: the answer is a peak |
| P2 | the grid transposed, its answer a peak of it |
| P3 | the grid upside down, its answer a peak of it |
| P4 | a grid of the same shape with one peak at a random place, each cell 10^5 less its distance from it: that peak |
| P5 | every cell raised by 1000 changes no comparison, and so not the answer |
| P6 | a grid numbered back and forth along its rows, whose one peak is the end of the numbering: that peak |

Each arm's answer is its own, so there is no property against the ★
arm's; P4 and P6 pin every arm to the one right answer. The checksum is
over the ★ arm's answers. It checks clean as first written. All 60,000
checks pass on every arm: `2000 cases: checksum 701204916, 60000 checks
over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`. Python, over the same cases, gives
the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each row tested at its smallest cell | P1 1661, P2 1674, P3 1661, P4 1661, P6 1661 |
| M2 | ★: the halving moving up toward a smaller cell | P1 219, P2 243, P3 199, P4 1335, P6 1335 |
| M3 | columns: the column tested at its first cell's value | P1 21, P2 21, P3 30, P4 391, P6 919 |
| M4 | columns: the last row never tried for a column's largest | P1 90, P2 88, P3 102, P4 467, P6 1674 |
| M5 | climb: never stepping right | P1 405, P2 358, P3 386, P4 1162, P6 796 |
| M6 | climb: stopping once the best neighbour is in the same row | P1 544, P2 480, P3 496, P4 1162, P6 796 |
| M7 | max: the first column never looked at | P1 152, P2 177, P3 156, P4 501, P6 1147 |
| M8 | max: the largest's row kept with its first column | P1 377, P2 356, P3 398, P4 1162, P6 796 |
| M9 | solution: the halving moving toward the smaller row | P1 633, P2 591, P3 612, P4 1674, P6 1674 |
| M10 | solution: the last row answered at its smallest cell | P1 1661, P2 1674, P3 1661, P4 1661, P6 1661 |

## Benchmarks

The bench builds 20 grids of 500 by 500, the constraints' most, once:
each cell is its row's base, 200 a row, and 1 to 199 at random, so each
row is above the one before it or, in every second grid, below it. On
random grids the halving stops at the first row it tests; here it tests
about nine. It makes 100000 calls of the ★ arm, each call's grid drawn
from the checksum so far. Each call is handed the grid itself, not a
copy. It checks clean as first written. Every implementation prints
`100000 calls: checksum 731256894`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.41 s against Rust's 0.44 s (0.43 s with
overflow checks on), C's 0.28 s and Go's 0.96 s; Python takes 18.6 s.
