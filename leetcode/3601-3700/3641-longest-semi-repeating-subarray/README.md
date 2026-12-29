# 3641. Longest Semi-Repeating Subarray

Given an integer array `nums` and an integer
`k`, return the length of the longest
contiguous subarray in which at most `k`
distinct values appear more than once. A value
appearing three or more times still counts
once toward `k`; values appearing exactly once
do not count at all.

This is a premium LeetCode problem and the
official statement was not readable from
public sources, so the statement, examples and
constraints here are mirror-verified, not
transcribed from LeetCode: two independent
public mirrors agree on the definition above
and on `1 <= n <= 100000`, one mirror also
reports `1 <= nums[i] <= 100000` and the three
worked examples below, and a second mirror's
illustrative example is included in the
harness. The exact official bound on `k` was
not readable; the mirrors use `k = 0` (no
value may repeat) through `k` larger than the
number of repeating values, and every arm here
handles any `k >= 0` (and answers 0 for a
negative `k`).

```
nums = [1, 2, 3, 1, 2, 3, 4], k = 2 -> 6
nums = [1, 1, 1, 1, 1], k = 4 -> 5
nums = [1, 1, 1, 1, 1], k = 0 -> 1
```

In the first example `[2, 3, 1, 2, 3, 4]` has
exactly two repeating values (2 and 3) and
length 6, and the whole array has three. In
the second, one distinct value repeats however
many copies there are, so the whole array is
valid at `k = 4`; at `k = 0` no two copies may
sit in the window, so the answer is 1.

**Constraints (mirror-reported):** `1 <= n <=
100000` and `1 <= nums[i] <= 100000`; the
bound on `k` was not readable (see above).
Each arm is `fn longest_subarray(nums: ref
Vec[i64], k: i64) -> i64` (the solution arm as
`Solution.longest_subarray`; the brute arm as
`longest_subarray_brute`). The empty array is
outside the constraints but answers 0 in every
arm, as the harness checks.

## Approaches

The star arm keeps one sliding window: expand
the right edge, keep each value's window count
in a `Map`, and track how many distinct values
currently appear at least twice, updating that
counter only on the `1 -> 2` transition when a
value enters and the `2 -> 1` transition when
it leaves. While the counter exceeds `k`,
advance the left edge; the window is then the
longest valid subarray ending at the right
edge. The Solution arm commits to no window at
all and binary-searches the answer length
instead, since feasibility is monotone -- a
semi-repeating subarray of length `L` has a
semi-repeating prefix of length `L - 1` --
probing each candidate length with a fixed-
size sliding window. The brute arm is the
literal definition: every left edge, extending
the right edge and recounting by linear search
in parallel value/count tables, with no
invariant assumed. The differential checks all
three against an independent oracle that
copies each subarray, sorts the copy, and
counts runs of length at least 2, sharing no
mechanism with any arm.

| file | mechanism |
|---|---|
| `longest_subarray.kara` ★ | sliding window with a `Map[i64, i64]` of window counts and a repeating counter updated only on the `1 -> 2` and `2 -> 1` count transitions, shrinking from the left while it exceeds `k`; `O(n)` expected time, `O(n)` space |
| `longest_subarray_solution.kara` | the Solution template's arm: binary search on the answer length (feasibility is monotone in the length), each probe sliding one fixed-length window with the same transition counters; `O(n log n)` expected time, `O(n)` space |
| `longest_subarray_brute.kara` | literal definition: every left edge with the right edge extended step by step, recounting values by linear search in parallel `Vec[i64]` tables (no `Map`); `O(n^3)` worst-case time, `O(n)` extra space, so it does not run at constraint scale |
| `differential.kara` | the three arms against an independent oracle (every subarray copied, sorted, and counted by runs of length at least 2 -- no sliding window, no binary search, no incremental recount), twenty-seven properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (243 length-5 arrays over 1..3 at each `k` in 0..2 and 16 length-4 arrays over 1..2 at each `k` in 0..1), and constraint-scale cases against closed-form answers (star arm at the `n = 100000` ceiling, Solution arm on the same patterns at `n = 10000` since its binary search probes each length over the whole array; the brute arm is `O(n^3)` at either scale) |

Idiomatic probing notes. A `Map[i64, i64]`
with `counts.get(x).unwrap_or(0)` and indexed
assignment for the window counts in both the
star arm and the Solution arm's fixed-length
probe, the `(lo + hi + 1) / 2` upper midpoint,
parallel `Vec[i64]` value/count tables found
by linear search in the brute arm, a `Vec` of
`Vec[i64]` harness cases with a parallel
`Vec[i64]` of `k`s indexed in lockstep, a
`random_case` returning the array while
writing `k` through a `mut ref` out-parameter,
`Vec.filled` for a constraint-scale case, and
the oracle's `clone` + `sort` run counting
were all probed with `karac check` and runs
and work as written. No gaps (classification:
none).

