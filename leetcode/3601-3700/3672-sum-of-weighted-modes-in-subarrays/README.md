# 3672. Sum of Weighted Modes in Subarrays


You are given an integer array `nums` and an
integer `k`. For every subarray of length `k`,
the mode is the element with the highest
frequency in the subarray, ties going to the
smallest such element, and the weight is `mode *
frequency(mode)`. Return the sum of the weights
of all subarrays of length `k`.

```
nums = [1, 2, 2, 3], k = 3 -> 8
nums = [1, 2, 1, 2], k = 2 -> 3
nums = [4, 3, 4, 3], k = 3 -> 14
```

In the first example the windows `[1, 2, 2]` and
`[2, 2, 3]` both have mode 2 at frequency 2, for
weights 4 and 4. In the second every window is
tied at frequency 1, so the mode is the smaller
element 1 each time, for three weights of 1. In
the third the windows `[4, 3, 4]` and `[3, 4,
3]` have modes 4 and 3 at frequency 2, for
weights 8 and 6.

This is a premium (Medium) problem, so the
statement is locked on the LeetCode page itself;
the statement, examples and constraints above
were verified against public mirrors of the
problem (the LeetCode Wiki / doocs page and
leetcode.ca, which agree on all three examples
and the constraints). The constraints are `1 <=
nums.length <= 10^5`, `1 <= nums[i] <= 10^5` and
`1 <= k <= nums.length`. Each arm is `fn
mode_weight(nums: ref Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.mode_weight`; the
brute arm as `mode_weight_brute`). The arms also
answer a `k` outside `1..=nums.len()`, outside
the constraints, with 0. The answer fits in
`i64` with room to spare: at most `10^5` windows
each weighing at most `10^5 * 10^5`.

The whole problem is maintaining the mode of a
sliding window, and the trap is the tie rule:
among values sharing the highest frequency the
smallest wins, so the ordering every arm
maintains is frequency descending, then value
ascending. A window changes by one element
leaving and one entering, so the frequencies of
at most two values change per step; the arms
differ in how the current best pair under that
ordering is recovered after each change, and in
whether anything is carried between windows at
all.

## Approaches


The star arm keeps frequencies in an array
indexed by the value itself and reads the mode
off a min-first `PriorityQueue` of `(-frequency,
value)` pairs with lazy deletion: every
frequency change pushes a fresh pair, stale
pairs are left in the heap, and before a
window's weight is taken the top is popped until
its frequency again matches the count array.
Lexicographic order on the pair is exactly the
mode order, so the first consistent top is the
mode and its frequency. The Solution arm keeps
the window's partition exact instead:
frequencies in a `Map`, and `buckets[f]` a
`SortedSet` of the values occurring exactly `f`
times, with a tracked maximum frequency that
rises on a new high and steps down while its
bucket stands empty; the mode is the minimum of
that bucket, the tie rule read directly off the
ordered set, and the outgoing element leaves
before the incoming one is added so no frequency
ever exceeds `k`. The brute arm is the statement
literally: every window counted from scratch
into a fresh `Map`, its entries scanned under
the mode order, nothing carried between windows.
The differential checks all three against an
independent oracle that sorts a copy of each
window and scans the runs of equal values,
replacing the best run only by a strictly longer
one, so ties keep the smallest value by
construction.

| file | mechanism |
|---|---|
| `mode_weight.kara` ★ | sliding window, count array indexed by value, lazy-deletion `PriorityQueue` of `(-frequency, value)` pairs whose first consistent top is the mode; `O(n log n)` time, `O(n + m)` space for largest element `m` |
| `mode_weight_solution.kara` | the Solution template's arm: `Map` frequencies plus `SortedSet` buckets by exact frequency and a tracked maximum frequency, mode read as the bucket minimum, outgoing element removed before the incoming is added; `O(n log n)` time, `O(n + k)` space |
| `mode_weight_brute.kara` | literal definition: each window tallied from scratch into a fresh `Map` via `nums.windows(k)`, entries scanned under the mode order; `O(n k)` time, `O(k)` space |
| `differential.kara` | the three arms against an independent oracle (sort a copy of each window, scan equal-value runs -- no heap, no frequency buckets, no per-window `Map` tally), twenty-three properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `PriorityQueue[(i64,
i64)]` with `PriorityQueue.new()` is min-first
and lexicographic on the pair (probed: `(-2, 3)`
pops before `(-2, 5)` before `(-1, 1)`), and
`peek()` returns an `Option` whose `unwrap()`
reads the top without removing it; `Vec.filled(m
+ 1, 0)` for the count array, `nums.iter().max()
?? 0` for the value ceiling, `Map.new()` with
`cnt.get(x) ?? 0` and updates through a bound
`entry` slot, `Vec.filled(k + 1,
SortedSet.new())` for the frequency buckets
(each inner `SortedSet` independent, probed by
inserting into one and reading the neighbours),
`SortedSet` `insert`, `remove`, `is_empty` and
`min()`, `nums.windows(k)` yielding each window
in order, a window copied with
`nums[start..start + k].iter().collect()` and
sorted in place with `sort()`, and
`nums.reversed()` were all probed with `karac
check` and runs and work as written. Writing
`nums.most_common()` is rejected with
error[E0236] "no method 'most_common' on type
'Vec'" and no suggested alternative, and
`nums[start..start + k].sorted()` is rejected
with error[E0236] "no method 'sorted' on type
'Slice', did you mean 'sort'?" -- guided
rejections, not gaps. No gaps (classification:
none).

