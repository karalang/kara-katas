# 3634. Minimum Removals to
Balance Array

You are given an integer array `nums`
and an integer `k`. An array is balanced
if the maximum element is at most `k`
times the minimum element. You may
remove any number of elements from
`nums` without making it empty. Return
the minimum number of elements to remove
so that the remaining array is balanced.

```
nums = [2, 1, 5], k = 2 -> 1
nums = [1, 6, 2, 9], k = 3 -> 2
nums = [4, 6], k = 2 -> 0
```

In the first example, removing 5 leaves
[2, 1], whose maximum 2 is at most 2 *
1. In the second, keeping [6, 2] (or [1,
2], or [6, 9]) removes two elements, and
no three elements are balanced at k = 3.
In the third, 6 is already at most 2 *
4, so nothing is removed.

**Constraints:** `1 <= nums.length <=
100000`, `1 <= nums[i] <= 1000000000`,
and `1 <= k <= 100000`. Each arm is `fn
min_removal(nums: ref Vec[i64], k: i64)
-> i64` (the solution arm as
`Solution.min_removal`; the brute arm as
`min_removal_brute`). An empty array is
outside the constraints but answers 0 in
every arm, as the harness checks.

## Approaches

Sorting turns every balanced kept set
into a contiguous window: if a kept set
has minimum m and maximum at most k * m,
every element between them in sorted
order can also be kept, so some widest
window is an optimal kept set and the
answer is n minus its width. The star
arm finds those windows with two
pointers: as the left edge i advances, k
* sorted[i] never shrinks, so the right
edge j only moves forward and one pass
prices every i. The Solution arm prices
each left edge independently instead,
binary- searching the tail sorted[i..]
with partition_point for the first
element above k * sorted[i]. The brute
arm never sorts: it anchors at each
element in turn and counts everything in
[nums[i], k * nums[i]] that could
coexist with it as the minimum, which is
quadratic and so runs at scale only in
miniature. The differential checks all
three against an independent oracle that
enumerates every non-empty subset by
bitmask and tests that subset's own
minimum and maximum, sharing no
mechanism with any arm. The product k *
nums[i] reaches at most 100000 *
1000000000 = 10^14, well inside i64.

