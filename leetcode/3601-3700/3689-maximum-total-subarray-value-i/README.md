# 3689. Maximum Total Subarray Value I

You are given an integer array `nums` of
length `n` and an integer `k`. Choose
exactly `k` non-empty subarrays of `nums`;
subarrays may overlap, and the same
subarray may be chosen more than once. A
subarray's value is its maximum minus its
minimum. Return the maximum possible total
value of the chosen subarrays.

```
nums = [1, 3, 2], k = 2 -> 4
nums = [4, 2, 5, 1], k = 3 -> 12
```

In the first example the best subarray is
`[1, 3]`, of value `3 - 1 = 2`, chosen
twice for a total of 4. In the second the
whole array has value `5 - 1 = 4`, chosen
three times for a total of 12.

This is a public (Medium) problem; the
statement, examples and constraints here
follow the LeetCode problem. The
constraints are `1 <= n <= 5 * 10^4`,
`0 <= nums[i] <= 10^9` and `1 <= k <=
10^5`. Each arm is `fn max_total_value_i(
nums: ref Vec[i64], k: i64) -> i64` (the
solution arm as
`Solution.max_total_value_i`; the brute arm
as `max_total_value_i_brute`). The arms
also answer the empty array, outside the
constraints, with 0.

The overlap and repeat permission is the
whole problem. Every subarray's maximum is
at most the global maximum and its minimum
at least the global minimum, so no
subarray is worth more than the global
spread `max - min`. The subarray spanning
an occurrence of the minimum and an
occurrence of the maximum attains that
spread, and it may be chosen all `k`
times, so the answer is exactly `k * (max
- min)` -- no DP over picks is needed,
where the no-repeat variant would need
one. The largest answer the constraints
allow is `10^5 * 10^9 = 10^14`, comfortably
inside `i64`.

## Approaches

The star arm is the definition as two
iterator reductions:
`nums.iter().cloned().max().unwrap_or(0)`
and the same with `.min()`, subtracted and
multiplied by `k`; the `unwrap_or(0)`
answers the empty array with 0. The
Solution arm finds the extremes in one
explicit pass, `lo` and `hi` starting at
`nums[0]` and tightening on every element.
The brute arm assumes no closed form: it
enumerates every subarray by start and
extending end, tracking the running
minimum and maximum, keeps the best single
value, and multiplies by `k` since that
subarray may be repeated. The differential
checks all three against an independent
oracle that sorts a clone of the array and
reads the extremes off the two ends.

