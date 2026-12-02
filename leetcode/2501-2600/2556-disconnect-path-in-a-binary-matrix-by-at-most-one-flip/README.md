# 2556. Disconnect Path in a Binary Matrix by at Most One Flip

You are given a 0-indexed `m x n` binary matrix `grid`. You can move
from a cell `(row, col)` to any of the cells `(row + 1, col)` or `(row,
col + 1)` that has the value `1`. The matrix is disconnected if there
is no path from `(0, 0)` to `(m - 1, n - 1)`.

You can flip the value of at most one (possibly none) cell. You cannot
flip the cells `(0, 0)` and `(m - 1, n - 1)`.

Return `true` if it is possible to make the matrix disconnected or
`false` otherwise. Flipping a cell changes its value from `0` to `1` or
from `1` to `0`.

```
grid = [[1,1,1],[1,0,0],[1,1,1]]  ->  true    flip (1, 0)
grid = [[1,1,1],[1,0,1],[1,1,1]]  ->  false   no single flip cuts both paths
```

**Constraints:** `1 <= m, n <= 1000`; `1 <= m * n <= 10^5`;
`grid[i][j]` is `0` or `1`; `grid[0][0] == grid[m - 1][n - 1] == 1`.

## Approaches

| file | mechanism |
|---|---|
| `grid.kara` ★ | two greedy walks on a copy: the first finds a path, trying down before right, and zeroes every cell it visits; the second looks for another. One flip cuts the grid exactly when no second path shares no cell but the ends with the first, and the first walk, keeping to the lowest-left path, leaves the second the most room. O(m n) |
| `grid_diagonal.kara` | every path crosses each anti-diagonal `i + j = d` once. The cells the top left reaches and those that reach the bottom right are marked, a cell in both is on some path, and one flip cuts when there is no path or a middle diagonal holds one path cell. O(m n) |
| `grid_naive.kara` | the statement as written: no flip, then each cell but the ends flipped in turn, each grid searched with a stack. O((m n)^2) |
| `grid_rec.kara` | memoized recursion counting the paths into and out of each cell modulo 10^9 + 7. A cell is on every path when the paths through it are all the paths; one flip cuts when there are none, or when such a cell lies between the ends |
| `grid_iter.kara` | iterators: each row's reach is a `scan` along the row over the row above, the rows a `scan` down the grid, and the reach to the end the same over the grid turned half a turn; the path cells are counted by diagonal with `filter` and `fold` |
| `grid_solution.kara` | LeetCode's Rust template: the two greedy walks over a `Vec<Vec<i32>>` taken by value, the walk a nested `fn` on `&mut` with `usize` indices; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and six
more; then 3000 random grids of 1 to 5 by 1 to 5 with each cell 1 at
85%, and 30 of 1 to 40 by 1 to 40 at 92%, both ends 1, as the count of
`true` and a checksum. `grid.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against flipping each cell and
searching for a path, on every grid with both ends 1 and at most 16
cells (18739 grids) and 3000 random grids to 7 by 7 at 85%, and the two
agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written.

The template wrote `struct Solution;`, `Vec<Vec<i32>>`, a nested `fn
dfs(grid: &mut Vec<Vec<i32>>, ..)`, `&&`, `||`, `!`, `dfs(&mut grid,
..)` and a `Solution::` call. `check` reports those as 17 errors and
`karac fix` carries the arm in one call, reporting 27 edits: past the
operators and spellings, the nested `fn` moves above the `impl` (it
captures nothing), its `usize` indices become `i64`, and the `grid`
parameter becomes `own`, since the method rebinds and writes it. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: no flip, then each cell but the two ends flipped, and for
each grid every path from the top left tried by recursion, step by step
down or right through ones. It checks 400 random grids of 1 to 5 by 1
to 5 with each cell 1 at 85% and both ends 1; all are drawn before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the grid transposed: the same answer |
| P3 | the grid turned half a turn: the same answer |
| P4 | the first 1 that is not an end zeroed: still `true` when it was `true` |
| P5 | every 0 made 1: still `false` when it was `false` |
| P6 | each arm agrees with at least three of the other five |

P4 and P5 hold because a cut only gets easier with fewer ones and
harder with more: a cell whose flip cuts every path still does once
another is gone, and no path is added by zeroing.

The differential prints `400 grids, 243 can be cut: checksum 48118605,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm but six to
the diagonal arm, and five to the template, each run under both `karac
__mir-llvm-run` and `karac __mir-run`. Seventeen are kept, three to
each Kāra arm and two to the Rust-template arm. Each kept one is
killed, fails the same way under both backends and not by a crash, and
no two kept ones fail the same checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the walk leaves its cells | P1 191, P6 191 |
| M3 | ★: the walk only right | P1 114, P6 114 |
| M5 | ★: the end reached a row early | P1 29, P2 53, P3 40, P6 29 |
| M7 | diagonal: the last middle diagonal skipped | P1 53, P3 46, P6 53 |
| M10 | diagonal: the cells counted by i - j | P1 106, P3 67, P4 25, P5 36, P6 106 |
| M12 | naive: the flip not undone | P1 122, P2 11, P3 12, P4 11, P5 8, P6 122 |
| M13 | naive: the last row never flipped | P1 50, P2 108, P3 44, P6 50 |
| M15 | naive: an unconnected grid not a cut | P1 52, P4 121, P5 29, P6 52 |
| M16 | rec: the paths in from above only | P1 105, P2 154, P3 89, P6 105 |
| M17 | rec: the zero cells counted | P1 109, P2 117, P3 91, P4 59, P5 8, P6 109 |
| M20 | rec: the memo shared both ways | P1 88, P4 16, P5 10, P6 88 |
| M21 | iter: the turned grid not turned | P1 42, P3 38, P4 16, P6 42 |
| M23 | iter: the reach read unturned | P1 28, P4 6, P6 28 |
| M25 | iter: the counts at i | P1 94, P2 128, P3 63, P6 94 |
| M27 | solution: the end a column early | P1 24, P2 53, P3 28, P6 24 |
| M29 | solution: the grid passed without its last row | P1 70, P2 116, P3 63, P6 70 |
| M31 | diagonal: the reach from the top left down only | P1 23, P2 30, P3 33, P6 23 |

