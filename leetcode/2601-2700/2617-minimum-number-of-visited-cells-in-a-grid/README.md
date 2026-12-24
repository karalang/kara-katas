# 2617. Minimum Number of Visited Cells in a Grid

Given an `m` by `n` grid, start at the top-left cell
`(0, 0)`. From a cell `(i, j)` you may move right to
`(i, k)` for `j < k <= j + grid[i][j]`, or down to
`(k, j)` for `i < k <= i + grid[i][j]` -- at most
`grid[i][j]` cells in one move, staying inside the
grid. Return the minimum number of visited cells,
counting both the starting cell and the bottom-right
cell `(m - 1, n - 1)`, or `-1` if the target cannot be
reached.

Constraints: `1 <= m, n <= 10^5`, `m * n <= 10^5`,
`0 <= grid[i][j] <= 10^5`.

```
[[3,4,2,1],[4,2,3,1],[2,1,0,0],[2,4,0,0]]  ->  4
[[3,4,2,1],[4,2,1,1],[2,1,1,0],[3,4,1,0]]  ->  3
[[2,1,0],[1,0,0]]                           ->  -1
```

The second grid differs from the first in two cells
and the answer drops by one: from `(0, 0)` reach 3
gets to `(0, 3)` or `(3, 0)` in one move, and in the
second grid `(1, 2)` and `(2, 2)` hold 1s instead of
3 and 0, opening the short way down the third column.
In the third grid every route dies on a `0` before the
target. Note the count is of cells, not moves: a
one-cell grid answers `1`, and each move adds exactly
one visited cell however far it jumps, which is what
makes this a shortest-path problem with unit costs.

Each arm is a `minimum_visited_cells(grid)` function
taking `Slice[Vec[i64]]` and returning `i64`.

## Approaches

| file | mechanism |
|---|---|
| `visited_cells.kara` ★ | BFS keeping the unvisited cells in one `SortedSet` of columns per row and one `SortedSet` of rows per column; from `(i, j)` the new cells to the right are the row set's `range_inclusive(j + 1, min(j + grid[i][j], n - 1))`, likewise down the column set, and each cell taken is removed from both sets, so every cell is removed once and never rescanned. O(m n log max(m, n)) |
| `visited_cells_solution.kara` | the Solution arm: Dijkstra's search with a smallest-first `PriorityQueue` of `(visited, row, column)`, settling cells in distance order and returning when the target settles; every destination within reach is pushed even if another cell already pushed it, stale entries skipped on pop. O(E log (m n)) for E the total reach of all cells |
| `visited_cells_brute.kara` | plain BFS whose adjacency is walked naively: from each popped cell, every destination within reach to the right and below is stepped through one at a time and enqueued if unvisited, so a cell in many cells' reach is rescanned from each of them. O(E) |
| `differential.kara` | the three arms against a repeated-relaxation oracle, six more properties |

Probing notes: the idiomatic forms all work as
written -- a `Vec[SortedSet[i64]]` built by nested
collect, `(0..m).map(|_| (0..n).collect()).collect()`,
with the inner collect's target inferred from the
annotation; `range_inclusive` with its low end past
its high end (a `0` reach, or standing on the last
row or column) yielding an empty range, so the star
needs no guard before asking -- the Rust bench mirror
does need one, since `BTreeSet::range` panics on a
reversed range; `VecDeque[(i64, i64)]` and
`PriorityQueue[(i64, i64, i64)]` with tuple
destructuring on pop, the queue smallest-first so the
distance sorts before the coordinates; nested
assignment `dist[i][c] = dist[i][j] + 1` through two
indexings; `i64` `min`/`max` for clamping the reach;
and forwarding a `mut ref` tally through nested helper
calls in the differential. One design point rather
than a gap: the reachable range is collected into a
`Vec` before any removal, because each cell taken out
of its row set must also come out of its column set
while the other direction's range is still to be read
from the same pair of set families -- collect, then
remove, keeps both directions reading a consistent
unvisited set. No feature gap found; nothing here
needs a ledger row.

The harness folds each grid's row count, column count
and answer into a checksum by
`(check * 131 + got) % 1000000007`, dimensions first
so a `-1` answer never takes the fold negative. One
LCG stream (`seed = (seed * 1103515245 + 12345) %
2147483648`, `next = seed / 65536`) from seed 2617
feeds both sweeps, cells drawn row by row.

The three arms print the same 10 lines: LeetCode's
three examples (`4`, `3`, `-1`); five more -- one cell
(`[[0]] -> 1`), one row reached (`[[1, 0]] -> 2`) and
blocked at the start (`[[0, 1]] -> -1`), a jump over
the middle of a row (`[[2, 0, 0]] -> 2`), and a 2 by 2
that must turn once (`[[1, 1], [1, 0]] -> 3`); 12 big
grids of 48 by 48 with values 0..8 (`big sweep: 12
grids of 48 by 48: total 173, checksum 441955805`);
and 2000 random grids of 1..8 rows and columns with
values 0..4, continuing the same LCG stream (`2000
random grids: total 5966, checksum 432558754`).
`visited_cells.py` mirrors the ★ arm -- sorted lists
sliced by bisection in place of the sorted sets -- and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle sharing no mechanism with any of
them: a distance per cell, relaxed over every cell's
reach pass after pass, Bellman-Ford style, until a
whole pass changes nothing -- no queue, no unvisited
sets, no heap. Grids are every 2 by 2 over values
0..2, every 2 by 3 and 3 by 3 over 0..1, every 1 by 4
and 4 by 1 over 0..2, then 1500 random grids of 1..7
rows and columns with values 0..4 from the harness
LCG at seed 2617.

| | property |
|---|---|
| P1 | every arm's answer equals the oracle's |
| P2 | the answer is `-1`, or between `1` and `m + n - 1`, and `1` only for the one-cell grid |
| P3 | a start cell that cannot move goes nowhere (`-1` unless the grid is one cell) |
| P4 | transposing the grid changes nothing |
| P5 | lengthening one cell's reach never hurts: a reachable target stays reachable in no more cells |
| P6 | with every reach at least the larger side, the answer is `1`, `2` or `3` by shape alone |
| P7 | the arms agree with each other |

All 23,190 checks pass: `2319 grids: checksum
8724942, 23190 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 24 random grids of 128 by
128 from the LCG at seed 2617, values 0..24 drawn row
by row, each grid's dimensions and answer folded into
the checksum as in the harness. The mirrors keep the
same BFS and differ only in the unvisited-set
representation each language reaches for: `SortedSet`
row/column sets in Kara, `BTreeSet`s in Rust, sorted
slices cut by binary search in Python and Go, and
disjoint-set "next unvisited" pointers per row and
column in C. Every implementation prints `24 random
cases: checksum 722759090`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation. BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.9
at the start and 1.9 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 148 ms, Rust 98 ms (97 ms with overflow checks on), C
36 ms, and Python 915 ms (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors.

The Go
mirror is written but untested -- no Go toolchain on
this machine.
