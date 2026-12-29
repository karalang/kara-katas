# 3638. Maximum Balanced Shipments

You are given an integer array `weight` of
length `n`, the weights of `n` parcels
arranged in a straight line. A shipment is
a contiguous subarray of parcels, and it
is balanced if the weight of its last
parcel is strictly less than the maximum
weight among all parcels in that shipment.
Select a set of non-overlapping,
contiguous, balanced shipments such that
each parcel appears in at most one
shipment (parcels may remain unshipped),
and return the maximum possible number of
balanced shipments that can be formed. A
single parcel is never a balanced
shipment, since its weight equals the
maximum.

```
weight = [2, 5, 1, 4, 3] -> 2
weight = [4, 4] -> 0
```

In the first example `[2, 5, 1]` is
balanced (last parcel 1, maximum 5) and
`[4, 3]` is balanced (last parcel 3,
maximum 4), and no third shipment fits. In
the second, `[4, 4]` has last parcel equal
to its maximum and single parcels are
never balanced, so the answer is 0.

**Constraints:** `2 <= n <= 100000` and `1
<= weight[i] <= 1000000000`. Each arm is
`fn max_balanced_shipments(weight: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.max_balanced_shipments`; the
brute arm as
`max_balanced_shipments_brute`). Empty and
singleton arrays are outside the
constraints but answer 0 in every arm, as
the harness checks.

## Approaches

Cut as early as possible: the star arm
keeps the maximum of the current open
segment and closes a balanced shipment at
the first parcel lighter than that
maximum, then starts a fresh segment.
Closing at the earliest possible end can
never hurt -- any balanced shipment in an
optimal set could be swapped for this
earliest-ending one, leaving a suffix at
least as long for the remaining shipments
-- and a segment that never drops below
its maximum forms no shipment, so the
greedy count is optimal. The Solution arm
commits to no cut and tabulates instead:
for a shipment ending at `i`, the nearest
previous index `prev` with `weight[prev] >
weight[i]`, found with a monotonic stack,
gives the latest possible start of a
balanced shipment ending at `i`, so the
best total ending at `i` is 1 plus the
best total over the prefix before `prev`,
and `best[i]` is the better of that and
`best[i - 1]`. The brute arm is the
literal definition: `best[end]` over the
first `end` parcels, trying every start
and scanning the subarray maximum
literally, which is cubic and so does not
run at the `n = 100000` ceiling. The
differential checks all three against an
independent oracle based on adjacent
descents: a balanced shipment contains an
adjacent descent, and any adjacent descent
is itself a balanced two-parcel shipment,
so the optimum is the maximum number of
non-overlapping adjacent descent pairs,
which the oracle tabulates directly.