P1 and P6 kill all seventeen, P3 twelve, P2 nine, P4 seven and P5
five.

Five of the thirty-one first edits were replaced, each surviving. Three
were equivalent: the template's walk trying right before down (either
order keeps to one side), the grid handed to the template transposed
(the answer is the same for a grid and its transpose), and a visited
cell left at 2 rather than 0 (the walk steps only onto a 1). Two were
not equivalent but never seen in the 400 grids: the diagonal arm
counting every cell the top left reaches, and its reach to the end
ignoring the cell's own value, both of which count a dead end the top
left reaches; at 85% ones on a 5 by 5 grid, the dead end and the single
path cell never shared a diagonal without another diagonal holding a
single path cell too. They became M8, M10, M27, M28 and M30.

Fourteen are not kept, and none survives. Twelve fail exactly as
another edit: one walk only in the ★ arm and the template, the second
walk on a fresh copy, and both walks having to fail (M1, M4, M26, M30,
as M2); the iter arm's diagonal of two taken as a cut and the rec
arm's cells needed on half the paths (M24, M18, as M3); the diagonal
arm's middle diagonals from 0, the naive arm's bottom right flipped
and the rec arm's top left taken as a cut (M6, M14, M19, alike); the
diagonal arm's unconnected grid not a cut (M9, as M15); and the naive
arm's walk right only and the template's walk down short of the last
row (M11, M28, alike). The other two (M8, M22) fail in ways of their
own and are left out only because each arm keeps three.

## Verification

Every arm prints the same output as `grid.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 2.7 s (the naive arm the slowest) and
the differential 1.6 s; under `karac __mir-llvm-asan` the arms take 0.5
to 0.9 s and the differential 1.0 s.

## Benchmarks

The bench builds 30 grids of 300 by 300 with each cell 1 at 92% once
from its own generator, then makes 40 passes. Each pass zeroes 75 cells
of every grid that the generator picks (never an end), then asks every
grid, starting at an offset the checksum so far picks, and folds each
answer plus the pass into the checksum. The bench uses the ★ arm in all
five languages, each walk on a fresh copy of the grid: a `Vec[Vec[i64]]`
in Kāra, Rust and Go, and a byte array copied with `memcpy` in C. Every
implementation prints `40 passes over 30 grids of 300 by 300: checksum
432323119`.

BENCHTAB
