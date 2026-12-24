# 3459. Length of Longest V-Shaped Diagonal Segment

Given a 2D integer matrix `grid` of size `n x m`, where
each element is either `0`, `1`, or `2`, return the length
of the longest V-shaped diagonal segment, or `0` if none
exists. A V-shaped diagonal segment starts with `1`, the
subsequent elements follow the infinite sequence
`2, 0, 2, 0, ...`, it starts along a diagonal direction,
continues the sequence in the same diagonal direction,
and makes at most one clockwise 90-degree turn to another
diagonal direction while maintaining the sequence.

```
grid = [[2,2,1,2,2],[2,0,2,2,0],[2,0,1,1,0],
        [1,0,2,2,2],[2,0,0,2,2]]            ->  5
grid = [[2,2,2,2,2],[2,0,2,2,0],[2,0,1,1,0],
        [1,0,2,2,2],[2,0,0,2,2]]            ->  4
grid = [[1,2,2,2,2],[2,2,2,2,0],[2,0,0,0,0],
        [0,0,2,2,2],[2,0,0,2,0]]            ->  5
grid = [[1]]                                 ->  1
```

**Constraints:** `1 <= n, m <= 500`; `grid[i][j]` is
either `0`, `1` or `2`. Each arm is
`fn len_of_v_diagonal(grid: Vec[Vec[i64]]) -> i64` (the
solution arm as `Solution.len_of_v_diagonal`; the brute
arm as `len_of_v_diagonal_brute`), keeping LeetCode's own
method name for the question. All three arms list the
four diagonal directions clockwise -- down-right,
down-left, up-left, up-right -- so the clockwise turn
from direction `d` is `(d + 1) % 4`.

## Approaches

| file | mechanism |
|---|---|
| `longest_v_shaped_diagonal_segment.kara` ★ | iterative dynamic programming over (cell, direction, turned, phase): `dp[turned][dir][phase][cell]` is the longest run starting at that cell moving in `dir` (turn already spent if `turned` is 1), the cell itself holding 2 for phase 0 and 0 for phase 1, alternating thereafter; the recurrence steps straight or, if the turn remains, steps in the clockwise direction into a turned state, and sweeping cells opposite to `dir` (rows and columns each reversed when `dir` points that way), turned layer first, computes every state after its successors; the answer starts at each 1 and steps into an unturned phase-0 state |
| `longest_v_shaped_diagonal_segment_solution.kara` | the Solution template's arm: precomputed straight diagonal runs plus an explicit first-leg walk -- `run[dir][phase][cell]` is the length of the straight alternating run from that cell in direction `dir` at that phase, computed by the same opposite sweep, and then from every 1 and starting direction the first leg is walked cell by cell while the clockwise turn at each cell of the leg is priced in O(1) from the run table in the turned direction at the phase the sequence has reached; no "turned" flag and no memoisation across starts |
| `longest_v_shaped_diagonal_segment_brute.kara` | literal depth-first enumeration: from every 1 and every starting direction, step cell by cell exactly as the statement describes -- the next cell must hold the next value of `2, 0, 2, 0, ...` -- trying both continuing straight and, once only, the clockwise turn, with no memoisation or tables |
| `differential.kara` | the three arms against a literal shape-enumeration oracle, nine more properties |

Idiomatic probing notes. Nested vector literals
(`[[2, 2, 1], ...]`) as grid arguments, building the big
grid with `(0..500).map(|_| (0..500).map(|_| 2).collect())
.collect()` and then assigning into it with
`grid[i][i] = ...`, direction tables as `Vec[i64]`
literals indexed by a computed direction, descending
sweeps written as `while` loops over a reversed index
(`let r = if dr[dir] > 0 { n - 1 - ri } else { ri };`),
the flat DP table indexed
`dp[((t * 4 + dir) * 2 + phase) * cells + r * m + c]`,
and the brute arm's recursive
`dfs(grid: ref Vec[Vec[i64]], ...)` all work as written.
No feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `[[0]]` and `[[2]]` (no 1, so `0`), `[[1, 2], [2, 0]]`
(the only diagonal step lands on 0, so `1`),
`[[1, 0], [0, 2]]` (`2`), a counterclockwise-only trap --
`[[2,2,2,2,2],[2,2,2,2,2],[1,2,2,2,0],[2,2,2,2,2],
[2,2,0,2,2]]`, where `(2,0) -> (3,1) -> (4,2)` could
continue up-right to `(3,3) -> (2,4)` for length 5 if the
turn could be counterclockwise, but the clockwise turn
from down-right is down-left, off the grid, so the answer
is `3` -- a straight diagonal `1, 2, 0, 2` (`4`), and
five more small grids (`5 4 5 1 0 0 1 2 3 4 2 3 2 1 1 2`);
a big case, a 500x500 grid (the constraint maximum) of 2s
carrying one long V -- a 1 at `(0, 0)`, the sequence down
the main diagonal to `(249, 249)`, a clockwise turn, and
the sequence continuing down-left to `(498, 0)`, 499
cells, turning early into the surrounding 2s gaining at
most one cell (`big case: 499`); and 2000 random cases
from the LCG (1..8 rows and columns, each cell 1 with
probability 1/5 and 2 or 0 with probability 2/5 each, so
alternating runs actually occur)
(`2000 random cases: checksum 105632431`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`longest_v_shaped_diagonal_segment.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal shape-enumeration oracle: for every starting 1,
starting direction, and choice of how many steps the
first leg takes before the clockwise turn (`n + m` steps
or more meaning the turn never comes inside the grid),
the exact shape is simulated cell by cell against the
statement -- 1, then `2, 0, 2, 0, ...` -- and the longest
fitting prefix recorded. No DP table, no run table, no
recursion. 1500 random cases from the same LCG generation
as the harness.

| | property |
|---|---|
| P1 | the three arms equal the literal shape-enumeration oracle |
| P2 | rotating the grid 90 degrees clockwise preserves the answer (directions and the clockwise turn rotate with it; a reflection would not do) |
| P3 | rotating 180 degrees preserves the answer |
| P4 | rotating 270 degrees preserves the answer |
| P5 | with every 1 replaced by 2, no segment can start, so the answer is 0 |
| P6 | an all-1 grid answers exactly 1 (the value after a starting 1 must be 2) |
| P7 | the answer is at most `max(n, m)` -- one coordinate moves monotonically along the whole segment -- and at least 1 exactly when a 1 exists |
| P8 | with every 2 replaced by 0, no segment can take its first step, so the answer is 1 exactly when a 1 exists, else 0 |
| P9 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 378710323,
18000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 80 random 120x120 grids from
the LCG (each cell 1 with probability 1/5 and 2 or 0 with
probability 2/5 each, so alternating 2, 0 runs actually
occur), folding each case's answer into the checksum.
Every implementation prints
`80 random cases: checksum 879169824`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation; the DP table is 16 states per cell, so
the table sweep dominates the grid building.

BENCHTAB

Measured by hand under the build lock (1-minute load
average about 2.7 at the start and 3.0 at the end, with
sibling work on the same VM, so the medians are soft),
one warmup run then medians of 5 whole-process runs:
Kara 160 ms, Rust 177 ms (307 ms with overflow checks
on), C 125 ms, and Python 9.8 s (median of 3).

The Go mirror is written but untested -- no Go toolchain
on this machine.
