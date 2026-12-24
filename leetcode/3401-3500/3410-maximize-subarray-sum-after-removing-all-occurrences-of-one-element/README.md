# 3410. Maximize Subarray Sum After Removing All Occurrences of One Element

Given an integer array `nums`, you may perform the
following operation at most once: choose any integer
`x` such that `nums` remains non-empty on removing all
occurrences of `x`, and remove all occurrences of `x`
from the array. Return the maximum subarray sum across
all possible resulting arrays, including the original.

```
nums = [-3, 2, -2, -1, 3, -2, 3]  ->  7
nums = [1, 2, 3, 4]               ->  10
```

In the first example deleting every `-2` gives
`[-3, 2, -1, 3, 3]`, whose best subarray is
`2 + (-1) + 3 + 3 = 7`; doing nothing gives 4. In the
second it is optimal to not perform any operation.

**Constraints:** `1 <= nums.length <= 10^5`;
`-10^6 <= nums[i] <= 10^6`, so the answer needs `i64`
(a whole-array sum reaches `10^11`). Each arm is
`fn max_subarray_sum(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.max_subarray_sum`;
the brute arm as `max_subarray_sum_brute`). The arms
also handle the out-of-constraint empty array,
returning 0. The edge cases that matter are all
negative (the answer is the largest element, since
every subarray is a sum of negatives and deleting a
value can only leave other negatives) and a single
distinct value (deleting it would empty the array, so
the answer is the plain maximum subarray: the whole
array when positive, one element when negative).

Only deleting a negative value can beat doing nothing:
deleting a non-negative `x` removes non-negative terms
from every subarray, so no filtered subarray beats the
corresponding original interval. That sign argument is
what lets the star arm track one adjusted minimum
prefix instead of a candidate per distinct value.

## Approaches

| file | mechanism |
|---|---|
| `maximize_subarray_sum_after_removing_all_occurrences_of_one_element.kara` ★ | one prefix sweep with an adjusted minimum prefix. For a negative `x`, a subarray ending at the current prefix `P` in the `x`-deleted array is `P - count(x) * x - (smallest adjusted prefix before it)`, where the adjusted prefix at `i` is the plain prefix with the `x`'s up to `i` removed. `modified_min` is the minimum of the bracketed quantity over every negative `x` seen so far (and 0, and never above the plain minimum prefix), so `prefix - modified_min` is the best subarray ending here over all choices. Per-value state `(count, stored)` in a `Map` maintains the bracket: after the `k`-th occurrence of `x`, `stored` is `k * x` plus the smallest adjusted prefix before that occurrence, kept exact by `stored = min(stored, min_prefix) + x` because between occurrences the adjusted prefix is the plain prefix shifted by a constant. Folding `count * num` in covers subarrays starting before the first `x`, and seeding the answer with the largest element covers the all-negative and single-distinct-value edges. O(n) time, O(distinct negatives) space |
| `maximize_subarray_sum_after_removing_all_occurrences_of_one_element_solution.kara` | the Solution template's arm: try every choice literally but score each with Kadane's algorithm. Distinct values are collected with a `Set`, the array is filtered once per distinct value (skipping the choice that would empty it), and the best Kadane pass over the original and every filtered array wins. No sign argument -- positive and zero deletions are tried too and simply never win. O(d · n) time for `d` distinct values, O(n) space |
| `maximize_subarray_sum_after_removing_all_occurrences_of_one_element_brute.kara` | enumerate the choices and the subarrays outright: distinct values by a linear `contains` scan (no `Set`), each filtered array built by an explicit push loop (no iterator filter), and its best subarray found by extending a running sum from every start index -- no Kadane state, no prefix minima. O(d · n²) time, O(n) space, so the random cases stay small; the big alternating case has only two distinct values and half-length filtered arrays |
| `differential.kara` | the three arms against an interval-first oracle (for every choice and every interval of the original array, sum the interval with the deleted value left out, keeping it when an element survives), nine more properties |

