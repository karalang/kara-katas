# 3619. Count Islands With Total
Value Divisible by K

You are given an `m x n` matrix
`grid` and a positive integer `k`.
An island is a group of positive
integers (representing land) that
are 4-directionally connected
(horizontally or vertically). The
total value of an island is the sum
of the values of all cells in the
island. Return the number of islands
with a total value divisible by `k`.

```
([[0,2,1,0,0],[0,5,0,0,5],
  [0,0,1,0,0],[0,1,4,7,0],
  [0,2,0,0,8]], 5) = 2
([[3,0,3,0],[0,3,0,3],
  [3,0,3,0]], 3) = 6
```

In the first example the grid
contains four islands, with total
values 8 (the 2, 1 and 5 in the top
rows), 5, 15 (the 1, 1, 4, 7 and 2
in the lower left) and 8; the 5 and
the 15 are divisible by 5. In the
second, the six 3s touch only
diagonally, so they are six separate
islands, each with total value 3,
divisible by 3.

**Constraints:** `m == grid.length`,
`n == grid[i].length`, `1 <= m, n <=
1000`, `1 <= m * n <= 10^5`, `0 <=
grid[i][j] <= 10^6`, `1 <= k <=
10^6`. Each arm is `fn
count_islands(grid: ref
Vec[Vec[i64]], k: i64) -> i64` (the
solution arm as
`Solution.count_islands`; the brute
arm as `count_islands_brute`).
Degenerate inputs outside the
constraints -- no rows, an empty or
ragged row, or `k < 1` -- answer 0
in every arm, and nonpositive cells
are water.

## Approaches

An island is a 4-connected component
of positive cells, and only whether
its sum is divisible by `k` matters.
The star arm scans the grid once and
floods each island from its first
unvisited land cell with an explicit
stack: cells are marked seen when
pushed, so each is pushed and popped
at most once, and the running total
is kept modulo `k` -- `(sum_mod +
cell % k) % k` -- so it never grows,
even though an island can total
`10^5 * 10^6 = 10^11`. The island
counts exactly when the stack
empties on `sum_mod == 0`. The
explicit stack is the scaling
choice: a snaking island of `10^5`
cells is `10^5` recursive calls
deep, which is what the Solution arm
does -- `sol_dfs` returns a cell's
value plus the recursive sums of its
unseen positive neighbours, the full
sum (at most `10^11`, far inside
`i64`), and the scan counts it when
divisible by `k`. The brute arm
remembers nothing between cells:
every land cell refloods its whole
island with a fresh seen array,
collecting the full sum and the
least flat index in the island, and
counts the island only when it is
that least index, the canonical
representative -- `O((m * n)^2)`
when one island fills the grid. The
differential checks all three
against an independent oracle that
union-finds land cells with their
right and down neighbours and
aggregates values into root sums,
sharing no mechanism with any arm.

| file | mechanism |
|---|---|
| `count_islands.kara` ★ | one scan, explicit-stack flood fill per island (marked seen on push, flat `Vec[bool]`), running total kept modulo `k`; `O(m * n)` time and space, no recursion-depth limit |
| `count_islands_solution.kara` | the Solution template's arm: recursive DFS returning each island's full sum (at most `10^11`), counted when divisible by `k`; `O(m * n)` time and space, `O(m * n)` recursion depth on a snake |
| `count_islands_brute.kara` | no shared visited state: every land cell refloods its island from scratch and counts it only as the island's least flat index (canonical representative) when the sum is divisible by `k`; `O((m * n)^2)` worst case |
| `differential.kara` | the three arms against an independent oracle (union-find over right/down neighbours, values aggregated into root sums -- no flood fill, no recursion, no reflooding), twenty-three properties in all, plus the structured harness cases, the 100 constructed big grids, exhaustive 2x3 ternary and 3x3 binary sweeps, a 1x1000 snake, and a 100x100 block of `10^6` cells (star and oracle only) |

Idiomatic probing notes.
`Vec[Vec[i64]]` literals and
`grid[i][j]`, `Vec.filled(m * n,
false)`, a `Vec[(i64, i64)]`
direction table iterated with
`dirs.iter()`,
`stack.pop().unwrap()`, a `mut ref
Vec[bool]` seen array threaded
through recursion, returning
`(Vec[Vec[i64]], i64)` and `(i64,
i64)` tuples, `grid.clone()` and
`grid[i].clone()`, and
`Vec[(Vec[Vec[i64]], i64)]` harness
cases iterated by reference were all
probed with `karac check` and runs
and work as written. Two diagnostics
were met and are deliberate, not
gaps: writing `grid[0][0] = 0`
through the `ref` parameter is
rejected (`error[E0517]: `grid` is a
`ref` parameter, so an assignment
through `grid` cannot modify it`),
so the arms keep a separate seen
array instead of zeroing visited
cells in place; and moving a harness
case out of a `Vec` by index is
rejected
(`error[E_INDEX_MOVE_NON_COPY]`), so
the harness iterates `cases.iter()`.
No other gaps (classification:
none).