All three arms print the same 3 lines. The first
line is the three examples plus extras,
space-separated: the examples `[1, 2, 2, 3]`
with `k = 3`, `[1, 2, 1, 2]` with `k = 2` and
`[4, 3, 4, 3]` with `k = 3`; the empty array; a
lone 5 and a lone 100000 at the value ceiling;
`k = 1` over `[1, 2, 3]`, where every element is
its own mode; the all-distinct `[3, 1, 2]` with
`k = 3`, where the tie at frequency 1 goes to
the smallest element; three equal 2s, and four
equal 2s with `k = 2`; `[1, 1, 2, 2]` with `k =
4`, tied at frequency 2 so the mode is 1, and
with `k = 2`; `[5, 5, 1, 1, 5]` with `k = 3`,
where the mode changes hands as the window
slides; the ceiling value paired with a 1 in
both orders, the tie at frequency 1 answering
the 1's weight; `[7, 7, 7, 1, 1, 1]` with `k =
6`, tied at frequency 3; the decreasing distinct
`[9, 8, 7, 6, 5]` and `[6, 5, 4, 3, 2, 1]`; `[3,
3, 2, 2, 1, 1]` with `k = 4`; `[4, 4, 4, 3, 3]`
with `k = 5`; and the out-of-range `k` values 5
over two elements and 0, both answering 0: `8 3
14 0 5 100000 6 1 6 12 2 7 14 200001 200001 3 5
10 0 0 12 10`; a big case of 200 deterministic
cases, case `t` of length `1 + t % 40` with
element `i` equal to `1 + (37 * t + 53 * i + 17
* t * i) % 9` and `k = 1 + (7 * t) % n`, so
values span only 1..9 and modes are contested at
every window length (`big case: checksum
795075338`); and 1000 random cases from the LCG
(seed `3672`: length uniform in `1..12`, `k`
uniform in `1..n`, each element uniform in
`1..6`, so ties occur often -- 261 cases have `k
= 1`, 286 have `k = n`, 571 contain a window
whose mode is tied, 652 contain an all-distinct
window, and 234 contain a window whose mode
frequency is at least 3) (`1000 random cases:
checksum 954176333`). Every checksum folds each
answer as `check = (check * 131 + ans) %
1000000007`. `mode_weight.py` mirrors the ★ arm
and its output is byte-identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it neither
deletes stale heap pairs lazily as in the star
arm, nor maintains frequency buckets of ordered
sets as in the Solution arm, nor tallies each
window into a fresh `Map` as in the brute arm.
For each window it sorts a copy and scans the
runs of equal values; run lengths are the
frequencies, runs arrive in ascending value
order, and the best run is replaced only by a
strictly longer one, so a tie keeps the smallest
value by construction. Cases are 1000 random
cases from the LCG (seed `3672`, the same
generation as the harness), the 200
deterministic big cases, the structured harness
cases, and degenerate and boundary inputs (the
empty array, out-of-range `k`, and `[100000,
100000]` at the ceiling). The checksum folds
each oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, answering 8, 3 and 14 |
| P6 | tied modes answer the smaller value's weight, and an all-distinct window answers its minimum |
| P7 | every window's weight is at least the global minimum and at most `k` times the global maximum |
| P8 | with `k = 1` every element is its own mode, answering the plain sum |
| P9 | a constant array answers windows * value * `k` |
| P10 | scaling every element by 3 scales the answer by 3 |
| P11 | reversing the array keeps the same multiset of windows, answering the same |
| P12 | appending 7 adds exactly the weight of the one new last window |
| P13 | prepending 7 adds exactly the weight of the one new first window |
| P14 | dropping the last element answers no more |
| P15 | dropping the first element answers no more |
| P16 | shifting every element up by 10 gains between 10 and `10 * k` per window |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate and boundary inputs, all arms against the oracle |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | `k = 1` cases, `k = n` cases, cases with a tied mode, cases with an all-distinct window, and cases with a mode frequency of at least 3 all actually occur among the random cases (261, 286, 571, 652 and 234) |

All 16,704 checks pass: `1000 cases: checksum
954176333, 16704 checks over 3 arms: 0
failures`. The checksum folds each oracle answer
as in the harness.

## Benchmarks


The bench runs the ★ arm on 3 cases generated in
the loop. Each case is 100000 elements -- the
length ceiling -- drawn from the LCG seeded
`3672` (`state = (state * 1103515245 + 12345) %
2147483648`), each element `state % 100000 + 1`
after one LCG step, so values span the whole
1..100000 range, continuing across cases, with
`k = 5000`. Each case runs the full star arm: a
count array indexed by value and a lazy-deletion
heap of `(-frequency, value)` pairs; generation
is inside the timed region for every
implementation. The sink folds every answer as
`check = (check * 131 + ans) % 1000000007`.
Every implementation prints `3 cases: checksum
786273670`; that sink was verified on the Kara
bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`, and
the overflow-checks twin), the C mirror (`clang
-O3`, with the lazy heap kept as a flat binary
heap in static arrays where the other mirrors
use their standard heap) and the Python mirror.
The Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.9-2.0, relative only; sink `3 cases: checksum 786273670` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 25 ms |
| Rust (`rustc -O`) | 49 ms |
| Rust (`rustc -O`, overflow-checks) | 31 ms |
| C (`clang -O3`) | 20 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.88 s |

Measured table pending: the coordinator benches
above with the measured medians.
