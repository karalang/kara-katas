# 2174. Remove All Ones With Row and Column Flips II

You are given a binary matrix `grid`. In one operation, choose a
cell that currently contains `1`, then set every cell in that
cell's row and column to `0`. Return the minimum number of
operations needed to make every cell zero.

```
grid = [[1,1],[1,0]]  ->  1
grid = [[1,0],[0,1]]  ->  2
grid = [[0,0,0]]      ->  0
```

**Constraints:** `1 <= grid.length, grid[i].length <= 15`; all rows
have the same length; `1 <= grid.length * grid[0].length <= 15`;
every entry is either `0` or `1`.

Each arm is `fn remove_ones(grid: Vec[Vec[i64]]) -> i64` (the
solution arm as `Solution.remove_ones`; the brute arm as
`remove_ones_brute`). The 15-cell cap is the whole problem: the set
of ones still standing fits in one bitmask, bit `r * cols + c` for
cell `(r, c)`, and choosing a cell clears its row and column, which
is one AND against a precomputed clear mask. So the state graph has
at most 32768 masks and every arm searches it a different way.
Note that adding a one can *lower* the answer -- the new one is a
new cell that may be chosen, and one good choice can clear a whole
cross: `[[1,0],[0,1]]` needs 2 operations, but filling in `(0,1)`
makes it 1.

## Approaches

| file | mechanism |
|---|---|
| `remove_ones.kara` ★ | BFS over bitmask states: a `VecDeque` of masks from the starting mask, each step choosing a set bit and AND-ing out its clear mask, distances in a table of `2^(rows * cols)` entries; the empty mask is first reached at the fewest operations |
| `remove_ones_solution.kara` | DFS branching on the first one still standing: the next operation must choose a one in that cell's row or column (any other choice can be postponed), so branch over exactly those cells, clear, and recurse, with a memo table over masks |
| `remove_ones_brute.kara` | every subset of the cells that start as ones (at most 32768), keeping the smallest whose rows and columns between them cover every one, checked by OR-ing clear masks; a sequence of operations is such a covering subset, and a covering subset can always be played within its size |
| `differential.kara` | the three arms against the statement read literally, seven more properties |

No language gap shaped these arms: `VecDeque` push/pop, bitwise
`&`/`|`/`~` and shifts on `i64`, `count_ones()` on the subset
index, and recursion with a `mut ref Vec[i64]` memo all work as
written. The one ownership point is in the differential, where
adding a zero row copies the existing rows with `grid[r].clone()`
-- a row cannot be moved out of the grid it belongs to.
Ledger rows B-2026-11-15-28 and B-2026-11-15-32 cite
this kata.

All three arms print the same 3 lines: the examples above plus
`[[1,1,1],[1,0,1],[0,1,0]]`, `[[0,1,1,0],[0,0,0,0],[0,0,1,0]]`
(choosing `(0,2)` clears row 0 and column 2, so 1, not 2), a
single `0`, a single `1`, a plus sign, a 3 by 3 block of ones, a
3 by 3 diagonal, and the constraints' extremes -- 3 by 5, 1 by 15
and 15 by 1, all ones (`1 2 0 2 1 0 1 1 3 3 3 1 1`); every one of
the 512 binary 3 by 3 grids (`all 512 3x3 grids: 924 operations,
checksum 482595912`); and 2000 random grids from the LCG (1..4 rows
and 1..4 columns, trimmed so `rows * cols <= 15`, each cell a one
with chance one half) (`2000 random grids: 2617 operations,
checksum 515489942`). `remove_ones.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an oracle
that reads the statement literally on the grid itself, no bitmask:
if no cell holds a `1` the answer is 0, otherwise try choosing
every cell that currently holds a `1`, zero its row and column in
a fresh copy, and take one plus the best recursive answer. It runs
on 1000 random grids from the same recipe as the harness and on
every one of the 512 binary 3 by 3 grids, so the brute arm's
covering-subset count is checked against literal play exhaustively
at that size; the properties below are checked on the random
grids.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | zero operations exactly when there are no ones, and never more operations than ones |
| P3 | the answer is at most the nonempty rows and at most the nonempty columns |
| P4 | transposing the grid changes nothing |
| P5 | mirroring left to right changes nothing |
| P6 | a row of zeros added on top changes nothing |
| P7 | turning the first zero into a one raises the answer by at most one |
| P8 | the arms agree |

All 12,536 checks pass: `1000 random grids + all 512 3x3 grids:
checksum 366972981, 12536 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100000 random grids from the LCG (1..4
rows and 1..4 columns, trimmed so `rows * cols <= 15`, each cell a
one with chance one half), folding each answer into the checksum.
Every implementation prints `100000 random grids: checksum
546293044`.

BENCHTAB

Measured by hand under the build lock (load average about 3.5-3.8,
sibling work on the machine, though the runs themselves were
tight), whole-process medians of 15 runs after warmup: Kāra 59.5 ms,
Rust 64.2 ms (70.3 ms with overflow checks on), C 73.5 ms (its
grid, clear masks, distance table and queue are fixed stack arrays
where the others allocate per case), and Python 1.31 s (median of
5). The Go mirror is written but untested -- no Go toolchain on
this machine.
