# 3434. Maximum Frequency After Subarray Operation

Given an array `nums` and an integer `k`, perform
the following operation on `nums` once: select a
subarray and add an integer `x` to every element
in it. Return the maximum possible frequency of
`k` in the array after the operation.

```
nums = [1,2,3,4,5,6],               k = 1  ->  2
nums = [10,2,3,4,5,5,4,3,2,2],      k = 10 ->  4
```

In the first example converting any single
element to 1 gives two copies of 1. In the second,
adding 8 to the subarray from the first 2 to the
last 2 turns its three 2s into 10s and keeps the
original 10 outside it, for four in all. Note the
trade-off inside the subarray: adding `x` turns
exactly the occurrences of `v = k - x` into `k`,
but any copy of `k` already inside the subarray
is moved away from `k` (unless `x == 0`), so a
wide subarray can gain copies of one value while
losing copies of `k`. The subarray must be
non-empty, but `x == 0` -- or a subarray with no
`k` in it and an `x` that creates none -- always
keeps the existing frequency of `k`, so the
answer is never below it.

**Constraints:** `1 <= n <= 10^5`;
`1 <= nums[i] <= 50`; `1 <= k <= 50`. Each arm is
`fn max_frequency(nums: Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.max_frequency`;
the brute arm as `max_frequency_brute`). The
empty array (outside the constraints) answers 0
on all three arms; values or a `k` outside 1..50
are outside the defined problem (the star arm's
table is indexed by value) and the arms are not
required to agree there.

The key observation is the gain decomposition.
For a chosen source value `v != k` (so
`x = k - v`), a subarray's gain over the existing
frequency of `k` is `(#v inside) - (#k inside)`,
and the answer is the existing frequency plus
the best gain over all `v` and subarrays, floored
at a gain of 0. The three arms are three ways of
computing that best gain: fold every value's
Kadane state into a single sweep, run Kadane
separately for each of the 49 source values, or
try every subarray and candidate `x` and count
the result literally.

## Approaches

