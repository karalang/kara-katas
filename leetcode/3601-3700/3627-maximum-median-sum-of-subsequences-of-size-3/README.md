# 3627. Maximum Median Sum of
Subsequences of Size 3

You are given an integer array `nums`
whose length is a multiple of 3.
Repeatedly take any three remaining
elements, add their median to a running
total, and remove them, until nothing is
left. Return the maximum total
achievable over all ways of partitioning
`nums` into triples.

```
[2,1,3,2,1,3] = 5
[1,1,10,10,10,10] = 20
```
In the first example the triples `[1, 2,
3]` and `[1, 2, 3]` give medians 2 and
3, totalling 5. In the second, `[1, 10,
10]` twice gives 10 + 10 = 20; pairing
the two 1s into one triple would waste a
10 as that triple's median companion and
do worse.

**Constraints:** `3 <= nums.length <= 5
* 10^5`, `nums.length` a multiple of 3,
`1 <= nums[i] <= 10^9`. Each arm is `fn
median_sum(nums: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.median_sum`; the brute arm as
`median_sum_brute`). A length that is
not a multiple of 3 is outside the
constraints and answers 0 in every arm.

## Approaches

Write `n = 3k` and sort ascending. Each
triple contributes one element at or
below its median, so `k` elements are
spent as below-median companions and can
never themselves be medians in an
optimal partition: the `k` smallest
elements are exactly that sacrificial
set. The remaining `2k` elements form
`k` (median, larger element) pairs, and
pairing adjacent elements in sorted
order makes every median as large as
possible, so the medians are the
elements at indices `k, k + 2, ..., n -
2` and the answer is their sum. The star
arm sorts a copy and sums those indices
directly. The Solution arm never sorts
the whole array: it streams the values
through a min-first `PriorityQueue`
capped at `2k` entries, popping the
smallest whenever the heap overflows,
which keeps exactly the largest `2k`
values; draining the heap yields them in
ascending order and the medians are the
even positions of the drain, so
alternate pops are summed. The brute arm
is the literal definition: fix the first
unused index, try every pair of partners
for its triple, add the triple's median
by direct comparison, and recurse on the
rest, keeping the best total -- `(3k)! /
(k! * 6^k)` partitions, hopeless at the
`5 * 10^5` ceiling. The differential
checks all three against an independent
oracle that searches partitions by
subset DP, sharing no mechanism with any
arm. In every arm each median is at most
`10^9` and `k` at most 166666, so the
sum stays below `1.7 * 10^14`, well
inside `i64`.

