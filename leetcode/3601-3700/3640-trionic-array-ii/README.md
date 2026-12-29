# 3640. Trionic Array II

Given an integer array `nums` of
length `n`, a trionic subarray is a
contiguous subarray `nums[l...r]`
(with `0 <= l < r < n`) for which
there exist indices `l < p < q < r`
such that `nums[l...p]` is strictly
increasing, `nums[p...q]` is strictly
decreasing, and `nums[q...r]` is
strictly increasing. Return the
maximum sum of any trionic subarray in
`nums`. The three segments share the
turning points `p` (the peak) and `q`
(the valley), and each segment
contains at least one step, so a
trionic subarray has at least four
elements and no flat step anywhere
inside it.

```
nums = [0,-2,-1,-3,0,2,-1] -> -4
nums = [1,4,2,7] -> 14
```

In the first example `l = 1`, `p = 2`,
`q = 3` and `r = 5` work: `[-2, -1]`
strictly rises, `[-1, -3]` strictly
falls and `[-3, 0, 2]` strictly rises,
for a sum of `-4`, and no trionic
subarray does better -- every
candidate is dragged down by the
negative valley it must cross. In the
second the whole array is the only
candidate: `[1, 4]` rises, `[4, 2]`
falls and `[2, 7]` rises, summing to
`14`.
**Constraints:** `4 <= n <= 100000`
and `-1000000000 <= nums[i] <=
1000000000`, and it is guaranteed that
at least one trionic subarray exists.
Each arm is `fn max_sum_trionic(nums:
ref Vec[i64]) -> i64` (the solution
arm as `Solution.max_sum_trionic`; the
brute arm as `max_sum_trionic_brute`).
Sums reach about `10^14` in magnitude,
so the answer needs `i64`. Outside the
guarantee -- no trionic subarray, or
fewer than 4 elements -- every arm
answers the sentinel
`-400000000000000`, below any
attainable sum, as the harness checks.

## Approaches

The star arm is a phase DP in one
pass: it keeps the best sum of a
subarray ending at the previous
element in each phase -- `up1` for a
strictly increasing run, `down` for
increase-then-decrease, and `up2` for
a complete trionic subarray -- each
with a flag saying whether that phase
is reachable ending there. A rising
step starts or extends `up1` and
completes or extends `up2`, a falling
step starts or extends `down`, and a
flat step kills every phase; the
answer is the best `up2` seen
anywhere, since a complete subarray
may end before the array does. The
Solution arm tabulates the two rising
ends instead: `left[p]` is the best
strictly increasing subarray ending at
the peak `p`, `right[q]` the best
strictly increasing subarray starting
at the valley `q`, and with prefix
sums a peak/valley pair in one falling
run prices as `left[p]` plus the
falling interior plus `right[q]`,
which a scan of each maximal falling
run keeping the best `left[p] - pref[p
+ 1]` answers for every valley at
once. The brute arm is the literal
definition: every quadruple `l < p < q
< r` with all three segments checked
step by step and the sum accumulated
element by element -- `O(n^5)` as
written, so it runs only on the small
cases, not at the `n = 100000`
ceiling. The differential checks all
three against an independent oracle
that enumerates peak/valley pairs and
scans the rising runs on both sides
for their best partial sums, sharing
no mechanism with any arm.

| file | mechanism |
|---|---|
| `max_sum_trionic.kara` ★ | one-pass phase DP: best ending-here sums for the increasing, increase-then-decrease and complete phases, each with a reachable flag; rising steps start/extend `up1` and complete/extend `up2`, falling steps start/extend `down`, flat steps kill all phases; `O(n)` time, `O(1)` extra space |
| `max_sum_trionic_solution.kara` | the Solution template's arm: `left`/`right` best-rising-end tables plus prefix sums, scanning each maximal falling run with a running best of `left[p] - pref[p + 1]` to price every valley; `O(n)` time, `O(n)` space |
| `max_sum_trionic_brute.kara` | literal definition: every quadruple `l < p < q < r` with all three segments checked step by step and the sum accumulated element by element; `O(n^5)` time as written, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (peak/valley pair enumeration with left/right rising-run scans -- no phase DP, no tables, no `l`/`r` enumeration), twenty-six properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (81 length-4 arrays over -1..1 and 243 length-5 arrays over 0..2), and constraint-scale cases at `n = 100000` against closed-form answers (star and Solution arms; the literal brute arm does not run at that scale) |

