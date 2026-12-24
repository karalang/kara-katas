# 1905. Count Sub Islands

`grid1` and `grid2` are binary grids of the same size, `1` for land
and `0` for water. An island in `grid2` is a maximal group of land
cells connected 4-directionally. It is a sub-island when every cell
of it is also land in `grid1`. Return the number of sub-islands.

```
grid1 = [[1,1,1,0,0],[0,1,1,1,1],[0,0,0,0,0],[1,0,0,0,0],[1,1,0,1,1]]
grid2 = [[1,1,1,0,0],[0,0,1,1,1],[0,1,0,0,0],[1,0,1,1,0],[0,1,0,1,0]]  ->  3
grid1 = [[1,0,1,0,1],[1,1,1,1,1],[0,0,0,0,0],[1,1,1,1,1],[1,0,1,0,1]]
grid2 = [[0,0,0,0,0],[1,1,1,1,1],[0,1,0,1,0],[0,1,0,1,0],[1,0,0,0,1]]  ->  2
```

**Constraints:** `1 <= m, n <= 500`, both grids `m` by `n`, every
cell `0` or `1`. The harness big line uses 200 by 200 random grids
with about half the cells land; the bench uses the same size at the
same density, many times over.

Each arm is
`fn sub_islands(grid1: Vec[Vec[i64]], grid2: Vec[Vec[i64]]) -> i64`
(the solution arm as `Solution.sub_islands`, taking both grids
`own`; the brute arm as `sub_islands_brute`). An island of `grid2`
counts exactly when flooding it never steps on water in `grid1`.

## Approaches

| file | mechanism |
|---|---|
| `sub_islands.kara` ★ | depth-first flood of each island of `grid2` with an explicit stack and a `seen` grid, remembering whether every cell flooded is land in `grid1`. O(mn) |
| `sub_islands_solution.kara` | the Solution template's arm: breadth-first flood with a `VecDeque`, sinking each cell of `grid2` as it is queued. O(mn) |
| `sub_islands_brute.kara` | union-find over the land cells of `grid2` (right and below neighbours), then an island counts when none of its cells is water in `grid1`. O(mn) up to the union-find factor |
| `differential.kara` | the three arms against the statement read literally, five more properties |

All three arms print the same 3 lines: LeetCode's two examples, a
single land cell in both grids, land in `grid2` over water in
`grid1`, water in `grid2`, two diagonal land cells (two islands,
both sub), one island of `grid2` straddling water in `grid1`, and
no land in `grid2` at all (`3 2 1 0 0 2 0 0`); 200x200 random grids
with about half the cells land in each (`200x200 random grids:
687`); and 2000 random cases of 1 to 8 by 1 to 8 cells with each
grid's land density drawn from 0 to 10 in 10 (`2000 random cases:
1371 in all, checksum 184115082`). `sub_islands.py` mirrors the ★
arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: gather each island of `grid2` cell by cell into a
list, then check the whole list against `grid1`. 1500 random cases
of 1 to 8 by 1 to 8 cells with each grid's land density drawn from
0 to 10 in 10. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | between none and every island of `grid2` |
| P3 | `grid1` all land: every island counts |
| P4 | `grid1` all water: none counts |
| P5 | growing `grid1` to cover `grid2` only adds sub-islands, up to every island |
| P6 | the arms agree |

All 15,000 checks pass on every arm: `1500 cases: checksum
93519019, 15000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 200x200 grid pairs, each
cell land with probability 1/2 from the LCG. Every implementation
prints `100 rounds of 200x200 grids: checksum 911285610`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 5.8
at the start and 5.3 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 319 ms, Rust 459 ms (410 ms with overflow checks on),
C 175 ms, and Python 14.42 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