| file | mechanism |
|---|---|
| `min_removal.kara` ★ | clone and sort, then two pointers: the right edge only advances while `sorted[j] <= k * sorted[i]`, so each left edge's widest window is priced in one pass; answer is `n` minus the widest width; `O(n log n)` time, `O(n)` space |
| `min_removal_solution.kara` | the Solution template's arm: clone and sort, then for each `i` a `partition_point` binary search on the tail `sorted[i..]` finds the first element above `k * sorted[i]`; `O(n log n)` time, `O(n)` space |
| `min_removal_brute.kara` | literal anchor counting, no sorting: for each `i`, count the elements in `[nums[i], k * nums[i]]`; answer is `n` minus the largest count; `O(n^2)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (every non-empty subset enumerated by bitmask, its own minimum, maximum and size computed directly -- no sorting, no windows, no anchor counting), twenty-six properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (165 small arrays at `k = 1, 2, 3`), and constraint-scale cases at `n = 100000` against closed-form values (star and Solution arms; the brute arm at `n = 2000`, the oracle not run there) |

Idiomatic probing notes. `nums.clone()`
followed by `sorted.sort()` on a
`Vec[i64]`, the slice `sorted[i..]` with
`partition_point(|v| *v <= k *
sorted[i])` whose closure captures k,
sorted and i, a `Vec` of `(Vec[i64],
i64)` harness cases iterated by
reference with `c.0` and `c.1` passed
straight to the parameters, a pair
return destructured with `let (nums,
k)`, `Vec.filled(100000, 7)`
constraint-scale input passed straight
to the `ref` parameter, and the oracle's
bitmask subset enumeration with `(mask /
bit) % 2` membership tests were all
probed with `karac check` and runs and
work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (1, 2, 0) plus
extras, in order: a single element; two
distinct elements at k = 1; exact
duplicates at k = 1; a doubling ladder
at k = 2, at the exact boundary k = 8,
and just inside it at k = 7; the ladder
shuffled; the value ceiling against 1 at
the k ceiling; the exact ceiling product
100000 * 10000 = 1000000000; two ceiling
values at k = 1; a tripling ladder at k
= 3 and k = 9; a case where three
different windows tie for best; two
separated triples where the upper triple
wins; k = 1 with all values distinct; a
majority value at k = 1; and the empty
array: `1 2 0 0 1 0 2 0 1 2 1 0 0 3 2 2
3 2 1 0`; a big case folding the answers
of the 125 constructed cases with x, y
and z each in 0..4 (nums [1 + x, 2 + 2 *
y, 3 + 3 * z, 5 + x + y], k = 1 + z)
(`big case: checksum 781627692`); and
1000 random cases from the LCG (seed
`3634`: n uniform in 1..8, then k
uniform in 1..5, then n values each
uniform in 1..20) (`1000 random cases:
checksum 931532276`). Every checksum
folds an answer as `check = (check * 131
+ got) % 1000000007`. `min_removal.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it enumerates every non-empty
subset of the array by bitmask, computes
that subset's own minimum, maximum and
size directly from its members, and
keeps the largest subset whose maximum
is at most k times its minimum, so the
answer is n minus that size -- no
sorting, no sliding or binary-searched
windows, no anchor counting. Cases are
1000 random cases from the LCG (seed
`3634`, the same generation as the
harness), the 125 constructed cases, the
structured harness cases, exhaustive
sweeps (every array of length 1 to 3
over values 1..3 and every length-4
array over values 1..2, each at k = 1,
2, 3, 165 cases in all), and
constraint-scale cases at n = 100000
against closed-form values where the
star and Solution arms run (all values 7
at k = 1 answering 0; the ramp 1..100000
at k = 1 answering 99999; half 1s and
half 1000000000s at k = 100000 answering
50000), the brute arm being checked on
the 2000-element ramp at k = 2 answering
999 and the oracle's subset enumeration
being a small-case tool that is not run
there.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, 1, 2 and 0, on the star arm |
| P6 | bounds: removals lie between 0 and `n - 1` |
| P7 | nothing is removed exactly when the whole array is already balanced (`max <= k * min`) |
| P8 | reversing the array changes nothing |
| P9 | sorting ascending changes nothing |
| P10 | sorting descending changes nothing |
| P11 | scaling every value by 3 changes nothing |
| P12 | doubling every element (each value twice) doubles the removals |
| P13 | appending a duplicate of the first element leaves removals unchanged or raises them by 1 |
| P14 | appending 1000000, which nothing here can balance with, raises removals by exactly 1 |
| P15 | dropping the last element lowers removals by at most 1 and never raises them |
| P16 | a larger `k` (`k + 2`) can only help |
| P17 | at the `k` ceiling 100000 nothing is removed |
| P18 | at `k = 1` removals are `n` minus the largest frequency |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P21 | exhaustive: every length 1..3 array over values 1..3 and every length-4 array over values 1..2, each at `k = 1, 2, 3` (165 cases), all three arms against the oracle |
| P22 | constraint scale at `n = 100000`: all-equal, ramp and half-and-half patterns at their closed-form values 0, 99999 and 50000 (star and Solution arms), plus the brute arm on the 2000-element ramp at `k = 2` answering 999 |
| P23 | each generated case is in the valid domain: `n` in 1..8, `k` in 1..5, values in 1..20 |
| P24 | the star arm is deterministic |
| P25 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P26 | zero, middle (1..2) and large (above 2) answers all actually occur among the random cases |

All 19,943 checks pass: `1000 cases:
checksum 931532276, 19943 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 10 queries,
each at the constraint ceiling of n =
100000 values generated in the loop from
the LCG seeded `3634` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across
queries. Each query draws k = 1 + draw %
10 first, then the 100000 values, each
from two draws as 1 + (hi * 32768 + lo)
% 1000000000, so values spread over the
whole 1..1000000000 constraint range.
Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 +
got) % 1000000007`. Every implementation
prints `10 cases: checksum 133762231`;
that sink was verified on the Kara bench
source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the
C mirror (`cc -O2` and `clang -O3`) and
the Python mirror. The Kara bench binary
is built and measured by the coordinator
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
| Kara (`karac build --release`, seq) | 35 ms |
| Rust (`rustc -O`) | 55 ms |
| Rust (`rustc -O`, overflow-checks) | 56 ms |
| C (`clang -O3`) | 207 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.22 s |
