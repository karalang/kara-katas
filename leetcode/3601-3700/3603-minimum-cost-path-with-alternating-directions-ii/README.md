# 3603. Minimum Cost Path with Alternating Directions II

You are given integers `m` and `n` and a
grid `waitCost` of size `m` by `n`. The
cost to enter cell `(i, j)` is
`(i + 1) * (j + 1)`. You start by entering
cell `(0, 0)` and paying its entry cost.
At each second: on odd-numbered seconds
you must move right or down, paying the
entry cost of the cell you step into; on
even-numbered seconds you must wait where
you stand, paying `waitCost[i][j]`. Return
the minimum total cost to reach
`(m - 1, n - 1)`. No wait is paid at the
start or at the destination.

```
m = 1, n = 2, waitCost = [[1, 2]] -> 3
m = 2, n = 2, waitCost = [[3, 5], [2, 4]] -> 9
m = 2, n = 3, waitCost = [[6, 1, 4], [3, 2, 5]] -> 16
```

In the first example the single move goes
right into `(0, 1)`, paying entry `1 + 2 =
3`; there is no intermediate cell, so no
wait is ever paid. In the second, going
down then right pays entries `1 + 2 + 4 =
7` plus the wait at the intermediate cell
`(1, 0)`, `2`, for `9`; right then down
would pay the wait at `(0, 1)`, `5`, for
`12`. In the third, right, down, right
pays entries `1 + 2 + 4 + 6 = 13` plus
waits `1` at `(0, 1)` and `2` at `(1, 1)`,
for `16`. In general a right/down path
pays the entry cost of every cell on it
plus the wait cost of every intermediate
cell: the first second is a move, so the
start never waits, and the walk ends on
arrival, so the destination never waits
either.

**Constraints:** `1 <= m, n <= 10^5`,
`m * n <= 10^5`, `0 <= waitCost[i][j] <=
10^5`. Each arm is `fn min_cost(m: i64, n:
i64, wait: ref Vec[Vec[i64]]) -> i64` (the
solution arm as `Solution.min_cost`; the
brute arm as `min_cost_brute`). The answer
stays below about `1.5 * 10^10` -- entry
costs along a path plus at most `m + n`
waits of `10^5` -- so nothing overflows
i64. Degenerate inputs (`m < 1`, `n < 1`,
or a wait grid whose shape is not `m` by
`n`) answer `-1` in every arm; the `1x1`
grid answers `1`, already at the
destination, its wait never paid.

## Approaches

Let `f(i, j)` be the cheapest amount paid
on entering `(i, j)`: entry costs up to
`(i, j)` plus waits of the intermediate
cells before it. Then `f(0, 0) = 1`, and
`f(i, j)` is `(i + 1) * (j + 1)` plus the
cheaper of `f(i - 1, j) + waitCost[i -
1][j]` and `f(i, j - 1) + waitCost[i][j -
1]`, the wait term dropped when the
predecessor is the start, which never
waits. The answer is `f(m - 1, n - 1)`,
with no wait added at the destination.
That recurrence is the star arm, rolled
into a single row: when cell `(i, j)` is
computed, `dp[j]` still holds the row
above and `dp[j - 1]` already holds this
row, so both predecessors are at hand.

The Solution arm never builds the table
row by row. Leaving a cell other than the
start costs that cell's wait (the even
second spent there) plus the entry cost
of the cell stepped into (the next odd
second); leaving the start costs only the
entry cost. Every right/down step is
therefore an edge of non-negative weight,
and the arm runs Dijkstra over the cells,
settling them cheapest-first from a
smallest-first priority queue and stopping
when the destination is settled -- its
wait is never charged, because waits are
charged on leaving a cell and the walk
stops on arrival. The brute arm assumes
none of this: it enumerates every
right/down path and simulates the seconds
literally, moving on odd seconds and
waiting on even ones. The differential
checks all three against an independent
oracle that relaxes every edge
Bellman-Ford style until nothing changes.

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | rolling-row DP: `f(i, j) = (i + 1) * (j + 1) + min(f(i - 1, j) + wait[i - 1][j], f(i, j - 1) + wait[i][j - 1])`, the wait term dropped when the predecessor is the start, `f(0, 0) = 1`, answer `f(m - 1, n - 1)` with no destination wait; one row rolled in place (`dp[j]` is the row above, `dp[j - 1]` this row); `O(m * n)` time, `O(n)` space |
| `min_cost_solution.kara` | the Solution template's arm: Dijkstra over the cells with a smallest-first `PriorityQueue` of `(distance, cell id)` pairs; leaving a cell costs its wait (waived for the start) plus the entry cost of the cell stepped into, stale queue entries are skipped against the distance table, and the first settling of the destination is the answer; `O(m * n * log(m * n))` time |
| `min_cost_brute.kara` | the statement literally: enumerate every right/down path by recursion, simulating the seconds -- move on odd seconds paying the entry cost of the cell stepped into, wait on even seconds paying that cell's wait unless it is the destination -- and keep the cheapest total; `O(binomial(m + n - 2, m - 1))`, small grids only |
| `differential.kara` | the three arms against an independent oracle (Bellman-Ford relaxation of every right/down edge in reverse cell order until nothing changes -- no row-by-row DP, no cheapest-first settling, no path enumeration), twenty properties in all, plus the structured harness cases, a `100x100` pattern grid, and the `10^5` ceiling lines |