All three arms print the same 3
lines. The first line is the answers
of the two examples above (2, 6)
plus extras, in order: a single
water cell, a single land cell
divisible and not, all water, two
diagonal cells at `k = 1` and `k =
2`, one 2x2 island summing to 10 at
`k = 5` and `k = 3`, a single row 2,
3, 5 separated by water at `k = 5`
and `k = 1`, a single column, a ring
around a hole summing to 8 at `k =
4` and `k = 3`, a 3x3 checkerboard
of 2s, cells at the `10^6` ceiling
joined and separated at `k = 10^6`
and `k = 999983`, two rows of
islands split by a water row, a
mixed 3x4, and the degenerate inputs
(no rows, an empty row, a ragged
grid, `k = 0`, a negative cell
treated as water): `2 6 0 1 0 0 2 0
1 0 1 3 1 1 0 5 1 2 0 3 2 0 0 0 0
1`; a big case folding the answers
of the 100 grids with `m` and `n` in
1..10 (cell `(i, j)` is `(i * 13 + j
* 29 + m * 3 + n * 5) % 7`, `k = 1 +
(m + n) % 5`) (`big case: checksum
627122246`); and 1000 random cases
from the LCG (seed `3619`: `m` and
`n` uniform in 1..6, each cell 0
with probability 1/3 and otherwise
uniform in 1..8, `k` uniform in
1..7) (`1000 random cases: checksum
605088619`). Every checksum folds an
answer as `check = (check * 131 +
ans + 1) % 1000000007`.
`count_islands.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it
union-finds every land cell with its
positive right and down neighbours
(path-halving find), aggregates each
cell's value into its root's sum,
and counts roots whose sum is
divisible by `k` -- no flood fill,
no recursion, no reflooding. Cases
are 1000 random cases from the LCG
(seed `3619`, the same generation as
the harness), the 100 constructed
big grids, the structured harness
cases, exhaustive sweeps of every
2x3 grid over `{0, 1, 2}` at `k =
1..4` and every 3x3 grid over `{0,
2}` at `k = 1..3`, a 1x1000 snake of
1s (one island summing to 1000; all
arms run it, the Solution arm
recursing 1000 deep), and a 100x100
block of `10^6` cells (one island
summing to `10^10`; star and oracle
only, since the Solution arm would
recurse 10000 deep and the brute arm
would reflood 10000 cells 10000
times).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 2 and 6, on the star arm |
| P6 | the answer is between 0 and the number of land cells |
| P7 | `k = 1` counts every island, so no `k` counts more |
| P8 | a zero border around the grid changes nothing |
| P9 | transposing the grid changes nothing |
| P10 | flipping the row order changes nothing |
| P11 | scaling every cell by `k` makes every island divisible |
| P12 | the zeroed grid has no islands at any `k` |
| P13 | appending a zero row changes nothing |
| P14 | each generated case is in the valid domain: rectangular, cells in `0..10^6`, `k >= 1` |
| P15 | the star arm is deterministic |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 100 constructed big grids, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every 2x3 grid over `{0, 1, 2}`, every `k` in 1..4, all three arms against the oracle |
| P19 | exhaustive: every 3x3 grid over `{0, 2}`, every `k` in 1..3, all three arms against the oracle |
| P20 | a 1x1000 snake of 1s: 0 at `k = 7`, 1 at `k = 8`, all arms against the oracle at `k = 1000` |
| P21 | a 100x100 block of `10^6` cells (sum `10^10`): star and oracle agree at `k = 10^6`, `999983` and 7, answering 1 at `k = 10^6` |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | zero and positive answers both actually occur among the random cases |

All 18,845 checks pass: `1000 cases:
checksum 605088619, 18845 checks
over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 50
queries, each a 250x400 grid (100000
cells, the constraint ceiling)
generated in the loop from the LCG
seeded `3619` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across queries. Each cell draws
once: water when `draw % 5 < 2`,
otherwise `1 + (draw / 5) %
1000000`, so about three fifths of
the grid is land in large islands
with values across the whole
constraint range. Then `k` is one
more draw, `1 + draw % 97`.
Generation is inside the timed
region for every implementation. The
sink folds every answer as `check =
(check * 131 + ans + 1) %
1000000007`. Every implementation
prints `50 cases: checksum
530140098`; that sink was verified
on the Kara bench source (`karac
check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror.
The Kara bench binary was built and
measured by the coordinator; the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 0.9-1.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 230 ms, Rust 239 ms (240 ms overflow-checks), C 168 ms, Python 5338 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