| file | mechanism |
|---|---|
| `max_total_value_i.kara` ★ | `k * (nums.iter().cloned().max().unwrap_or(0) - nums.iter().cloned().min().unwrap_or(0))`; `O(n)` time, `O(1)` extra space |
| `max_total_value_i_solution.kara` | the Solution template's arm: one explicit loop tightening `lo`/`hi` from `nums[0]`, then `k * (hi - lo)`; `O(n)` time, `O(1)` extra space |
| `max_total_value_i_brute.kara` | literal enumeration of every subarray (start, then extending end with running lo/hi), best single value times `k`; `O(n^2)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (clone, sort, extremes off the ends -- no iterator reductions, no lo/hi loop, no subarray enumeration), twenty-six properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`nums.iter().cloned().min()` and `.max()`,
each an `Option[i64]` finished with
`.unwrap_or(0)`, in the star arm, the plain
`nums.iter()` scan tightening `lo`/`hi` in
the Solution arm, the nested index loops
with running lo/hi in the brute arm, and
`nums.clone()` with `sorted.sort()`,
`nums.iter()` helpers and `not all_equal(
nums)` in the differential were all probed
with `karac check` and runs and work as
written. The Rust-style spelling
`.copied()` on the iterator is error
E0236, "no method 'copied' on type
'VecIter[i64]'", and the diagnostic itself
names `.cloned()` as the spelling for
`Copy` items, so that is deliberate naming
rather than a gap (classification: none;
no gaps).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
separated by ` | `: the examples `[1, 3,
2]` with `k = 2` and `[4, 2, 5, 1]` with
`k = 3`; the empty array with `k = 5`; a
lone 7 at the `k = 100000` ceiling; a lone
0 with `k = 1`; the value ceilings 0 and
1000000000 at `k = 100000`, answering the
largest total the constraints allow; three
5s with `k = 10`; `[3, 1]` and `[1, 3]`
with `k = 1`; `[10, 0, 10, 0]` with
`k = 4`; `[2, 9, 4, 9, 2]` with `k = 7`;
`[1000000000, 0]` with `k = 2`; `[6, 6, 1,
6]` with `k = 3`; `[0, 0, 1]` at
`k = 100000`; `[8, 3, 8, 3, 5]` with
`k = 6`; sorted `[1, 2, 3, 4, 5]` and
reversed `[5, 4, 3, 2, 1]`, both `k = 5`;
and `[42, 42]` with `k = 99999`: `4 | 12 |
0 | 0 | 0 | 100000000000000 | 0 | 2 | 2 |
40 | 49 | 2000000000 | 15 | 100000 | 30 |
20 | 20 | 0`; a big case of 200
deterministic cases, case `t` of length
`1 + t % 200` with element `i` equal to
`(2654435761 * (200 * t + i + 1)) %
1000000001`, spanning the full
`0..1000000000` constraint range, and
`k = 1 + (7919 * t) % 100000`, reaching
99820 (`big case: checksum 235959875`);
and 1000 random cases from the LCG (seed
`3689`: length uniform in `1..20`, each
element uniform in `0..20`, then `k`
uniform in `1..10`, so 60 cases are
singletons, 61 have spread 0, 365 contain
a 0, 707 contain a duplicate, 112 have
`k = 1`, and 167 have `k >= 9`) (`1000
random cases: checksum 707225669`). Every
checksum folds each answer `x` as `check =
(check * 131 + x) % 1000000007`.
`max_total_value_i.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it clones the array, sorts the clone, and
reads the extremes off the two ends,
answering `k * (sorted[last] - sorted[0])`
-- so no iterator min/max reductions as in
the star arm, no explicit lo/hi loop as in
the Solution arm, and no subarray
enumeration as in the brute arm. Cases are
1000 random cases from the LCG (seed
`3689`, the same generation as the
harness), the 200 deterministic big cases,
the structured harness cases, and
degenerate and out-of-constraint inputs
(the empty array, negative values, a
spread past the `10^9` ceiling, and
`k = 0`). The checksum folds each oracle
answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the answer is non-negative |
| P7 | the answer is a multiple of `k` |
| P8 | the per-pick value `ans / k` is the largest pairwise difference, so some pair witnesses the spread |
| P9 | the answer is at most `20 * k` (random values lie in `0..20`) |
| P10 | reversing the input changes nothing |
| P11 | appending a duplicate of an existing element changes nothing |
| P12 | appending a new maximum 7 above the old one grows the answer by `7 * k` |
| P13 | appending a new minimum 3 below the old one grows the answer by `3 * k` |
| P14 | scaling every value by 3 scales the answer by 3 |
| P15 | shifting every value by the same constant changes nothing |
| P16 | the answer is linear in `k`: doubling `k` doubles it, and `k = 1` gives the bare spread |
| P17 | duplicating the whole input changes nothing |
| P18 | the answer is 0 exactly when every element is equal |
| P19 | the per-pick value is at least the largest adjacent difference (every adjacent pair is a subarray) |
| P20 | the star arm is deterministic |
| P21 | each generated case is in the valid domain |
| P22 | the structured harness cases, all arms against the oracle |
| P23 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P24 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P25 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P26 | singleton, zero-spread, contains-0, duplicate, `k = 1` and `k >= 9` inputs all actually occur among the random cases (60, 61, 365, 707, 112 and 167) |

All 21,695 checks pass: `1000 cases:
checksum 707225669, 21695 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 500 cases
generated in the loop. The LCG seeded
`3689` (`state = (state * 1103515245 +
12345) % 2147483648`) continues across
cases, and each case is 5000 elements, each
element `state % 1000000001` after one LCG
step, so values span `0..1000000000`; one
further LCG step gives `k = 1 + state %
100000`, spanning `1..100000`. Each case
answers `k * (max - min)` (two iterator
reductions in the Kara, Rust and Python
mirrors, an explicit lo/hi loop in the C
and Go mirrors); generation is inside the
timed region for every implementation. The
sink folds every answer `x` as `check =
(check * 131 + x) % 1000000007`. Every
implementation prints `500 cases: checksum
141955495`; that sink was verified on the
Kara bench source (`karac check` and
`karac __mir-run`), the Rust mirror (`rustc
-O`, with and without overflow checks,
iterator min/max), the C mirror (`clang
-O3`, explicit loop over a stack array) and
the Python mirror. The Kara bench binary
is built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.5, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 13 ms |
| Rust (`rustc -O`) | 18 ms |
| Rust (`rustc -O`, overflow-checks) | 22 ms |
| C (`clang -O3`) | 14 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.89 s |
