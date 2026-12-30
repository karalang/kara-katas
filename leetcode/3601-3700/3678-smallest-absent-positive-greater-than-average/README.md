# 3678. Smallest Absent Positive Greater Than Average


Return the smallest positive integer that does
not occur in the integer array `nums` and is
strictly greater than the average of `nums`.

```
nums = [3, 5] -> 6
nums = [-1, 1, 2] -> 3
nums = [4, -1] -> 2
```

In the first example the average is 4, and 5
occurs, so the answer steps past it to 6. In the
second the average is 2/3 and both 1 and 2
occur, so the answer is 3. In the third the
average is 1.5, 1 is absent but not greater than
it, and 2 is absent and greater.

The constraints are `1 <= nums.length <= 100`
and `-100 <= nums[i] <= 100`. Each arm is `fn
smallest_absent_positive(nums: ref Vec[i64]) ->
i64` (the solution arm as
`Solution.smallest_absent_positive`; the brute
arm as `smallest_absent_positive_brute`). The
arms rely on `nums` being non-empty, as the
constraints give, for the average.

The whole problem is where the search may start.
No positive integer at or below the average can
qualify, and the first integer strictly above
the average is `floor(average) + 1`, so the
answer is the first absent integer at or above
`max(1, floor(sum / n) + 1)`. Two traps sit in
that sentence. The inequality is strict: an
absent integer equal to the average does not
qualify, as `[1, 3]` shows -- 2 is absent but
only equal to the average 2, so the answer is 4.
And the floor is a floor, not a truncation: for
a negative sum that `n` does not divide,
truncating division rounds toward zero, one too
high, and starting there could skip the true
answer sitting at the floored start. The answer
is also bounded: the average is at most 100 and
101 is absent under the value ceiling, so the
answer never exceeds 101.

## Approaches


The star arm collects the values into a `Set`,
sums them, and scans upward from `max(1,
floor(sum / n) + 1)`, stepping while the
candidate is in the set. The Solution arm sorts
instead: one pass over the sorted copy collects
the distinct values, a binary search finds the
first distinct value at or above the same
starting candidate, and a short scan steps
candidate and index together while they match.
The brute arm is the statement literally: every
candidate from 1 upward, greater-than-average
tested as `candidate * n > sum` with no division
at all, absence by a linear scan. The
differential checks all three against an
independent oracle that sorts, keeps the unique
values, and walks from 1 with the fraction
comparison and binary-search absence.

| file | mechanism |
|---|---|
| `smallest_absent_positive.kara` ★ | Set membership scan from `max(1, floor(avg) + 1)`, stepping while the candidate is present; `O(n)` expected time, `O(n)` space |
| `smallest_absent_positive_solution.kara` | the Solution template's arm: sort, collect distinct values, binary-search the lower bound of the starting candidate, then scan candidate and index together; `O(n log n)` time, `O(n)` space |
| `smallest_absent_positive_brute.kara` | literal definition: candidate from 1 upward, absent by linear scan and `candidate * n > sum`; `O(n)` work per candidate, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (sorted unique values, candidate from 1, fraction comparison `candidate * n > sum`, absence by binary search -- no Set, no floored starting point, no linear absence scan), twenty-four properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. Floor division for a
negative sum was probed directly:
`(-3).div_euclid(2)` is -2, where truncating
`(-3) / 2` is -1, and `(-4).div_euclid(2)` is
-2, so `sum.div_euclid(nums.len())` floors with
the positive divisor `n` and is the spelling
both the star and Solution arms use; no manual
adjustment was needed in Kara (the C and Go
bench mirrors adjust by hand, since their
division truncates). `Set.new()` with `insert`
as a statement and `contains(candidate)`,
`1.max(...)` for the clamped start,
`nums.sorted()` for the sorted copy,
`distinct[distinct.len() - 1]` for the last
distinct value, and the hand-written lower-bound
and binary-search loops over `lo`/`hi`/`mid`
were all probed with `karac check` and runs and
work as written. The brute and oracle loops are
written `while not found` with an explicit flag
rather than `while true`. No gaps
(classification: none).

