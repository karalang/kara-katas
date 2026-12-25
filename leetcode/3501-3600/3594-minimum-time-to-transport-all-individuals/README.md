# 3594. Minimum Time to Transport All Individuals

You are given `n` individuals at a base camp who need to
cross a river to a destination using a single boat that
can carry at most `k` people at a time. Environmental
conditions vary cyclically over `m` stages; stage `j`
has a multiplier `mul[j]`, and individual `i` crosses
alone in `time[i]` minutes under neutral conditions. A
group departing at stage `j` takes `max(time[i]) *
mul[j]` minutes over its members, and after a leg of
duration `d` the stage advances by `floor(d) % m` steps.
If individuals are left behind, exactly one person must
return with the boat; the return takes `time[r] *
mul[current_stage]` and advances the stage the same way.
The boat starts at the base camp at stage `0`. Return
the minimum total time to transport everyone, or `-1` if
it is not possible.


```
n = 1, k = 1, m = 2, time = [5],
    mul = [1.0, 1.3] -> 5.00000
n = 3, k = 2, m = 3, time = [2, 5, 8],
    mul = [1.0, 1.5, 0.75] -> 14.50000
n = 2, k = 1, m = 2, time = [10, 10],
    mul = [2.0, 2.0] -> -1.00000
```

In the second example individuals `0` and `2` cross
first: `max(2, 8) * 1.0 = 8` minutes, the stage advances
by `floor(8) % 3 = 2` to stage `2`, individual `0`
returns in `2 * 0.75 = 1.5` minutes advancing the stage
by `1` back to `0`, and individuals `0` and `1` cross in
`max(2, 5) * 1.0 = 5` minutes, for `14.5` in all. In the
third, a one-person boat can never make progress with
two people waiting, so the answer is `-1`.

**Constraints:** `1 <= n == time.length <= 12`, `1 <= k
<= 5`, `1 <= m == mul.length <= 5`, `1 <= time[i] <=
100`, `0.5 <= mul[i] <= 2.0`. Each arm is `fn
min_time(n: i64, k: i64, m: i64, time: ref Vec[i64],
mul: ref Vec[f64]) -> f64` (the solution arm as
`Solution.min_time`; the brute arm as `min_time_brute`).
Impossibility is exactly `k = 1` with `n > 1`: with `k
>= 2` a pair crossing and one returning always makes
progress. The empty input (below the constraint floor)
is already transported and answers `0` in every arm.
Answers are sums of legs, each an integer time times a
multiplier; the harnesses compare and fold them
quantized to thousandths (see below), so last-bit
summation order never matters.

## Approaches

The whole configuration is a finite state -- who is at
the destination, where the boat is, and the current
stage -- and every leg costs a positive amount, so this
is a shortest-path problem on at most `2 * m * 2^n =
40960` states. The star arm runs Dijkstra over that
graph directly, enumerating forward groups as submasks
of the people still at the base and single returners
from the destination. The Solution arm folds the boat
side away: every schedule pairs each forward crossing
except the last with the one return after it, so its
states are just `(mask, stage)` with the boat at the
base, its steps are crossing-plus-return macro-steps,
and the table is relaxed with a work queue (Bellman-Ford
order) instead of a heap, the final crossing scored once
the table settles. The brute arm walks schedules depth-
first exactly as stated, pruning only partial schedules
that cannot beat the best complete one or that revisit a
state no cheaper. The differential checks all three
against an independent oracle that encodes the state by
who is still at the base and extracts minima from a
hand-rolled binary heap.


