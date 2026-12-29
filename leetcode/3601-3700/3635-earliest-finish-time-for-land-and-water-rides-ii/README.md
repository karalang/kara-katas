# 3635. Earliest Finish Time for
Land and Water Rides II

There are two categories of theme park
attractions: land rides and water rides.
Land ride `i` can first be boarded at
`landStartTime[i]` and lasts
`landDuration[i]`; water ride `j` can
first be boarded at `waterStartTime[j]`
and lasts `waterDuration[j]`. A tourist
must experience exactly one ride from
each category, in either order. A ride
may be started at its opening time or
any later moment; starting at time `t`
finishes at `t + duration`; and after
finishing one ride the tourist may
immediately board the other if it is
already open, or wait until it opens.
Return the earliest possible time at
which both rides are finished. This is
the harder variant of #3633, with the
same examples and much larger
constraints.

```
landStartTime = [2, 8], landDuration = [4, 1],
waterStartTime = [6], waterDuration = [3] -> 9
landStartTime = [5], landDuration = [3],
waterStartTime = [1], waterDuration = [10] -> 14
```

In the first example, land ride 0 starts
at 2 and finishes at 6, exactly when the
water ride opens, so it finishes at 9;
every other plan finishes at 10 or
later. In the second, water first
finishes at 11 and the land ride then
finishes at 14, against 18 for land
first.

**Constraints:** `1 <= n, m <= 5 * 10^4`,
`landStartTime.length ==
landDuration.length == n`,
`waterStartTime.length ==
waterDuration.length == m`, and every
start time and duration is between 1 and
`10^5`. Each arm is `fn
earliest_finish_time(land_start: ref
Vec[i64], land_duration: ref Vec[i64],
water_start: ref Vec[i64],
water_duration: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.earliest_finish_time`; the
brute arm as
`earliest_finish_time_brute`). An empty
category is outside the constraints but
answers 0 in every arm, as the harness
checks.

## Approaches

For a fixed order, the second ride
starts at `max(first finish, its
opening)`, which never improves by
finishing the first ride later, so the
star arm collapses the first category to
its earliest finish -- the minimum
`start + duration` -- and prices every
second ride against that one time, in
both orders. That `O(n + m)` collapse
is what the `5 * 10^4` ceiling demands:
pricing every pair would be 2.5 billion
plans. The Solution arm keeps every
first ride instead and tabulates the
second category: sorted by opening
time, with prefix minima of duration and
suffix minima of `start + duration`, so
a binary search for the rides already
open when a first ride ends splits the
second rides into those starting at the
first finish (best: the prefix minimum
duration) and those still closed (best:
the suffix minimum finish). The brute
arm is the literal definition: all `n *
m` pairs in both orders, each priced by
the `max` formula -- correct at any
size, but 2.5 billion pairs at the
ceiling, so it is only ever run at
harness sizes. The differential checks
all three against an independent oracle
that simulates the tourist minute by
minute, with reachable states
(categories done, ride in progress,
minutes remaining) and a wait-or-board
choice each minute, sharing no
mechanism with any arm; at constraint
scale it checks the star and Solution
arms against closed-form values.
Starts and durations at most `10^5`
bound the answer by 300000, well inside
`i64`.

| file | mechanism |
|---|---|
| `earliest_finish_time.kara` ★ | for each order, collapse the first category to its earliest finish (minimum `start + duration`), then price every second ride as `max(first_end, start) + duration`; answer is the smaller of the two orders; `O(n + m)` time, `O(1)` extra space |
| `earliest_finish_time_solution.kara` | the Solution template's arm: second rides sorted by opening time with prefix-minimum durations and suffix-minimum finishes; each first ride binary-searches the split between already-open and still-closed second rides; `O((n + m) log (n + m))` time, `O(n + m)` space |
| `earliest_finish_time_brute.kara` | literal definition: every land/water pair in both orders priced by the `max` formula, minimum over all `2 * n * m` plans; `O(n * m)` time, `O(1)` extra space; harness sizes only, never constraint scale |
| `differential.kara` | the three arms against an independent oracle (minute-by-minute simulation of the tourist: categories done, ride in progress and minutes remaining as state, wait-or-board each minute -- no earliest-finish collapse, no sorted tables, no pair formula), twenty-six properties in all, plus the structured harness cases (the two ceiling cases against closed-form values), the 125 constructed cases, exhaustive sweeps (81 single-ride-each and 256 two-rides-each cases), and constraint-scale cases at `n = m = 50000` against closed-form values (star and Solution arms only; neither the brute arm nor the oracle is run there) |

