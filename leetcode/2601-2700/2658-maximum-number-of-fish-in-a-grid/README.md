# 2658. Maximum Number of Fish in a Grid

You are given a 0-indexed 2D matrix `grid` of size `m x n`, where
`grid[r][c]` is a land cell if it is 0, or a water cell holding
`grid[r][c]` fish if it is greater than 0. A fisher can start at any
water cell and any number of times either catch all the fish at the cell
they stand on, or move to any adjacent water cell (sharing a side).
Return the maximum number of fish the fisher can catch with the best
starting cell, or 0 if there is no water cell.

```
grid = [[0,2,1,0],[4,0,0,3],[1,0,0,4],[0,3,2,0]]  ->  7
grid = [[1,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,1]]  ->  1
```

**Constraints:** `1 <= m, n <= 10`; `0 <= grid[i][j] <= 10`.

## Approaches

| file | mechanism |
|---|---|
| `fish.kara` ★ | each water cell not yet reached starts a depth-first search with an explicit stack over the water cells joined to it by sides, summing their fish; the largest sum is the answer, or 0 with no water. O(m n) |
| `fish_bfs.kara` | breadth-first: each lake swept from its first cell outward with a `VecDeque`, every water cell taken off a copy of the grid as it is queued, and the largest catch kept. O(m n) |
| `fish_naive.kara` | every water cell labelled with its own place, and round after round each takes the smallest label among itself and its water neighbours, until a round changes nothing; the fish are then summed by label. O((m n)^2) |
| `fish_rec.kara` | recursion: a flood fill, the fish of a water cell not yet reached plus the fish reached from each of its four sides, the cell marked first. Depth: the cells of the largest lake |
| `fish_iter.kara` | iterators: every place `map`ped to the catch of the lake it starts and `max` kept; a lake grows a frontier at a time, each new frontier the `flat_map` of the old one's neighbours, `filter`ed to water and `retain`ed to cells not yet reached, its fish `sum`med |
| `fish_solution.kara` | LeetCode's Rust template: `mut grid: Vec<Vec<i32>>` in, `i32` out, `let (m, n) = (grid.len(), grid[0].len())`, and a recursive `fn dfs(grid: &mut Vec<Vec<i32>>, i: usize, j: usize)` that empties each cell it takes, called as `Self::dfs(&mut grid, i, j)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five more
(one land cell, one water cell, two water cells touching only at a
corner, a winding river, and a grid all water), then 2000 random grids
of 1 to 6 rows and columns, each with its own share of water holding 1
to 10 fish a cell, and 3 of 10 by 10, six tenths water, as a total of
the answers and a checksum. `fish.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against a brute force that
merges the labels of every pair of side-by-side water cells until
nothing changes, on 4000 random grids of 1 to 6 rows and columns, and
the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `mut grid: Vec<Vec<i32>>`, `Vec<Vec<i32>>` three
times, `&mut Vec<Vec<i32>>`, `Self::dfs` five times with `&mut grid`,
`&&` four times, `struct Solution;`, a `|&x|` closure and a `Solution::`
call. `check` reports 18 errors and `karac fix` carries the arm in one
call, reporting 33 edits. The `mut` parameter becomes `grid: own
Vec[Vec[i32]]` with `let mut grid = grid;` at the body's start, as Kāra
writes a parameter's mode in its type; `&mut Vec<..>` becomes `mut ref
Vec[..]` and `&mut grid` becomes `mut grid`; `Self::dfs` becomes
`Solution.dfs`; `&&` becomes `and`; the `usize`s become `i64`; and
`let mut best = 0` is annotated `best: i32`, as a bare literal keeps the
default `i64` and the method returns `i32`. The generic brackets, the
struct, the closure's `&` and the `::` path take Kāra's spelling, and
the adapter's `as i64` goes. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: from every water cell, the cells reached by stepping to a
side neighbour that is water, grown until a sweep over the grid reaches
nothing new, their fish summed, and the best start kept. It checks 400
random grids of 1 to 5 rows and columns, each with its own share of
water holding 1 to 5 fish a cell, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the grid transposed: the same answer |
| P3 | each row reversed: the same answer |
| P4 | every catch doubled: the answer doubled |
| P5 | a border of land around the grid: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 4520: checksum 21357562, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against a
depth-first search in Python. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: never stepping right | P1 168, P2 210, P3 69, P6 168 |
| M2 | ★: a diagonal step allowed | P1 31, P2 1, P3 51, P6 31 |
| M3 | ★: the smallest catch kept | P1 308, P6 308 |
| M7 | bfs: the last lake kept | P1 50, P2 28, P3 21, P6 50 |
| M9 | bfs: the last column never stepped into | P1 185, P2 182, P3 162, P5 185, P6 185 |
| M11 | bfs: only up and down | P1 177, P2 209, P6 177 |
| M13 | naive: each cell its own lake | P1 222, P6 222 |
| M14 | naive: one round of relabelling | P1 52, P2 26, P3 68, P6 52 |
| M16 | naive: each cell labelled by its row | P1 29, P2 55, P6 29 |
| M17 | rec: the last column out of bounds | P1 226, P2 243, P3 209, P5 226, P6 226 |
| M19 | rec: never stepping left | P1 46, P2 48, P3 65, P6 46 |
| M21 | rec: a step down skipping a row | P1 98, P2 155, P3 3, P6 98 |
| M22 | iter: the frontier never deduplicated | P1 89, P2 15, P3 74, P6 89 |
| M24 | iter: only the richest cell of each frontier counted | P1 115, P2 23, P3 98, P6 115 |
| M25 | iter: the last row never stepped into | P1 187, P2 182, P5 187, P6 187 |
| M27 | solution: never stepping into the top row | P1 6, P2 19, P3 5, P5 6, P6 6 |
| M28 | solution: a cell of one fish never stepped into to the right | P1 27, P2 58, P3 45, P4 27, P6 27 |

P1 and P6 kill all seventeen, P2 fifteen, P3 twelve, P5 four and P4
one.

Thirty of the thirty-one edits were killed by the differential, and none
crashed or failed differently under the two backends. The thirty-first,
the template's `let mut sum = grid[i][j]` written `let mut sum = 1` (M30),
is refused by `check` under both: the literal keeps the default `i64`,
and returning it as `i32` would narrow (E0200), as in Rust it would not.
`karac fix` annotates it `sum: i32`, the same edit it made to `best` in
the template. Fourteen are not kept. Four fail with the same counts as
another edit: the naive arm's left neighbour never consulted fails as
the ★ arm never stepping right (M12, as M1), the rec arm's cell's own
fish left out answers 0 as the smallest catch kept does (M18, as M3), and
the lakes summed fails alike in the naive and rec arms (M15, M20). Nine
fail in ways of their own but were left over once their arm had its
share: the ★ arm's cells counted, not fish, the top row never stepped
into and the first cell counted twice (M4, M5, M6); the bfs arm's first
cell's fish left out and first cell not taken off (M8, M10); the iter
arm's smallest catch kept and last cell never a start (M23, M26); and
the template's last row never stepped into and only cells of three fish
or more starting (M29, M31). With M30, that makes fourteen.

## Verification

Every arm prints the same output as `fish.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.31 to 0.72 s under every lane (compile included where there is one),
and the differential 0.81 to 1.4 s.

## Benchmarks

The bench builds a 1000 by 1000 grid, six tenths water with 1 to 10 fish
a water cell, once from its own generator, then makes 20 passes, each
drawing 1000 cells the generator picks again and asking for the largest
catch, and folds every answer plus the pass into the checksum. Six
tenths is just above the share at which water cells start to join into
lakes spanning the grid, so the lakes are large and many. It uses the ★
arm's depth-first search with an explicit stack in all five languages.
Every implementation prints `20 passes over a 1000 by 1000 grid:
checksum 205537508`, under both a `KARAC_AUTO_PAR=0` build and a default
one.

BENCHTAB
