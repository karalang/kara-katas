# 3596. Minimum Cost Path with Alternating Directions I

You are given two integers `m` and `n`
representing the number of rows and
columns of a grid. The cost to enter cell
`(i, j)` is `(i + 1) * (j + 1)`. The path
begins by entering cell `(0, 0)` and
paying its entrance cost. At each step you
move to an adjacent cell: on odd-numbered
moves you must move right or down, and on
even-numbered moves you must move left or
up. Return the minimum total cost required
to reach `(m - 1, n - 1)`, or `-1` if it
is impossible.

```
m = 1, n = 1 -> 1
m = 2, n = 1 -> 3
```

In the first example you start on the
destination, paying `(0 + 1) * (0 + 1) =
1`. In the second, move 1 (odd) goes down
to `(1, 0)`, paying `(1 + 1) * (0 + 1) =
2`, for a total of `3`. Note the move
numbering the second example pins down:
the first step away from `(0, 0)` is move
1, so it is an odd move (right or down),
even though the statement also describes
entering `(0, 0)` as happening "on move
1". Every arm follows the example.

**Constraints:** `1 <= m, n <= 10^6`. Each
arm is `fn min_cost(m: i64, n: i64) ->
i64` (the solution arm as
`Solution.min_cost`; the brute arm as
`min_cost_brute`). Only three sizes are
reachable at all -- `1x1` answering `1`
and `2x1`/`1x2` answering `3` -- so the
answer never approaches the entrance cost
of a far cell, and no arm forms a product
that could overflow at the ceiling: the
star and Solution arms only multiply once
the destination is known to be one step
from the corner, and the brute arm is only
fed small grids. Sizes below the
constraint floor (`m < 1` or `n < 1`)
answer `-1` in every arm.

## Approaches

The alternating directions confine the
walk to the corner. Track `s = i + j`: the
start has `s = 0`, an odd move (right or
down) raises `s` by one, and the following
even move (left or up) lowers it by one,
so after every even move `s = 0` -- only
`(0, 0)` inside the grid -- and after
every odd move `s = 1`, only `(1, 0)` or
`(0, 1)`. The destination has `s = m + n -
2`, so it can be occupied only when `m + n
- 2` is `0` (the `1x1` grid, cost `1`) or
`1` (the `2x1` and `1x2` grids, reached on
move 1, cost `1 + m * n = 3`); every other
size answers `-1`, however large. That
invariant is the star arm. The Solution
arm never tracks `s`: from `(1, 0)` the
even move can only go up and from `(0, 1)`
only left, both back to `(0, 0)`, so every
pair of moves returns the walk to the
start and the destination can only be
occupied before any move or at the end of
move 1 -- it enumerates exactly those
possibilities. The brute arm assumes none
of this: it runs Dijkstra over the full
(cell, parity) state graph, so the
differential can check all three against
an independent Bellman-Ford oracle.

| file | mechanism |
|---|---|
| `minimum_cost_path.kara` ★ | the `s = i + j` invariant: the walk only occupies `s` in `{0, 1}`, so the destination (`s = m + n - 2`) is reachable only for `m + n - 2` in `{0, 1}`, answering `1`, `1 + m * n`, or `-1` otherwise; `O(1)` time |
| `minimum_cost_path_solution.kara` | the Solution template's arm: forced return -- every pair of moves brings the walk back to `(0, 0)`, so enumerate the destination being the start or the end of either first move (down to `(1, 0)`, right to `(0, 1)`) and answer `1`, `1` plus that cell's entrance cost, or `-1`; no invariant is tracked; `O(1)` time |
| `minimum_cost_path_brute.kara` | the statement literally: Dijkstra over (cell, parity-of-moves-made) states, start `(0, 0)` costing `1`, odd next moves right/down and even next moves left/up, stepping into a cell adding `(i + 1) * (j + 1)`, settled cheapest-first by linear scan; the first destination state settled is the answer, `-1` if the frontier runs dry; `O((m * n)^2)`, small grids only |
| `differential.kara` | the three arms against an independent oracle (Bellman-Ford relaxation of every (cell, parity) edge until nothing changes -- no cheapest-first settling, no `s` invariant, no forced-return enumeration), eighteen properties in all, and an exhaustive sweep of every `(m, n)` with `m` and `n` in `1..8` plus the structured harness cases |

