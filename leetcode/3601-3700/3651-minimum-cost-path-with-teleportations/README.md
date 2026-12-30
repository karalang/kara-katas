# 3651. Minimum Cost Path with Teleportations


You are given an `m x n` 2D integer
array `grid` and an integer `k`. You
start at the top-left cell `(0, 0)` and
your goal is to reach the bottom-right
cell `(m - 1, n - 1)`. There are two
types of moves available: a **normal
move** right or down from `(i, j)` to
`(i, j + 1)` or `(i + 1, j)`, costing
the value of the destination cell; and
**teleportation** from any cell `(i, j)`
to any cell `(x, y)` such that
`grid[x][y] <= grid[i][j]`, costing 0,
usable at most `k` times. Return the
minimum total cost to reach `(m - 1, n -
1)` from `(0, 0)`. The start cell itself
is never paid for.

```
grid = [[1,3,3],[2,5,4],[4,3,5]], k = 2 -> 7
grid = [[1,2],[2,3],[3,4]], k = 1 -> 9
```

In the first example, move down to `(1,
0)` for 2, right to `(1, 1)` for 5 more,
then teleport into `(2, 2)` -- its value
5 is at most the current cell's 5 -- for
0, totalling 7. In the second, no
teleport helps: down, right, down pays
`2 + 3 + 4 = 9`.

**Constraints:** `2 <= m, n <= 80`, `m
== grid.length`, `n == grid[i].length`,
`0 <= grid[i][j] <= 10^4`, `0 <= k <=
10`. A walk enters at most `m + n - 2 <=
158` cells by normal moves between
teleports, each worth at most `10^4`, so
answers stay under `2 * 10^6` and fit
comfortably in an `i64`. Each arm is `fn
min_cost(grid: ref Vec[Vec[i64]], k:
i64) -> i64` (the solution arm as
`Solution.min_cost`; the brute arm as
`min_cost_brute`). The arms also answer
the degenerate cases outside the
constraints: an empty grid answers -1, a
single cell is already the destination
(0), single rows and columns walk or
teleport along the line, and a negative
`k` is treated as no teleports.

The key observation is that a teleport
landing cost depends only on the
destination's value, not its position.
Fix the number of teleports used and let
`dp[cell]` be the cheapest cost of
reaching the cell in that layer, after
any number of normal moves. Normal moves
go only right and down, so one row-major
sweep relaxing each cell from its top
and left neighbours settles a layer.
Landing on a cell `c` by one more
teleport costs the cheapest `dp[source]`
over all sources with `grid[source] >=
grid[c]`, since exactly those sources
may teleport into `c`. Sorting the cells
by value once and sweeping from the
dearest down while carrying the running
minimum of `dp` computes every landing
cost in a single pass -- with cells of
equal value folded into the running
minimum as a group before any of them is
seeded, because equal values may
teleport into each other. Note the
direction of the inequality: you
teleport *down* in value, for free, so
the expensive part of any route is
climbing onto a cell dear enough to
teleport from, and a destination worth
no more than the start cell is
teleported into for free whenever `k >=
1`.

## Approaches


The star arm runs the layered dynamic
program above: cells sorted by value
once, each of the `k + 1` layers seeded
by the descending-value running-minimum
sweep and settled by a row-major
relaxation sweep, the answer the
cheapest destination label over all
layers. The Solution arm never sweeps a
layer: it runs Dijkstra over the
explicit state graph of `(cell,
teleports used)`, routing each teleport
through a chain of bucket nodes -- one
bucket per value in the grid's value
range, per layer transition -- where a
cell enters its own value's bucket for
free, buckets fall through to the next
lower value for free, and a bucket exits
for free into every cell of that value
in the next layer. The brute arm is the
statement literally: recursion over
`(row, column, teleports used)` trying
right, down, and a teleport to every
cell worth at most the current cell, the
current cell itself included; the
recursion is well founded (normal moves
raise `row + column`, teleports raise
the count), so memoising each state is
exact. The differential checks all three
against an independent oracle that keeps
a label per state and relaxes every
legal move, teleport destinations
enumerated pair by pair, in repeated
whole-table sweeps until nothing
changes.

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | layered DP over the teleport count: cells sorted by value once, each layer seeded by a descending-value running-minimum sweep (equal values grouped before seeding), then settled by a row-major top/left relaxation sweep; `O(mn log mn + k mn)` |
| `min_cost_solution.kara` | the Solution template's arm: Dijkstra over the `(cell, teleports used)` state graph, teleports routed through per-value bucket chains (enter at the source value, fall to lower buckets, exit into that value's cells in the next layer), min-first `PriorityQueue[(i64, i64)]`, stale entries skipped, early exit when a destination state is popped |
| `min_cost_brute.kara` | literal definition: memoised recursion over `(row, column, teleports used)` trying right, down, and a teleport to every cell worth at most the current cell, itself included; every state enumerates every teleport destination, small grids only |
| `differential.kara` | the three arms against an independent oracle (per-state labels, every legal move relaxed pair by pair in repeated whole-table sweeps until a fixed point -- no sorted sweep, no priority queue, no recursion), twenty-two properties in all, plus the structured harness cases, degenerate inputs, 80x80 grids at the ceiling, the 200 big-case grids, and the 1000 random cases |