Idiomatic probing notes. A `Vec` of
four-tuples of `Vec[i64]` harness cases
iterated by reference with `c.0`..`c.3`
passed straight to the `ref` parameters,
a four-tuple return destructured with
`let (ls, ld, ws, wd)`, `sort_by_key(|p|
(p.0, p.1))` on a `Vec[(i64, i64)]`,
`Vec.filled(m, 0)` tables with indexed
assignment, a backward `while` loop
filling the suffix table,
`Vec.filled(50000, 100000)`
constraint-scale inputs passed straight
to the `ref` parameters, and the
oracle's `Vec[bool]` seen tables with an
explicit reachable-state list were all
probed with `karac check` and runs and
work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the two
examples above (9, 14) plus extras, in
order: a single ride each opening at 1;
a long land ride against a short late
water ride; waiting for a late land
ride; the earliest land finish from the
later-opening ride; exact duplicates; a
dominated late ride in each category; a
late-opening short second ride beating
an early long one, in both orders; the
constraint ceiling in one ride each; the
ceiling rides beside trivial ones; water
first winning by one; both rides opening
at 5; the earliest finish being neither
the earliest start nor the shortest
duration; a near tie between the orders;
three land rides with the middle one
short; and the two empty categories: `9
14 3 12 11 5 8 3 7 7 300000 3 10 7 7 8
7 6 0 0`; a big case folding the
answers of the 125 constructed cases
with `x`, `y` and `z` each in 0..4 (land
starts `[1 + x, 2 + y]`, land durations
`[1 + z, 1 + x]`, water starts `[1 + y,
3 + z]`, water durations `[1 + x, 2 +
z]`) (`big case: checksum 107057852`);
and 1000 random cases from the LCG (seed
`3635`: `n` and `m` each uniform in
1..4, then land starts, land durations,
water starts and water durations, each
uniform in 1..10) (`1000 random cases:
checksum 176000869`). Every checksum
folds an answer as `check = (check * 131
+ got) % 1000000007`.
`earliest_finish_time.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it simulates the tourist minute by
minute, its state being which categories
are done, whether a ride is in progress
(and which category), and how many
minutes remain on it; at each minute an
idle tourist may wait or board any open
ride of a category not yet done, and a
ride in progress counts down, marking
its category done in the minute it
reaches zero, so the first minute at
which both categories are done is the
answer -- no earliest-finish collapse,
no sorted tables or binary search, no
pair formula with a `max`. Reachable
states are kept as an explicit list with
a boolean seen table for deduplication.
Cases are 1000 random cases from the LCG
(seed `3635`, the same generation as the
harness), the 125 constructed cases, the
structured harness cases (the two
ceiling cases against their closed-form
values 300000 and 3, the oracle being a
small-case tool that would simulate
300000 minutes there), exhaustive sweeps
(every single-ride-each case with starts
and durations in 1..3, 81 cases, and
every two-rides-each case whose rides
are drawn from `(1, 1)`, `(1, 3)`, `(3,
1)` and `(3, 3)`, 256 cases), and
constraint-scale cases at `n = m = 50000`
against closed-form values where only
the star and Solution arms run (every
ride at the ceiling answering 300000;
starts 1..50000 with durations 100000
down to 50001 answering 150002; trivial
land rides against ceiling water rides
answering 200000; and land rides lasting
100000 from time 1 against water rides
opening at 100000 and lasting 1
answering 100002), the brute arm's 2.5
billion pairs and the oracle's minute
simulation both being small-case tools
that are not run there.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 9 and 14, on the star arm |
| P6 | bounds: at least 1 plus the shortest duration in each category, at most the latest opening plus the longest duration in each category |
| P7 | swapping the categories changes nothing |
| P8 | reversing the land ride order changes nothing |
| P9 | reversing the water ride order changes nothing |
| P10 | appending a dominated land ride (opening 100, duration 100) changes nothing |
| P11 | appending a dominated water ride changes nothing |
| P12 | appending a duplicate of the first land ride changes nothing |
| P13 | appending a duplicate of the first water ride changes nothing |
| P14 | shifting every opening 3 later adds exactly 3 |
| P15 | lengthening every ride by 1 delays the finish by 1 or 2 |
| P16 | an extra land ride can only help |
| P17 | an extra water ride can only help |
| P18 | doubling every opening and duration doubles the answer |
| P19 | the structured harness cases, all arms against the oracle, except the two ceiling cases against their closed-form values 300000 and 3 |
| P20 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P21 | exhaustive: 81 single-ride-each cases (starts/durations in 1..3) and 256 two-rides-each cases (rides from `(1, 1)`, `(1, 3)`, `(3, 1)`, `(3, 3)`), all three arms against the oracle |
| P22 | constraint scale at `n = m = 50000`: the ceiling, ramp, trivial-vs-ceiling and long-vs-short patterns at their closed-form values 300000, 150002, 200000 and 100002 (star and Solution arms only) |
| P23 | each generated case is in the valid domain: `n, m` in 1..4, matching lengths, values in 1..10 |
| P24 | the star arm is deterministic |
| P25 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P26 | small (at most 5), middle (6..10) and large (above 10) answers all actually occur among the random cases |

All 19,784 checks pass: `1000
cases: checksum 176000869, 19784
checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer as
in the harness.

## Benchmarks

The bench runs the ★ arm on 50 queries,
each at the constraint ceiling of `n = m
= 50000` rides generated in the loop
from the LCG seeded `3635` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across queries. Each query
draws the 50000 land starts, 50000 land
durations, 50000 water starts and 50000
water durations in that order, each
value `1 + draw % 100000`, so starts and
durations spread over the whole
1..100000 constraint range. Generation
is inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + got) %
1000000007`. Every implementation prints
`50 cases: checksum 151220317`; that
sink was verified on the Kara bench
source (`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`, and
the overflow-checks twin), the C mirror
(`cc -O2` and `clang -O3`) and the
Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by `scripts/new-
bench.sh`, builds with `karac build
--release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~0.4-1.1, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 46 ms |
| Rust (`rustc -O`) | 99 ms |
| Rust (`rustc -O`, overflow-checks) | 89 ms |
| C (`clang -O3`) | 40 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 3.97 s |