Idiomatic probing notes. A `Vec` of
`Vec[i64]` harness cases iterated by
reference and passed straight to the
`ref` parameter, phase values with
separate reachable `bool` flags, the
`max` builtin, a sentinel-to-`none`
display helper, `Vec[i64]`/`Vec[bool]`
tables from `Vec.filled` with indexed
assignment, a backward `while` loop
filling the right table, a running
best reset at each non-falling step,
four nested index loops over the `ref`
parameter with an ok flag per
quadruple, and the oracle's two
rising-run scans were all probed with
`karac check` and runs and work as
written. No gaps (classification:
none).
All three arms print the same 3 lines.
The first line is the answers of the
two examples above (-4, 14) plus
extras, with `none` for the no-trionic
sentinel, in order: a long trionic
array taken whole; all-negative
values; only increasing and only
decreasing; a flat step in the middle
segment; the constraint extremes
-1000000000 and 1000000000; a best
subarray that trims a leading peak,
one that trims both ends, and one in
the middle; negative values with a
positive best; all flat; a length-3
array; two trionic blocks where the
second wins; the empty and singleton
arrays; a valley-first shape; an all-
negative shortest shape; and large
positive values: `-4 14 21 -10 none
none none 1000000000 10 14 11 2 none
none 24 none none 8 -24 75`; a big
case folding the 125 constructed cases
with `x`, `y` and `z` each in 0..4
(`nums = [x, 2 + y, 4 - z, 1 + x, 3 +
z]`, 69 of them trionic) (`big case:
checksum 780724538`); and 1000 random
cases from the LCG (seed `3640`: each
case first draws a kind; kind 0 builds
a trionic array from three segment
lengths each uniform in 1..3 steps, a
start uniform in -2..2 and step sizes
uniform in 1..3, up then down then up,
while kind 1 draws a length uniform in
4..10 and values uniform in -3..3; 805
of the 1000 have a trionic subarray)
(`1000 random cases: checksum
943966976`). Every checksum folds an
answer as `check = (check * 131 +
answer + 400000000000000) %
1000000007`, so the sentinel folds as
zero. `max_sum_trionic.py` mirrors the
★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it enumerates
peak/valley pairs `p < q`, checks the
falling segment `p...q` step by step,
and for each pair scans left from `p`
through the rising run keeping the
best suffix sum ending at `p` and
right from `q` through the rising run
keeping the best prefix sum starting
at `q`, adding the falling interior
between them -- no phase values
carried along the array, no left/right
tables or prefix sums, and no
enumeration of `l` and `r`. Cases are
1000 random cases from the LCG (seed
`3640`, the same generation as the
harness), the 125 constructed cases,
the structured harness cases,
exhaustive sweeps (every length-4
array over -1..1, 81 cases, and every
length-5 array over 0..2, 243 cases),
and constraint-scale cases at `n =
100000` against closed-form answers
where the star and Solution arms run
(a rise-fall-rise pattern answering
its whole-array sum 2299920000, the
same pattern scaled by 10000 answering
22999200000000, and a pure rise, a
pure fall, a rise then a fall, a fall
then a rise, and all flat, all
answering the sentinel; the literal
brute arm does not run at that scale).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, -4 and 14, on the star arm |
| P6 | the answer never exceeds the sum of the positive elements |
| P7 | shifting every value by 7 preserves existence, and the answer gains between 28 and `7n` |
| P8 | scaling every value by 3 scales the answer by exactly 3 (sentinel preserved) |
| P9 | appending a duplicate of the last value changes nothing |
| P10 | prepending a duplicate of the first value changes nothing |
| P11 | appending a value far above the last does not lower the answer |
| P12 | prepending a value far below the first does not lower the answer |
| P13 | appending a value far below the last changes nothing |
| P14 | prepending a value far above the first changes nothing |
| P15 | cubing every value preserves whether a trionic subarray exists |
| P16 | the answer over prefixes is nondecreasing and ends at the full answer |
| P17 | dropping the first element does not raise the answer |
| P18 | dropping the last element does not raise the answer |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P21 | exhaustive: 81 length-4 arrays over -1..1 and 243 length-5 arrays over 0..2, all three arms against the oracle |
| P22 | constraint scale at `n = 100000`: the rise-fall-rise pattern and its 10000-scaling at their closed-form sums, and the pure rise, pure fall, rise-then-fall, fall-then-rise and all-flat patterns at the sentinel (star and Solution arms) |
| P23 | each generated case is in the valid domain: length 4..10, values in -20..20 |
| P24 | the star arm is deterministic |
| P25 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P26 | trionic and no-trionic answers both actually occur among the random cases |

All 19,773 checks pass: `1000 cases:
checksum 943966976, 19773 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 20
queries, each at the constraint
ceiling of `n = 100000` generated in
the loop from the LCG seeded `3640`
(`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`),
continuing across queries. Each query
draws a kind, then the first and
middle segment lengths, each uniform
in 20000..39999 steps (the last
segment takes the remaining steps),
then one step size uniform in 1..3 per
step, walking up from -30000, then
down, then up. Kind 0 is trionic as
built; kind 1 flips the very last step
down, trimming the best final segment
by one step while the scan still walks
the whole array either way -- every
query has a trionic subarray, and
values stay within about
-90000..90000, inside the constraint
range. Generation is inside the timed
region for every implementation. The
sink folds every answer as `check =
(check * 131 + answer +
400000000000000) % 1000000007`. Every
implementation prints `20 cases:
checksum 418711748`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O2` and `gcc -O2`) and the
Python mirror. The Kara bench binary
is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.0-3.1, relative only; sinks identical kara/rust/rust-overflow/c/python):

Measured whole-process medians (13 ms by the coordinator; KARAC_AUTO_PAR=0):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 13 ms |
| Rust (`rustc -O`) | 14 ms |
| Rust (`rustc -O`, overflow-checks) | 13 ms |
| C (`clang -O3`) | 13 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.54 s |