Idiomatic probing notes. `cells.sort()`
on a `Vec[(i64, i64)]` ordering by value
then flat index, the reverse group sweep
over the sorted cells, a relaxation
helper taking `mut ref Vec[i64]`, a `mut
ref PriorityQueue[(i64, i64)]`
relaxation helper for the bucket-node
Dijkstra, `Vec.filled(width, [])` for
the cells-by-value buckets (each bucket
its own vector), recursion carrying a
`mut ref Vec[i64]` memo table, and
nested `Vec[Vec[i64]]` grid literals
inside `(grid, k)` tuples were all
probed with `karac check` and runs and
work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the two examples (7,
9) plus extras, in order: already at the
destination (0); no teleports on a 2x2
(6); a teleport that cannot help there
(6); teleporting straight from the start
into an equal-valued destination (0);
paying 100 to climb onto a cell that can
teleport into the cheap destination
(100), against 102 with no teleport; an
all-zero grid (0); teleporting from a
zero start into a zero destination (0);
ten teleports that still cannot beat
walking (8); a three-teleport
stepping-stone chain -- teleport to a 5,
climb to a 9, teleport to a 9, climb to
a 20, teleport into the 20 destination
-- for 29, against 100 with only two
teleports; equal values teleporting (0)
against a destination one dearer than
the start, forcing the 100 climb (100);
the value ceiling with no teleport
(20000) and with one (0); a single row
(9); a single column (5); teleporting
along a row straight into the
destination (0); climbing to 50 and
teleporting into the destination (50);
the first example with ten teleports, no
cheaper (7); a zero start that must
climb to 10 before teleporting in (10);
and a descending grid teleported across
for free (0): `7 9 0 6 6 0 100 102 0 0 8
29 100 0 100 20000 0 9 5 0 50 7 10 0`; a
big case folding 200 deterministic 6x6
grids, cell `(i, j)` worth `(7i + 11j +
5t) % 13` with `k = t % 5` for `t` in
`0..200` (`big case: checksum
675323694`); and 1000 random cases from
the LCG (seed `3651`: `m` and `n`
uniform in `2..4`, `k` uniform in
`0..3`, cell values uniform in `0..9`,
drawn in that order, cells row by row,
with 389 of the 1000 answers 0) (`1000
random cases: checksum 906722636`).
Every checksum folds an answer as `check
= (check * 131 + ans) % 1000000007`;
answers are never negative on a
non-empty grid, so no offset is needed.
`min_cost.py` mirrors the ★ arm and its
output is byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it keeps a label for every state
`(cell, teleports used)` and relaxes
every legal move -- right and down
paying the destination value, and every
teleport to a cell worth at most the
source, enumerated pair by pair -- in
repeated whole-table sweeps until a
sweep changes nothing, answering from
the cheapest destination label over all
layers. The brute arm, which enumerates
every teleport destination literally, is
what validates the other arms' modelling
of the teleport rule, equal values
included, and it agrees with the oracle
on every case. Cases are 1000 random
cases from the LCG (seed `3651`, the
same generation as the harness), the 200
deterministic big-case grids, the
structured harness cases, degenerate
inputs (empty grids, a single cell with
teleports to spare, a negative `k`), and
80x80 grids at the ceiling (a diagonal
gradient `grid[i][j] = i + j` at `k =
10` answering 12561 -- every unit rise
of `i + j` is paid at least once at its
destination value and teleports never
raise `i + j` for free, so the answer is
`1 + 2 + ... + 158` however the
teleports are spent -- and a grid at the
value ceiling answering 1580000 at `k =
0` and 0 at `k = 10`; star and Solution
arms, since the brute arm and the oracle
enumerate teleport destinations pair by
pair). The checksum folds in each oracle
answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal teleport check) |
| P4 | the arms agree with each other |
| P5 | the examples, 7 and 9 |
| P6 | the answer is between 0 and `9 * (m + n - 2)` |
| P7 | scaling every cell by 3 scales the answer by 3 |
| P8 | one more teleport never hurts |
| P9 | forbidding teleports can only hurt, and the star arm at `k = 0` is the oracle at `k = 0` |
| P10 | transposing the grid changes nothing |
| P11 | raising the start cell by 5 never hurts |
| P12 | a zero destination with a teleport to spend answers 0 |
| P13 | the star arm is deterministic |
| P14 | each generated case is in the valid domain |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 200 big-case grids, all arms against the oracle, folding to the harness big checksum |
| P17 | degenerate inputs against the oracle, and 80x80 grids at the ceiling on the star and Solution arms |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P19 | zero and positive answers both actually occur among the random cases (389 and 611) |
| P20 | ten teleports already saturate these small grids; twenty answer the same |
| P21 | walking the first row and the last column bounds the answer |
| P22 | a destination worth no more than the start is teleported into for free whenever `k >= 1` |

All 16,697 checks pass: `1000 cases:
checksum 906722636, 16697 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 60 cases
generated in the loop. Each case is an
80x80 grid -- the constraint ceiling --
with `k = 10` teleports, cell values
drawn from the LCG seeded `3651` (`state
= (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`) as
`draw % 10000`, row by row, continuing
across cases. Every case sorts the 6400
cells by value once, then runs eleven
layers (the no-teleport layer and one
per teleport), each a descending-value
teleport sweep plus a row-major
relaxation sweep; there is no early
exit, so every case does the full work
whether or not a teleport happens to
reach the destination for free (28 of
the 60 answers are 0). Generation is
inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans) %
1000000007`. Every implementation prints
`60 cases: checksum 501784324`; that
sink was verified on the Kara bench
source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the
C mirror (`clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 71 ms |
| Rust (`rustc -O`) | 72 ms |
| Rust (`rustc -O`, overflow-checks) | 77 ms |
| C (`clang -O3`) | 115 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.40 s |