Idiomatic probing notes. The Solution arm
pushes `(distance, cell id)` tuples onto a
`PriorityQueue` and destructures the pop
with `let (d, u) = heap.pop().unwrap();`
-- tuple order pops the cheapest cell
first, smallest id breaking ties. The
star arm takes predecessor minima with
`best.min(...)` and picks the waived start
wait with `let w = if ... { 0 } else {
... };`. The harness cases are a
`Vec[(i64, i64, Vec[Vec[i64]])]` of
`(m, n, wait)` tuples iterated by
reference, the brute arm recurses with a
`mut ref i64` best-so-far, and the
differential inflates start/destination
waits on a `wait.clone()`. All of these
checked and ran as written. No silent
workarounds were needed; gaps: none.

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (`3`, `9`, `16`) plus
extras, in order: the `1x1` grid `[[7]]`
(`1`); `(2, 1, [[5], [9]])`, one move with
no intermediate cell (`3`); a single row
and a single column with a wait of `10` in
the middle (`16` each); `2x2` with all
waits zero (`7`); `2x2` with a wait of
`100` on one intermediate cell and `0` on
the other, both ways round (`7` each);
`3x3` with all waits zero (`21`); `3x3`
with a wait of `100` at the centre (`21`,
the walk goes around it); `(1, 2, [[100,
100]])`, start and destination waits never
paid (`3`); `(3, 2, [[1, 9], [9, 1], [1,
1]])` (`22`); and the degenerate inputs
`(0, 2, [])`, `(2, 0, [[], []])`, `(-1, 2,
[[1, 2]])`, a short row `(2, 2, [[1, 2],
[3]])`, and a missing row `(3, 2, [[1, 2],
[3, 4]])` (`-1` each): `3 9 16 1 3 16 16 7
7 7 21 21 3 22 -1 -1 -1 -1 -1`; a big case
folding the answer for every `(m, n)` with
`m` and `n` in `1..10` (100 grids,
`wait[i][j] = (i * 13 + j * 29 + m * 3 + n
* 5) % 40`) (`big case: checksum
331624909`); and 1000 random cases from
the LCG (seed `3603`: `m` and `n` uniform
in `1..6`, each wait uniform in `0..30`)
(`1000 random cases: checksum 35437272`).
Every checksum folds an answer as `check =
(check * 131 + ans + 2) % 1000000007`, the
`+2` keeping the `-1` answers positive in
the fold. `min_cost.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it relaxes every right/down edge of the
cell graph Bellman-Ford style, round after
round in reverse cell order, until nothing
changes. No row-by-row dynamic program, no
cheapest-first settling, and no path
enumeration. Cases are 1000 random cases
from the LCG (seed `3603`, the same
generation as the harness), the structured
harness cases, a `100x100` pattern grid
(star and Solution arms against the
oracle), and the `10^5` ceiling lines (star
and Solution arms against a closed form;
the brute arm and the oracle are not fed
those).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `3`, `9` and `16`, on the star arm |
| P6 | the answer pays the entry floor: `1` for the `1x1` grid, else at least `1 + m * n` (start entry plus destination entry, everything else non-negative) |
| P7 | the answer is no more than either boundary path (all right then all down, or the reverse) |
| P8 | transposing the grid leaves the answer unchanged |
| P9 | inflating the start and destination waits changes nothing -- they are never paid |
| P10 | adding `7` to every wait adds `7` per intermediate cell, `7 * (m + n - 3)` in all (the `1x1` grid is unchanged) |
| P11 | doubling every wait at least keeps the answer and at most doubles it less the entry floor |
| P12 | zeroing every wait never raises the answer, and the zero-wait answer still pays the entry floor |
| P13 | a single row or column has one forced path, costed in closed form |
| P14 | each generated case is in the valid domain: `m` and `n` in `1..6`, waits in `0..30` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | the structured harness cases, degenerate inputs included, all arms against the oracle |
| P17 | a `100x100` pattern grid (`wait[i][j] = (i * 37 + j * 17) % 1000`), star and Solution arms against the oracle |
| P18 | the `10^5` ceiling lines -- a single row of 100000 cells and its transpose as a single column, `wait` cycling `0..6` -- star and Solution arms against the forced-path closed form |
| P19 | single-line random cases actually occur |
| P20 | genuine grid random cases actually occur |

All 13,069 checks pass: `1000 cases:
checksum 35437272, 13069 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases
generated in the loop: each case is a
`316x316` grid (99856 cells, inside the
`m * n <= 10^5` constraint) whose wait
costs are drawn row-major from the LCG
seeded `3603` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`, wait `draw % 100000`),
continuing across cases. Generation is
inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans + 2)
% 1000000007`. Every implementation prints
`40 cases: checksum 429894988`; that sink
was verified on the Kara bench program
(`karac check` and `karac run`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
Go mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.3-1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 31 ms, Rust 37 ms (36 ms overflow-checks), C 25 ms, Python 4295 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