| file | mechanism |
|---|---|
| `median_sum.kara` ★ | sort a copy ascending, sum indices `k, k + 2, ..., n - 2` where `n = 3k`; `O(n log n)` time, `O(n)` space |
| `median_sum_solution.kara` | the Solution template's arm: min-first `PriorityQueue` capped at `2k` keeps the largest `2k` values, alternate pops of the ascending drain are summed; `O(n log k)` time, `O(k)` space, no full sort |
| `median_sum_brute.kara` | literal definition: first unused index fixed, every partner pair tried, median by comparison, recurse on the rest; `(3k)! / (k! * 6^k)` partitions, `O(n)` extra space |
| `differential.kara` | the three arms against an independent oracle (subset DP over masks, median as sum minus min minus max -- no sorting, no heap, no used-array recursion), twenty-two properties in all, plus the structured harness cases, the 60 constructed big arrays, exhaustive length-6-over-`1..3` and length-9-over-`1..2` sweeps, and large-scale cases against closed-form values |
Idiomatic probing notes. `nums.clone()`
then `sorted.sort()` on a `Vec[i64]`,
`PriorityQueue[i64]` with
`PriorityQueue.new()` (min-first),
`push`, `len`, `pop` returning an
`Option` unwrapped on the drain and
`is_empty`, recursion taking `used` as a
`mut ref Vec[bool]` and marking and
unmarking entries around the recursive
call, `Vec.filled` for the used and DP
arrays, bit tests `mask & (1 << i)` and
mask union with `|` in the differential,
and a `Vec[Vec[i64]]` harness iterated
by reference and passed straight to the
`ref` parameter were all probed with
`karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines.
The first line is the answers of the two
examples above (5, 20) plus extras, in
order: no elements, lengths 1, 2 and 4
answering 0, a single triple out of
order, three equal values, `1..6` and
`6..1`, interleaved small and large
values, three 10s with three 1s both
ways round, three copies of the `10^9`
ceiling, two 1s with one ceiling value,
ceiling values alternating with 1s,
`1..9` and `9..1`, nine 5s, the triple
`[1, 2, 9]` repeated three times,
`1..12`, five 2s with a 9, one 1 with
five 9s, and 8s alternating with 1s: `5
20 0 0 0 0 2 7 8 8 102 11 101 1000000000
1 1000000001 18 18 15 13 32 4 18 17`; a
big case folding the answers of the 60
constructed arrays (for `a` in 1..15 and
`g` in 1..4, the `3g` values `((i * 29 +
a * 17 + g * 7) % 23) + 1`) (`big case:
checksum 215129626`); and 1000 random
cases from the LCG (seed `3627`: `k`
uniform in 1..3 so `n = 3k` is 3, 6 or
9, values uniform in 1..12) (`1000
random cases: checksum 817244958`).
Every checksum folds an answer as `check
= (check * 131 + got) % 1000000007`,
folding a negative residue back by
adding the modulus. `median_sum.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it is a subset DP where `dp[mask]`
is the best total from exactly the
elements set in `mask`, each step taking
the first element not in `mask` and
trying every pair of partners for its
triple, with a triple's median computed
as sum minus min minus max -- no
sorting, no heap selection, no
used-array recursion, no comparison
median. Cases are 1000 random cases from
the LCG (seed `3627`, the same
generation as the harness), the 60
constructed big arrays, the structured
harness cases, exhaustive sweeps of
every length-6 array over values 1..3
and every length-9 array over values
1..2, and large-scale cases against
closed-form values: the star arm alone
at the ceiling (499998 copies of `10^9`
answering `166666000000000`), and both
clever arms at `n = 49998` (ascending
`1..49998` answering `555511112`) and `n
= 30000` (10000 copies each of 1,
`500000000` and `1000000000` answering
`7500000000000`); the brute arm's
partition count and the oracle's `2^n`
masks are both hopeless at those sizes.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 5 and 20, on the star arm |
| P6 | the answer lies between `k` times the smallest and `k` times the largest value |
| P7 | reversing the order changes nothing |
| P8 | rotating left by one changes nothing |
| P9 | adding 7 to every element adds `7k` to the answer |
| P10 | scaling every element by 3 scales the answer by 3 |
| P11 | sorting the input ascending changes nothing |
| P12 | sorting the input descending changes nothing |
| P13 | each generated case is in the valid domain: length a multiple of 3 between 3 and 9, values in 1..12 |
| P14 | the star arm is deterministic |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 60 constructed big arrays, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive: every length-6 array over values 1..3, all three arms against the oracle |
| P18 | exhaustive: every length-9 array over values 1..2, all three arms against the oracle |
| P19 | large scale: 499998 copies of `10^9` at the ceiling value (star only), ascending `1..49998` and the three-value blocks at `n = 30000` at their closed-form values (star and Solution) |
| P20 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P21 | `k = 1`, 2 and 3 all occur among the random cases, and answers above 20 actually occur |
| P22 | raising the largest element to the `10^9` ceiling does not lower the answer |
All 15,505 checks pass: `1000 cases:
checksum 817244958, 15505 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 queries,
each 300000 values generated in the loop
from the LCG seeded `3627` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across queries. Each value is
`1 + (draw * 1000003) % 1000000000`, one
draw per value, spreading values over
`1..10^9`. Generation is inside the
timed region for every implementation.
The sink folds every answer as `check =
(check * 131 + got) % 1000000007`. Every
implementation prints `20 cases:
checksum 231632288`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`cc
-O2` and `clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~1.2-1.6, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 164 ms |
| Rust (`rustc -O`) | 278 ms |
| Rust (`rustc -O`, overflow-checks) | 284 ms |
| C (`clang -O3`) | 1222 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.25 s |