All three arms print the same 3 lines. The
first line is the answers of the three mirror-
reported examples above (6, 5, 1) plus extras,
in order: a second mirror's illustrative `[1,
2, 3, 2, 4, 3, 5]` at `k = 2`; all distinct at
`k = 0`; an alternating pair at `k = 1` and `k
= 2`; two cycles of three at `k = 2` and `k =
0`; three adjacent pairs at `k = 2` and `k =
1`; a shuffled repeat pattern at `k = 1`; the
constraint extreme 100000 at `k = 0` and `k =
1`; a singleton; `k` larger than `n`; one
value three times among singletons at `k = 0`
and `k = 1`; four copies of one value at `k =
1`; and the empty array: `6 5 1 7 4 3 6 5 3 5
4 4 2 3 1 4 3 5 4 0`; a big case folding the
125 constructed cases with `x`, `y` and `z`
each in 0..4 (`nums = [x + 1, y + 1, z + 1, x
+ 1, y + 1]`, `k = z % 3`) (`big case:
checksum 465896341`); and 1000 random cases
from the LCG (seed `3641`: each case first
draws a kind; kind 0 draws a length uniform in
1..9, values uniform in 1..3 and `k` uniform
in 0..2, while kind 1 draws a length uniform
in 1..12, values uniform in 1..7 and `k`
uniform in 0..3; 549 of the 1000 answer the
full length) (`1000 random cases: checksum
184503261`). Every checksum folds an answer as
`check = (check * 131 + ans) % 1000000007`.
`longest_subarray.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it
enumerates every subarray, copies it, sorts
the copy, and counts runs of length at least 2
in the sorted order, taking the longest
subarray whose run count is at most `k` -- no
sliding window with transition counters, no
binary search over fixed-length probes, and no
incremental linear-search recount from each
left edge. Cases are 1000 random cases from
the LCG (seed `3641`, the same generation as
the harness), the 125 constructed cases, the
structured harness cases, exhaustive sweeps
(every length-5 array over 1..3 at each `k` in
0..2, 729 cases, and every length-4 array over
1..2 at each `k` in 0..1, 32 cases), and
constraint-scale cases against closed-form
answers: the star arm at the `n = 100000`
ceiling and the Solution arm on the same
patterns at `n = 10000` (its binary search
probes each candidate length over the whole
array, so the ceiling cases would dominate the
interpreter run), while the `O(n^3)` brute arm
runs at neither scale (all distinct at `k = 0`
answering the whole array; all one value
answering 1 at `k = 0` and the whole array at
`k = 1`; a cycle of 1..1000 at `k = 10`
answering 1010; adjacent pairs answering 2 at
`k = 0` and 4 at `k = 1`; and a cycle of 1..10
at `k = 3` answering 13).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three mirror-reported examples, 6, 5 and 1, on the star arm |
| P6 | the answer is a nonempty subarray length: between 1 and `n` |
| P7 | shifting every value by 7 changes nothing |
| P8 | scaling every value by 3 changes nothing |
| P9 | reversing the array changes nothing |
| P10 | allowing one more repeating value (`k + 1`) never shortens the answer |
| P11 | at `k = n` the whole array answers |
| P12 | appending a value that occurs nowhere moves the answer by at most one |
| P13 | prepending such a value moves the answer by at most one |
| P14 | appending a duplicate of the last value moves the answer by at most one |
| P15 | the answer is at least `min(n, 2k + 1)`, since each repeating value consumes at least two positions |
| P16 | if the whole array has at most `k` repeating values, the answer is `n` |
| P17 | relabeling each value `x` to `100 - x` changes nothing |
| P18 | no prefix beats the whole array |
| P19 | at `k = 0` the star arm agrees with the oracle |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P22 | exhaustive: 243 length-5 arrays over 1..3 at each `k` in 0..2 and 16 length-4 arrays over 1..2 at each `k` in 0..1, all three arms against the oracle |
| P23 | constraint scale: all distinct, all one value at `k = 0` and `k = 1`, a 1..1000 cycle at `k = 10`, adjacent pairs at `k = 0` and `k = 1`, and a 1..10 cycle at `k = 3` (star arm at `n = 100000`, Solution arm on the same patterns at `n = 10000`) |
| P24 | each generated case is in the valid domain: length 1..12, values in 1..7, `k` in 0..3 |
| P25 | the star arm is deterministic |
| P26 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P27 | full-length and shorter answers both actually occur among the random cases |

All 22,740 checks pass: `1000 cases:
checksum 184503261, 22740 checks over 3
arms: 0 failures`. The checksum folds in each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 queries, each
at the constraint ceiling of `n = 100000`
generated in the loop from the LCG seeded
`3641` (`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`),
continuing across queries. Each query first
draws `k` uniform in 20..69, then 100000
values uniform in 1..20000, inside the
constraint range. With about fifty repeating
values allowed over a 20000-value pool the
longest window is roughly 1200..2000 long, so
the left edge advances through almost the
whole array and both map updates and the
shrink loop do real work on every query.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + ans) %
1000000007`. Every implementation prints `20
cases: checksum 39649511`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang -O2`; C has
no hash map, so its counts live in a small
open-addressing table) and the Python mirror.
The Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.0-3.1, relative only; sinks identical kara/rust/rust-overflow/c/python):

Measured whole-process medians (304 ms
by the coordinator under the bench lock;
warmup + median of 5, Python median of 3;
KARAC_AUTO_PAR=0):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 304 ms |
| Rust (`rustc -O`) | 188 ms |
| Rust (`rustc -O`, overflow-checks) | 186 ms |
| C (`clang -O3`) | 38 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.56 s |