| file | mechanism |
|---|---|
| `max_balanced_shipments.kara` ★ | greedy earliest cut: track the running maximum of the open segment as an `Option[i64]`, close a shipment at the first parcel below it and reset; `O(n)` time, `O(1)` extra space |
| `max_balanced_shipments_solution.kara` | the Solution template's arm: previous-greater-element DP with a monotonic stack of indices -- best total ending at `i` is 1 plus the best prefix total before the nearest previous heavier parcel, or `best[i - 1]`; `O(n)` time, `O(n)` space |
| `max_balanced_shipments_brute.kara` | literal definition: `best[end]` over prefixes, every start tried with the subarray maximum scanned element by element; `O(n^3)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (maximum matching of non-overlapping adjacent descent pairs -- no running maximum, no previous-greater stack, no subarray enumeration), twenty-eight properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (81 length-4 and 243 length-5 arrays over 1..3), constraint-scale cases at `n = 100000` against closed-form answers (star and Solution arms; the cubic brute arm at `n = 60`) |

Idiomatic probing notes. Iterating the
`ref Vec[i64]` by reference with
dereferenced elements, an `Option[i64]`
running maximum matched with a guard and
reset to `None` at each cut, `i64.max`, a
`Vec[i64]` monotonic stack with
`is_empty`, last-element indexing and
`pop` discarding its result, `Vec[i64]`
tables from `Vec.filled` with indexed
assignment, nested index loops for the
literal maximum scan, a `Vec` of
`Vec[i64]` harness cases iterated by
reference, and the oracle's descent-pair
table were all probed with `karac check`
and runs and work as written. One form
needed the compiler's suggested
conversion: passing a slice `weight[1..n]`
straight to a `ref Vec[i64]` parameter is
rejected with `error[E0200]: expected 'ref
Vec[i64]', found 'Slice[i64]': `.to_vec()`
copies the elements into a `Vec`; a
`Slice[i64]` parameter would take both`,
and `weight[1..n].to_vec()` works as
written -- the intended slice/Vec
distinction with a helpful diagnostic, not
a gap (classification: none).

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (2, 0) plus extras, in
order: the shortest balanced pair; an
increasing pair and an equal pair; a
falling triple, where only one shipment
fits despite two descents sharing the
middle parcel; a falling quad; a rising
quad; two shipments with a spare parcel;
one shipment using a peak in the middle; a
peak then a fall long enough for a second
shipment; a heavy first parcel then only
rises; the constraint extremes 1 and
1000000000 alternating; all equal;
descents separated by rises; a flat step
inside the second shipment; a heavy
parcel, a light pair and a second peak;
rises with a flat step and no descent; and
the empty and singleton arrays: `2 0 1 0 0
1 2 0 2 1 2 1 2 0 2 2 2 2 0 0 0`; a big
case folding the 125 constructed cases
with `x`, `y` and `z` each in 0..4
(`weight = [1 + x, 1 + y, 1 + z, 1 + x, 1
+ y]`, 5 answering 0, 70 answering 1 and
50 answering 2) (`big case: checksum
685084240`); and 1000 random cases from
the LCG (seed `3638`: each case first
draws a kind and a length uniform in 2..9;
kind 0 draws values uniform in 1..5, while
kind 1 draws a start uniform in 1..3 and
steps uniform in 0..2, so it is
nondecreasing and answers 0; answers 0, 1,
2, 3 and 4 occur 544, 204, 168, 75 and 9
times) (`1000 random cases: checksum
153140311`). Every checksum folds an
answer as `check = (check * 131 + answer)
% 1000000007`. `max_balanced_shipments.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm: a
balanced shipment contains an adjacent
descent, because the values must step down
somewhere from a parcel heavier than the
last one to that last parcel, and any
adjacent descent is itself a balanced two-
parcel shipment, so the optimum equals the
maximum number of non-overlapping adjacent
descent pairs. The oracle tabulates that
matching -- `dp[i]` over the first `i`
parcels, either skipping parcel `i - 1` or
taking the descent pair ending there --
with no running maximum, no previous-
greater stack and no enumeration of
subarrays or their maxima. Cases are 1000
random cases from the LCG (seed `3638`,
the same generation as the harness), the
125 constructed cases, the structured
harness cases, exhaustive sweeps (every
length-4 array over 1..3, 81 cases, and
every length-5 array over 1..3, 243
cases), and constraint-scale cases at `n =
100000` against closed-form answers for
the star and Solution arms (strictly
decreasing answering 50000, strictly
increasing and all-equal answering 0,
alternating 2, 1 answering 50000,
alternating 1, 2 answering 49999, and
blocks of `[3, 1, 2]` answering 33333),
with the cubic brute arm checked at `n =
60` instead (decreasing 30, increasing and
all-equal 0).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 2 and 0, on the star arm |
| P6 | the answer is at most `n / 2`, since shipments are disjoint and use at least two parcels |
| P7 | shifting every weight by 7 changes nothing |
| P8 | scaling every weight by 3 changes nothing |
| P9 | the answer is 0 exactly when the array is nondecreasing |
| P10 | a positive answer needs an adjacent descent somewhere |
| P11 | appending a duplicate of the last parcel adds at most one shipment and removes none |
| P12 | prepending a duplicate of the first parcel adds at most one shipment and removes none |
| P13 | appending a far heavier parcel (1000) changes nothing |
| P14 | prepending 0, lighter than every generated weight, changes nothing |
| P15 | appending 0 adds at most one shipment and removes none |
| P16 | prepending a far heavier parcel (1000) adds at most one shipment and removes none |
| P17 | dropping the first parcel loses at most one shipment |
| P18 | dropping the last parcel loses at most one shipment |
| P19 | splitting at the middle: the halves' optima sum to at most the whole optimum, which exceeds the sum by at most 1 (one shipment can cross the split) |
| P20 | cubing every weight changes nothing |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P23 | exhaustive: 81 length-4 arrays and 243 length-5 arrays over 1..3, all three arms against the oracle |
| P24 | constraint scale at `n = 100000`: decreasing 50000, increasing 0, all-equal 0, alternating 2, 1 answering 50000, alternating 1, 2 answering 49999, blocks of `[3, 1, 2]` answering 33333 (star and Solution arms); brute arm at `n = 60`: decreasing 30, increasing and all-equal 0 |
| P25 | each generated case is in the valid domain: length 2..9, values in 1..20 |
| P26 | the star arm is deterministic |
| P27 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P28 | zero, positive and at-least-two answers all actually occur among the random cases |

All 21,779 checks pass: `1000 cases:
checksum 153140311, 21779 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 100 queries,
each at the constraint ceiling of `n =
100000` generated in the loop from the LCG
seeded `3638` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across
queries. Each parcel weight is `1 + draw %
1000000`, uniform in 1..1000000, inside
the constraint range, so shipments close
every few parcels and each query's answer
is in the tens of thousands (3679104
shipments in total across the 100
queries). Generation is inside the timed
region for every implementation. The sink
folds every answer as `check = (check *
131 + answer) % 1000000007`. Every
implementation prints `100 cases: checksum
85649651`; that sink was verified on the
Kara bench source (`karac check` and
`karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O2` and
`clang -O3`) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.0-3.1, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 82 ms |
| Rust (`rustc -O`) | 44 ms |
| Rust (`rustc -O`, overflow-checks) | 81 ms |
| C (`clang -O3`) | 63 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.01 s |