| file | mechanism |
|---|---|
| `min_time.kara` ★ | Dijkstra over `(mask, stage, side)` states (mask at the destination, boat side 0/1): forward groups are submasks of the people still at the base with at most `k` members, costing `(slowest member) * mul[stage]` with the stage advancing by `floor(leg) % m`; returns are single people from the destination; group slowest times precomputed per mask; the first full-mask state settled is the answer, `-1` if the heap empties; `O(m * 3^n)` relaxations |
| `min_time_solution.kara` | the Solution template's arm: macro-steps pairing each forward crossing with the return after it, over `(mask, stage)` states with the boat at the base -- the boat side is folded away; the table is relaxed with a work queue until nothing improves (no heap, no settled set), and the final crossing that leaves nobody behind is scored from the settled table; `-1` if no final crossing is reachable |
| `min_time_brute.kara` | the statement literally: depth-first enumeration of schedules -- every group of at most `k` from the base (slowest member found by scanning, no precomputed table), every single returner from the destination, stage advancing by `floor(leg) % m` per leg -- pruned only by the best complete schedule so far and by revisiting a state no cheaper; no distance table is settled in order and no step is paired with another; small inputs only |
| `differential.kara` | the three arms against an independent oracle (Dijkstra over remaining-at-base states with a hand-rolled binary heap over a plain `Vec` -- no `PriorityQueue`, no macro-steps, no schedule walk), seventeen properties in all, and exhaustive small sweeps plus the structured harness cases |

Idiomatic probing notes. The natural heap entry is a
`(f64, state)` pair, but `f64` has no `Ord`, so
`PriorityQueue[(f64, i64)]` is rejected with
`error[E0236]: method 'push' is not callable on this
PriorityQueue: trait bound T: Ord is not satisfied;
(f64, i64, i64) does not implement Ord` (probed with a
three-tuple). The intended spelling is the ordered
wrapper: `import std.cmp.{F64};` and
`PriorityQueue[(F64, i64)]` holding `(F64.from(d),
state)`, popped smallest-first with the state breaking
ties, `top.0.value` recovering the distance -- that
checked and ran as written, so it is a designed idiom,
not a workaround, and no feature gap is filed.
`Vec.filled(n, 1e18)` builds the distance tables,
`mask.count_ones()` sizes groups, submask enumeration
`(group - 1) & remaining` walks forward groups,
`leg.floor() as i64` advances the stage, and answers
print as `f"{answer:.5}"`. A probe of these idioms
checked and ran as written. No silent workarounds were
needed.