All three arms print the same 3 lines. The first
line is the three examples plus extras, space-
separated: the examples `[3, 5]`, `[-1, 1, 2]`
and `[4, -1]`; a lone 1; a lone 2, where 1 is
absent but not greater than the average; a lone
0 and a lone -100; a lone 100, answering 101
past the value ceiling; `[1, 2]` and `[1, 2,
3]`; `[2, 3]`; `[5, 5, 5]` and `[1, 1, 1]`;
`[10, -10]` at average 0; `[6, 1, 2, 3, 4, 5]`,
every positive up to 6 present; `[100, 100]` and
`[-100, 100]` at the value bounds; `[1, 3]`,
where 2 is absent but only equal to the average;
`[1, 2, 4]`; and `[-3, 0]` below a negative
average: `6 3 2 2 3 1 1 101 3 4 4 6 2 1 7 101 1
4 3 1`; a big case of 200 deterministic cases,
case `t` of length `1 + t % 100` (reaching the
length ceiling) with element `i` equal to `-50 +
(37 * i + 11 * t) % 151`, so values span
-50..100 (`big case: checksum 318957440`); and
1000 random cases from the LCG (seed `3678`:
length uniform in `1..12`, each value uniform in
`-5..12` -- 110 cases answer 1, 890 answer more,
82 have a negative average and 918 do not, 95
are singletons, 795 contain a negative value, 40
are all non-positive, and in 341 the starting
candidate itself is present and must be stepped
over) (`1000 random cases: checksum 969706750`).
Every checksum folds each answer as `check =
(check * 131 + ans) % 1000000007`.
`smallest_absent_positive.py` mirrors the ★ arm
and its output is byte-identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no starting-point machinery with the star
or Solution arms and no literal scan with the
brute arm: it sorts the values, keeps the unique
ones, then walks the candidate upward from 1,
testing greater-than-average as a fraction
comparison `candidate * n > sum` (no division,
floored or otherwise) and absence by binary
search in the sorted unique list. Cases are 1000
random cases from the LCG (seed `3678`, the same
generation as the harness), the 200
deterministic big cases, the structured harness
cases, and degenerate and boundary inputs (the
value bounds alone and repeated, a zero average
at the bounds, and the strict-equality trap `[1,
3]` beside `[2, 2]`). The checksum folds each
oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples |
| P6 | the answer is positive and strictly greater than the average (`ans * n > sum`) |
| P7 | the answer is absent from `nums` |
| P8 | minimality: every smaller positive candidate is present or does not beat the average |
| P9 | the answer sits at or above `max(1, floor(avg) + 1)` and at most `n` steps above it |
| P10 | reversing the array leaves the answer unchanged |
| P11 | sorting the array leaves the answer unchanged |
| P12 | rotating the array leaves the answer unchanged |
| P13 | duplicating every element leaves the answer unchanged (same average, same present set) |
| P14 | concatenating the array with itself leaves the answer unchanged |
| P15 | an all-non-positive array answers 1 |
| P16 | when 1 is absent and the average is below 1, the answer is 1 |
| P17 | in the random domain the answer is at most 13 |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain (`1 <= n <= 12`, values in `-5..12`) |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate and boundary inputs, all arms against the oracle |
| P22 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | answers of 1 and above 1, negative and non-negative averages, singletons, cases containing a negative value, all-non-positive cases and blocked starts all actually occur among the random cases (110, 890, 82, 918, 95, 795, 40 and 341) |

All 18,704 checks pass: `1000 cases: checksum
969706750, 18704 checks over 3 arms: 0
failures`. The checksum folds each oracle answer
as in the harness.

## Benchmarks


The bench runs the ★ arm on 20000 cases
generated in the loop. Each case is 100 elements
-- the length ceiling -- with values in
`-100..100`, the full value range, drawn one per
element from the LCG seeded `3678` (`state =
(state * 1103515245 + 12345) % 2147483648`,
value `-100 + (state / 65536) % 201`). Each case
runs the full star arm: the Set build, the sum,
and the membership scan from `max(1, floor(avg)
+ 1)`. Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + ans) %
1000000007`. Every implementation prints `20000
cases: checksum 330144100`; that sink was
verified on the Kara bench source (`karac check`
and `karac __mir-run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the C mirror
(`clang -O3`, with the input in a flat static
array and the set in a flat open-addressing hash
table where the other mirrors allocate a vector
and a hash set per case) and the Python mirror.
The Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.9-2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 128 ms |
| Rust (`rustc -O`) | 115 ms |
| Rust (`rustc -O`, overflow-checks) | 153 ms |
| C (`clang -O3`) | 190 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.20 s |
