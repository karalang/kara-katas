# 2371. Minimize Maximum Value in a Grid

You are given an `m x n` integer matrix `grid` containing
**distinct** positive integers.

You have to replace each integer in the matrix with a positive
integer satisfying the following conditions:

- The relative order of every two elements that are in the same
  row or column should stay the same after the replacements.
- The maximum number in the matrix should be as small as
  possible.

Return *the resulting matrix*.

```
grid = [[3,1],[2,5]]  ->  [[2,1],[1,2]]
grid = [[10]]         ->  [[1]]
```

In the first, the `1` and the `2` share neither a row nor a
column, so both can be 1; then the `3` must sit above the 1 in
its row and the 1 in its column, and the `5` likewise, so both
are 2 and the maximum is 2. (The tempting `[[2,1],[3,4]]`, which
ranks the cells 1, 2, 3, 4 in original order, preserves the
order but wastes ranks on cells that never constrain each
other.) In general a cell only has to sit strictly above the
originally smaller cells in its own row and column, so handing
out ranks smallest-first, each cell taking one more than the
largest rank already handed out in its row or column, is forced
cell by cell and therefore pointwise minimal:

```
rank(cell) = max(row_max, col_max) + 1   (cells in increasing order)
```

Each arm is
`fn minimize_maximum(grid: Vec[Vec[i64]]) -> Vec[Vec[i64]]`
(the solution arm as `Solution.minimize_maximum`; the brute arm
as `minimize_maximum_brute`). The empty grid, outside the stated
constraints, returns the empty grid in all three arms so they
agree on it too.

## Approaches

| file | mechanism |
|---|---|
| `minimize_maximum.kara` ★ | sort the cells `(value, r, c)`, hand out `max(row_max[r], col_max[c]) + 1` smallest-first. O(m n log(m n)) |
| `minimize_maximum_solution.kara` | the Solution template's arm: consecutive-in-row and consecutive-in-column edges form a DAG, Kahn's algorithm walks it topologically relaxing `rank[w] = max(rank[w], rank[v] + 1)` -- the longest-path labelling |
| `minimize_maximum_brute.kara` | literal constraint propagation: all ranks start at 1, scan every same-row / same-column pair and raise the originally larger cell to one above the smaller whenever it is not already strictly above; repeat to the fixed point. No sorting or graph assumed |
| `differential.kara` | the three arms against a recursive longest-chain oracle (rank = 1 + largest rank of originally smaller row/column cells, by definition), seven more properties |

Probing notes: the idiomatic forms all work as written --
sorting a `Vec[(i64, i64, i64)]` of cells with plain `sort()`,
`sort_by_key(|c| grid[r][c])` with the closure capturing both
the grid and the loop row (and the transposed form for
columns), `VecDeque` with `push_back` / `pop_front` for Kahn's
queue, `i64.max`, nested literals `[[3, 1], [2, 5]]` passed
straight as `Vec[Vec[i64]]`, `Vec.filled(m, Vec.filled(n, 0))`
for the answer grid, grid equality with `==`, `pool.remove(idx)`
for the Lehmer-code sweep, and recursion carrying a
`mut ref Vec[Vec[i64]]` memo for the oracle. No gap needed a
workaround. The one diagnostic met was a `redundant_clone`
warning for `show(g.clone())` in the harness, since a bare
parameter borrows; `show(g)` is the clean form.

The three arms print the same 3 lines: the examples above plus
a row and a column both ways, two 2x2s, the increasing and
decreasing 3x3s, a 2x3 snake `[[1,2,6],[4,3,5]]` whose chain
visits every cell so the answer is itself (maximum 6 = m*n, not
m+n-1), and the empty grid
(`2,1;1,2 1 1,2,3 3,2,1 1;2;3 2,1;3,2 3,2;2,1
1,2,3;2,3,4;3,4,5 5,4,3;4,3,2;3,2,1 1,2,6;4,3,5 empty`);
every permutation of `1..m*n` for the shapes 1x5, 5x1, 2x2, 2x3
and 3x2 enumerated in Lehmer-code order, so every relative
order those shapes can take is covered (`big sweep: 1704
combos, 25896 rank in all, checksum 773302776`); and 2000
random cases from the LCG (1..4 by 1..4, values a Fisher-Yates
shuffle of `1..m*n`, so distinct as stated) (`2000 random
cases: 38777 rank in all, checksum 256307171`). Every checksum
folds in each output cell in row-major order via
`(check * 131 + got) % 1000000007`, and the totals sum the
ranks. `minimize_maximum.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
recursive longest-chain oracle. 1500 random cases from the
harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the longest-chain oracle |
| P2 | ranks are positive and preserve relative order exactly in every row and column |
| P3 | every rank is forced (1, or an originally smaller row/column cell exactly one rank below), and the maximum equals the oracle's |
| P4 | scaling and shifting every value (`v * 7 + 100`) changes nothing |
| P5 | transposing the grid transposes the answer |
| P6 | reversing the row order, or the column order, reverses the answer the same way |
| P7 | bounds: maximum between `max(m, n)` and `m*n`, and some cell has rank 1 |
| P8 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum 580482042, 19500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20000 random cases from the LCG
(grids 1..12 by 1..12 holding a shuffled `1..m*n`). Every
implementation prints `20000 random cases: checksum 109876300`,
folding every output cell into the checksum.

BENCHTAB

Measured by hand under the build lock (load average about 2.0
from sibling kata work; mins in parentheses), medians of 15
runs: Kāra 60.0 ms (min 59.4 ms), Rust 72.7 ms (min 71.7 ms;
73.4 ms with overflow checks on), C 91.1 ms (min 88.0 ms; its
grid, cells and answer live in fixed stack arrays where the
others allocate a vector of vectors per case, but `qsort`'s
comparator callback costs more than that saves), and Python
916 ms (min 901 ms, median of 5). The Go mirror is written but
untested -- no Go toolchain on this machine.