All three arms print the same 3 lines. The first line is
the answers of the three examples above (`5.00000`,
`14.50000`, `-1.00000`) plus extras, in order: a lone
crossing at the fastest multiplier (`3.50000`); two
people who fit together (`4.00000`) and the same pair
with a one-person boat (`-1.00000`); everyone in one
boat (`6.00000`); a fast person escorting a slow one
(`100.00000`); the classic three-person shuttle at a
constant multiplier (`9.00000`); three equals where the
return stage is the fast one (`10.00000`); four doubling
times over four stages (`12.25000`); a three-person boat
for four slow people (`40.00000`); a single person with
boat capacity to spare (`12.00000`); the empty input
(below the constraint floor, `0.00000`); four equals in
one boat at multiplier `1.3` (`5.20000`); a slow person
with three fast escorts (`7.00000`); three people over
two stages (`15.75000`); a pair at the fastest
multiplier (`4.00000`); a pair where the slow two ride
together (`21.00000`); and five people who all fit in
one boat (`20.90000`): `5.00000 14.50000 -1.00000
3.50000 4.00000 -1.00000 6.00000 100.00000 9.00000
10.00000 12.25000 40.00000 12.00000 0.00000 5.20000
7.00000 15.75000 4.00000 21.00000 20.90000`; a big case
folding 729 cases -- every time array of length 4 over
`{1, 3, 6}`, boat capacities `1..3`, and multiplier
patterns `[1.0]`, `[1.0, 0.5]`, `[1.5, 0.75, 1.25]`
(`big case: checksum 430267170`); and 1000 random cases
from the LCG (seed `3594`: `n` in `1..7`, `k` and `m` in
`1..5`, times in `1..20`, multipliers hundredths in
`0.50..2.00`, so impossible one-person boats mix with
feasible cases) (`1000 random cases: checksum
702841510`). Every checksum folds the answer quantized
to thousandths -- `q = -1000` for `-1`, else
`floor(answer * 1000 + 0.5)` -- as `check = (check * 131
+ q + 1000) % 1000000007`, the `+1000` keeping the
impossible answer distinct and every fold non-negative.
Quantizing makes the sink insensitive to last-bit
summation order: with hundredth multipliers every leg is
a multiple of `0.01`, far from a thousandth boundary.
`min_time.py` mirrors the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of the three arms and
an independent oracle. The oracle shares no mechanism
with any arm: it encodes the state by who is still at
the base (the complement of the star arm's mask),
extracts its minimum from a hand-rolled binary heap over
a plain `Vec` -- no `PriorityQueue`, no `F64` wrapper --
and neither pairs a crossing with its return (the
Solution arm) nor walks schedules depth-first (the brute
arm). Answers are compared quantized to thousandths,
since different optimal schedules can sum the same legs
in different orders and differ in the last bit. Cases
are 1000 random cases from the LCG (seed `3594`, the
same generation as the harness), exhaustive small
sweeps, the structured harness cases, degenerate inputs,
and the `n = 12` ceiling (the brute arm is not fed the
ceiling).


| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle (quantized) |
| P2 | the Solution arm's answer agrees with the oracle (quantized) |
| P3 | the brute arm's answer agrees with the oracle (quantized) |
| P4 | the arms agree with each other (quantized) |
| P5 | the three examples, `5.00000`, `14.50000` and `-1.00000`, on the star arm |
| P6 | impossible exactly when `k = 1` and `n > 1` -- with `k >= 2` a pair crossing and one returning always makes progress |
| P7 | when everyone fits in one boat (`k >= n`) the single crossing at stage 0 bounds the answer above (splitting to reach a faster stage can beat it, so equality does not hold) |
| P8 | permuting the individuals (reversing them) changes nothing |
| P9 | a bigger boat never hurts, and a two-person boat is always feasible |
| P10 | with every multiplier equal the stage is irrelevant: `m` stages of `mul[0]` answer as one stage does |
| P11 | the slowest individual crosses at least once, on a leg costing at least their time at the fastest multiplier |
| P12 | no arm mutates the caller's `time` or `mul` |
| P13 | each generated case is in the valid domain: `n` in `1..7`, `k` and `m` in `1..5`, times in `1..20`, multipliers in `0.50..2.00` |
| P14 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P15 | exhaustive sweeps -- every time array of length 3 over `{1, 2, 5}` with `k` in `1..3` and three multiplier patterns, and every array of length 4 over `{1, 4}` with `k` in `1..2` and two patterns -- all arms against the oracle |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | degenerate inputs (empty answers `0` on every arm, a lone individual, a one-person boat with two people answering `-1` on every arm); at the ceiling `n = 12, k = 5, m = 5` the star and Solution arms agree with the oracle, and a one-person boat at the ceiling answers `-1` |

All 12,022 checks pass: `1000 cases: checksum 702841510,
12022 checks over 3 arms: 0 failures`. The checksum
folds in each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 cases of `n = 9, k = 5, m
= 5` (`k` and `m` at their ceilings; `n = 12` makes the
Python mirror take seconds per case, so the bench stops
at 9) generated in the loop: for case `c`, `time[i] = 1
+ (c * 31 + i * 17) % 100` and `mul[j] = (50 + (c * 37 +
j * 53) % 151) / 100`, hundredths in `0.50..2.00`.
Generation is inside the timed region for every
implementation. The sink folds every answer quantized to
thousandths -- `q = -1000` for `-1`, else `floor(answer
* 1000 + 0.5)` -- as `check = (check * 131 + q + 1000) %
1000000007`. Every implementation prints `50 cases:
checksum 20818691`; that sink was verified on the Kara
bench source (via `karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The Go mirror is
untested, no Go toolchain. The C mirror uses fixed-size
stack arrays reused across cases, where the other
mirrors allocate a fresh list per case, so its time is
not like-for-like on allocation.


BENCHTAB


Measured by hand under the build lock (load about
1.1-1.2, sibling work on the same VM, so medians are
soft), one warmup then medians of 5 whole-process runs
(Python 3): Kara 105 ms, Rust 89 ms (86 ms overflow-
checks), C 83 ms, Python 2711 ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