Idiomatic probing notes. The one gap: there is no
`Vec.unique` for collecting distinct values (probed:
`error[E0236]: no method 'unique' on type 'Vec'`), so
the solution arm collects them with a `Set` plus a
first-seen-order `Vec`, and the brute arm with a
linear `contains` scan. `sort()` followed by `dedup()`
also checks (probed) but would lose first-seen order
and mutate a copy. Everything else probed is there:
`Map[i64, (i64, i64)]` with tuple values destructured
out of `get(...).unwrap_or((0, 0))`, `entry(x).or_insert(0)`,
`Set.new()` with `insert`/`contains`, iterator
`filter` capturing the deleted value
(`nums.iter().filter(|v| *v != x).collect()`),
`nums.iter().max().unwrap_or(0)` and `.sum()`, and
shadowing `let count = count + 1`. One arithmetic
spelling matters here: answers can be negative, and
Kāra's `%` truncates toward zero (probed: `(-7) % 3`
is `-1`), so the harness checksum folds with
`(check * 131 + got).rem_euclid(1000000007)` (probed:
`(-7).rem_euclid(3)` is `2`), matching the Python
mirror's `%`. `karac fmt --check` would collapse the
harness's shown-case list onto one line, exactly as it
would for the neighbouring katas; the list stays in
the pattern's one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[-5]`, `[5]`, `[-1, -1, -1]`,
`[3, 3, 3]`, `[0, 0, 0]`, `[-4, -2, -7]`, `[5, -2, 5]`,
`[1, -1, 1, -1, 1]`, `[10, -5, -5, 10]`,
`[-10, 100, -10, 100]`, `[3, -1, 2, -1, 3]`,
`[4, -1, -2, 4]`, `[-2, -1, 3, 1, 1, 0, -2, -2, 2, 3]`
(where deleting `-2` joins the tail into 10),
`[1000000, -1000000, 1000000]` and
`[-1000000, -1000000]`
(`7 10 0 -5 5 -1 9 0 -2 10 3 20 200 8 7 10 2000000 -1000000`);
a big case of 2000 alternating `5, -3`, where deleting
every `-3` joins a thousand 5s (`big case: 5000`) --
chosen so all three arms can run it: the star sweeps
2000 elements, the solution arm runs three Kadane
passes, and the brute arm enumerates about three
million subarrays across the original and the two
half-length filtered arrays; and 2000 random cases
from the LCG (length 1..12, values from `-m..=m` for
`m` in 1..5, small enough for the brute arm to
enumerate, with frequent repeats of the negative
values whose deletion is in play)
(`2000 random cases: checksum 843859586`). The
checksum folds each answer in as
`check = (check * 131 + got).rem_euclid(1000000007)`.
`maximize_subarray_sum_after_removing_all_occurrences_of_one_element.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
an interval-first oracle: for every choice (delete
nothing, or one distinct value `x`) and every interval
`[l, r]` of the original array, sum the interval with
the `x`'s left out and keep it when at least one
element survives. No arm enumerates intervals of the
original array: the star folds prefix minima, the
solution arm filters then runs Kadane, and the brute
enumerates subarrays of each filtered array. 1500
random cases from the LCG (length 1..12, values from
`-m..=m` for `m` in 1..5).

| | property |
|---|---|
| P1 | the three arms equal the interval oracle |
| P2 | bounds: at least the largest element, at most the sum of the positives (or the largest element when there are none) |
| P3 | reversal invariance |
| P4 | scaling every value by 3 scales the answer by 3 |
| P5 | appending a zero gives `max(answer, 0)` |
| P6 | constant arrays: all `-3` answers `-3`, all `4` answers `4n` |
| P7 | at least the plain Kadane answer; on absolute values the answer is the whole sum |
| P8 | appending a fresh negative `-7` changes nothing |
| P9 | prepending a fresh negative `-7` changes nothing |
| P10 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
745114774, 24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 40 queries from the LCG,
each of length 100000 (the constraint maximum) with
values in -100..100, so about half the elements are
negative candidates whose per-value `Map` state is
updated, folding each answer into the checksum. Every
implementation prints `40 queries: checksum 437495718`;
that sink was verified identical across the Kara, Rust,
C and Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.5 at the start and 1.35 at the end, with
sibling katas benching on the same VM, so the medians
are soft), one warmup run then medians of 5 runs:
Kara 140 ms, Rust 94 ms, C 70 ms, and Python 3.7 s
(median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