Idiomatic probing notes. `Vec.filled(n,
false)` builds the brute arm's settled
table directly, the Solution arm picks its
first-move offsets with `let i = if k == 0
{ 1 } else { 0 };`, and answers print
through `f"{ans}"` collected into a
`Vec[String]` and joined. All three idioms
checked and ran as written. No silent
workarounds were needed; gaps: none.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`1`, `3`) plus extras, in
order: `(1, 2)`, the transposed reachable
grid (`3`); `(2, 2)`, `(1, 3)` and `(3,
1)`, the smallest unreachable grids (`-1`
each); `(3, 3)`, `(2, 3)` and `(3, 2)`
(`-1`); `(1, 6)` and `(6, 1)`, long thin
grids (`-1`); `(6, 6)` (`-1`); and the
degenerate sizes `(0, 1)`, `(1, 0)`, `(0,
0)` and `(-1, 2)`, below the constraint
floor (`-1` each): `1 3 3 -1 -1 -1 -1 -1
-1 -1 -1 -1 -1 -1 -1 -1`; a big case
folding the answer for every `(m, n)` with
`m` and `n` in `1..20` (400 grids, three
of them reachable) (`big case: checksum
11838347`); and 1000 random cases from the
LCG (seed `3596`: `m` and `n` uniform in
`1..4`, so the three reachable sizes recur
among the thirteen unreachable ones)
(`1000 random cases: checksum 779212438`).
Every checksum folds an answer as `check =
(check * 131 + ans + 2) % 1000000007`, the
`+2` keeping the `-1` answers positive in
the fold. The ceiling sizes are not in the
harness because the brute arm searches the
whole state graph; the differential checks
them on the star and Solution arms.
`minimum_cost_path.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it relaxes every edge of the (cell,
parity) state graph Bellman-Ford style,
round after round, until nothing changes.
No cheapest-first settling, no `s`
invariant, and no forced-return
enumeration. Cases are 1000 random cases
from the LCG (seed `3596`, the same
generation as the harness), plus an
exhaustive sweep of every `(m, n)` with
`m` and `n` in `1..8`, the structured
harness cases, degenerate sizes, and the
`10^6` ceiling, each checked on all three
arms where applicable (the brute arm and
the oracle are not fed the ceiling).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `1` and `3`, on the star arm |
| P6 | the answer is one of `-1`, `1`, `3` |
| P7 | transposing the grid leaves the answer unchanged |
| P8 | reachable exactly when `m + n <= 3` |
| P9 | a reachable answer is `1` for `1x1`, else `1 + m * n` |
| P10 | growing either dimension by two, or doubling both, is always unreachable |
| P11 | a grid with both dimensions at least `2` is unreachable |
| P12 | growing a one-step grid (answer `3`) by one in either dimension makes it unreachable |
| P13 | the two one-step grids `(1, 2)` and `(2, 1)` both answer `3` |
| P14 | each generated case is in the valid domain: `m` and `n` in `1..4` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every `(m, n)` with `m` and `n` in `1..8`, all arms against the oracle |
| P17 | exactly three of those 64 grids are reachable |
| P18 | the structured harness cases and degenerate sizes, all arms against the oracle; at the ceiling `(10^6, 10^6)`, `(1, 10^6)`, `(10^6, 1)`, `(10^6, 2)` and `(2, 10^6)` all answer `-1` on the star and Solution arms |

All 15,270 checks pass: `1000 cases:
checksum 779212438, 15270 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000000 cases
generated in the loop: each case draws `m`
and `n` uniform in `1..1000000` (the
constraint ceiling) from the LCG seeded
`3596` (`state = (state * 1103515245 +
12345) % 2147483648`, draw `state /
65536`), and every 1000th case is then
overwritten with a reachable size, cycling
`(1, 1)`, `(2, 1)`, `(1, 2)` by `c %
1000`, so the reachable answers recur
among the unreachable ceiling-sized ones.
Generation is inside the timed region for
every implementation; the arm itself is
`O(1)`, so the loop and the LCG dominate
and the numbers mostly compare loop and
modulo overhead, not algorithm work. The
sink folds every answer as `check = (check
* 131 + ans + 2) % 1000000007`. Every
implementation prints `2000000 cases:
checksum 374959528`; that sink was verified
on the Kara bench binary (`karac build
--release`, `KARAC_AUTO_PAR=0`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.5-1.8, sibling work on the same VM,
so medians are soft -- compiled runs were
bimodal, roughly 23 ms or 75 ms), one warmup
then medians of 5 whole-process runs
(Python 3): Kara 84 ms, Rust 75 ms (72 ms
overflow-checks), C 73 ms, Python 4068
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