| file | mechanism |
|---|---|
| `maximum_frequency_after_subarray_operation.kara` ★ | one sweep with a 51-entry `cnt` table: `cnt[k]` is the copies of `k` seen so far, and at each `v != k`, `cnt[v] = max(cnt[v], cnt[k]) + 1` makes `cnt[v] - cnt[k]` the best gain of a subarray ending at that occurrence (extending the previous best for `v` loses the copies of `k` in between, which is exactly `cnt[k]`'s growth; starting fresh gains 1), recorded into `best_gain` at that moment before later copies of `k` move `cnt[k]` on. Answer `cnt[k] + best_gain`. O(n) time, O(1) extra space |
| `maximum_frequency_after_subarray_operation_solution.kara` | the Solution template's arm: for each source value `v` in 1..50, `v != k`, a Kadane pass with weights +1 for `v`, -1 for `k`, 0 otherwise (`cur = max(cur, 0) +/- 1` at each `v` / `k`), keeping the best gain over all values and positions, added to the existing frequency of `k` counted by `filter` / `count`. O(50 * n) time, O(1) extra space |
| `maximum_frequency_after_subarray_operation_brute.kara` | the definition literally: every subarray `[l, r]` and every candidate `x = k - v` for `v` in 1..50 (including `x == 0`; any other `x` creates no new `k` and only destroys copies inside, so it never beats `x == 0`), counting the frequency of `k` after the operation by scanning the whole array. O(50 * n^3) time, O(1) extra space |
| `differential.kara` | the three arms against a literal oracle (every subarray and every `x` in -49..49, counted by scanning the transformed array), fifteen more properties, and fixed example / empty / split-source / all-`k` / absent-`k` cases |

Idiomatic probing notes. The star arm's table is
a fixed-size `Array[i64, 51] = [0; 51]`, indexed
directly by the `i64` value from `nums.iter()`;
the Rust spelling `[i64; 51]` is rejected with
`error[E0001]` naming `Array[T, N]` as the Kara
form, and `Array.filled(0)` with `error[E0236]`
naming the repeat literal `[v; N]` (both probed).
`cnt[v].max(cnt[k])` checks as written, as do the
solution arm's `nums.iter().filter(|x| x == k)
.count()` and the differential's `Vec.filled`,
in-place `sort()` and `map(...).collect()`. A
`fold` version of the star sweep carrying
`(cnt, best_gain)` as a tuple also checks
(probed), once the accumulator is rebound with
`let mut cnt = cnt;` inside the closure --
`|(mut cnt, mut best), v|` is rejected as Rust
syntax with that fix named -- but the star arm
keeps the plain `for` loop, which mirrors the
bench twins line for line. One tempting shortcut
is not available mathematically, not just
idiomatically: `cnt.iter().max()` returns an
`Option` (`Some(2)` probed), but taking
`max(cnt)` at the end of the sweep would answer
1 on `[1, 2]` with `k = 2` instead of 2, because
the gain from converting the 1 must be recorded
before the 2 is seen; that is why `best_gain` is
updated inside the sweep. `karac fmt --check`
would collapse the harness's shown-case list onto
one line and expand the differential's `Tally`
struct, exactly as it would for the neighbouring
katas; they stay in the pattern's shape.

All three arms print the same 3 lines: the
examples above plus `[]`, `[1]`, `[2]` with
`k = 1`, all-`k` `[1,1,1]`, absent-`k` `[2,2,2]`,
`[2,1,2]`, `[2,1,1,2]`, `[2,2,1,2,2]`,
`[1,2,1,2,1]`, `[50,50,1,50]` with `k = 50`,
`[1,50,50,50]`, `[3,3,3,1,1]` with `k = 3`,
`[5,4,3,2,1]` with `k = 3` and `[2,3,2,3,2]`
with `k = 1`
(`2 4 0 1 1 3 3 2 3 4 4 4 4 5 2 3`); a big case
of `[2,2,10,3]` repeated 30 times (120 values)
with `k = 10`, where converting 2s from the
first 2 to the last 2 gains `60 - 29 = 31` over
the 30 existing copies of `k` -- 120 values is
what keeps the brute arm's all-subarrays literal
count feasible (`big case: 61`); and 2000 random
cases from the LCG (`n` in 1..10, `k` in 1..5,
values in 1..5, drawn `n`, then `k`, then
values, small enough for the brute arm)
(`2000 random cases: checksum 219535788`).
`maximum_frequency_after_subarray_operation.py`
mirrors the ★ arm (the same `cnt` sweep in
Python) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: every subarray and
every `x` in -49..49 -- the whole range that can
turn a value in 1..50 into a `k` in 1..50, with
any `x` outside it creating no new `k` and only
destroying copies inside, so never beating the
`x == 0` in range -- with the resulting frequency
of `k` counted by scanning the transformed array.
No arm enumerates `x` this way: the star folds
the gain into one sweep, the solution runs Kadane
per source value, and the brute derives its
candidates from the source values. 1500 random
cases from the LCG (`n` in 0..8, `k` in 1..4,
values in 1..4, so the empty array, an absent
`k`, an all-`k` array and competing source values
all occur), plus fixed example, empty,
single-convertible, split-source, all-`k` and
absent-`k` cases on all three arms and the oracle
before the loop. During authoring the star and
solution formulas were also checked exhaustively
against the same literal definition in Python
over every array with values in 1..3, `n <= 7`
and `k` in 1..3 (9,840 cases, no mismatch).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: between the existing frequency of `k` and `n` |
| P3 | frequency bounds: at least the most frequent value's count, at most the frequency of `k` plus the most frequent other value's count |
| P4 | appending a `k` raises the answer by exactly one |
| P5 | prepending a `k` raises the answer by exactly one |
| P6 | appending a value that occurs nowhere: the answer becomes `max(answer, freq(k) + 1)` |
| P7 | reversing the array changes nothing |
| P8 | removing every `k` leaves the most frequent remaining value's count |
| P9 | an all-`k` array answers `n` |
| P10 | asking for an absent value gives the most frequent value's count |
| P11 | shifting every value and `k` by the same amount changes nothing |
| P12 | sorting reaches the P3 upper bound (each source value becomes one block with no `k` inside) |
| P13 | a fresh value at both ends: `max(answer, freq(k) + 1, 2)` |
| P14 | doubling the array lands between `answer + freq(k)` and `2 * answer` |
| P15 | the arms agree |

All 27,028 checks pass: `1500 cases: checksum
448658978, 27028 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 arrays from the
LCG, each 25000 values in 1..5 with `k` in 1..5
drawn first, so source values compete and copies
of `k` are lost inside converting subarrays,
folding each answer into the checksum. Every
implementation prints
`200 queries: checksum 906230866`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 2.1 with sibling katas running, so
the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
84 ms, Rust 92 ms, C 102 ms, Python 6.12 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
