# 1818. Minimum Absolute Sum Difference

You are given two positive integer arrays `nums1` and `nums2`, both of length `n`. The absolute sum difference of `nums1` and `nums2` is the sum of `|nums1[i] - nums2[i]|` over every `0 <= i < n`. You can replace at most one element of `nums1` with any other element of `nums1` to minimize the absolute sum difference. Return the minimum absolute sum difference after replacing at most one element of `nums1`. Since the answer may be large, return it modulo `10^9 + 7`.

```
nums1 = [1,7,5],           nums2 = [2,3,5]            ->  3
nums1 = [2,4,6,8,10],      nums2 = [2,4,6,8,10]       ->  0
nums1 = [1,10,4,4,2,7],    nums2 = [9,3,5,1,7,4]      ->  20
```

**Constraints:** `n == nums1.length == nums2.length`, `1 <= n <= 10^5`, `1 <= nums1[i], nums2[i] <= 10^5`.

The arms are `fn min_absolute_sum_diff(nums1: Vec[i64], nums2: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_absolute_sum_diff.kara` ★ | the replacement for each position is the element of `nums1` nearest its `nums2` value, found by `partition_point` in a sorted copy, and the answer is the sum less the most any one replacement saves. O(n log n) |
| `min_absolute_sum_diff_nearest.kara` | no search: a table over the values, up to the largest, holds for every value the nearest element of `nums1` at or below it and at or above it, filled by one walk up and one walk down. O(n + V), V the largest value |
| `min_absolute_sum_diff_sweep.kara` | one sweep: the positions visited in order of their `nums2` value, so the place of that value in the sorted `nums1` only moves up, and one pointer finds every nearest element. O(n log n) |
| `min_absolute_sum_diff_set.kara` | the elements of `nums1` in a `SortedSet`, and each position's nearest element its `nums2` value's `floor` or `ceiling` there. O(n log n) |
| `min_absolute_sum_diff_solution.kara` | a Rust solution as LeetCode's Rust users write it (`sort_unstable`, then `match sorted.binary_search(&b) { Ok(i) => i, Err(i) => i }` for the place of each value), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples; four edges, one element, every element of `nums1` alike so nothing can be gained, the best replacement found on both sides, and a replacement that only ties (`2 8 97 4`); the constraints' most, 10^5 elements at the two ends of the range, so the sum passes the modulus, and 1 to 10^5 against it reversed (`the most: 999899937 999899973`); and 3000 random cases of 1 to 12 elements from 1 to 20 (`3000 random cases: checksum 652137705`). `min_absolute_sum_diff.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, nearest and sweep arms and the harness check clean as first written. The nearest arm was first written with a table over every value to 10^5, which the 3000 random cases paid for at each call; it now stops at the largest value given. The set arm asks the `SortedSet` for `values.floor(b)` and `values.ceiling(b)`, as `SortedMap` spells them, and check refused both: "no method 'floor' on type 'SortedSet'". That was B-2026-12-02-1 in the compiler's bug ledger, found first by kata 1847 and fixed for this one: `SortedSet` now has `floor`, `ceiling`, `lower` and `higher`, each lending the element it finds, as `min` and `max` do. The Rust solution takes 21 fixes by `karac fix`'s count, and its diff is: `struct Solution {}` added above the `impl`; `Vec<i32>` to `Vec[i32]`; `sort_unstable()` to `sort()`; the `match` on `binary_search(&b)`, whose `Err` carries the place a missing value would go, to a block that takes `partition_point(|y| y <= b)` and steps back one place when the value before it is `b`, as `Ok` gives the place of a value present; `sum += diff as i64` and `sum - max_gain as i64` to `sum += diff` and `sum - max_gain`, an `i32` widening to `i64` without a cast; `Solution::` to `Solution.` at the harness's 10 calls; and the harness's `as i64` on the result taken off. The solution takes `Vec[i32]`s, so its harness builds them so. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: the sum with no element replaced, and with each element of `nums1` replaced by each element of `nums1` in turn, the least of them all, modulo `10^9 + 7`. It runs 2000 random cases of 1 to 10 elements from 1 to 30, moved near the largest value, 10^5, in a quarter of them. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is at most the sum with nothing replaced, and not below zero |
| P3 | the positions in reverse order give the same answer |
| P4 | every element moved up by 7 gives the same answer |
| P5 | a position whose two values are an element of `nums1` already changes nothing |
| P6 | the ★ arm's answer |

It checks clean as first written but for the set arm's two calls above. All 60,000 checks pass on every arm: `2000 cases: checksum 915432738, 60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the element below never looked at when it is the first | P1 113, P5 28, P6 452 |
| M2 | ★: each position's saving taken in place of the most so far | P1 1269, P3 1567, P5 1472, P6 5076 |
| M3 | nearest: the table's walk down run upward | P1 1649, P2 225, P6 1649 |
| M4 | nearest: the distance to the element below counted one too many | P1 607, P6 607 |
| M5 | sweep: the positions visited in order of their `nums1` value | P1 1326, P2 43, P3 34, P5 26, P6 1326 |
| M6 | sweep: the element below not looked at once the pointer is past the end | P1 377, P6 377 |
| M7 | set: the distance to the `ceiling` counted one too many | P1 592, P6 592 |
| M8 | set: the `floor` looked for at half the value | P1 548, P4 102, P6 548 |
| M9 | solution: the distance measured from the `nums1` value | P1 1128, P5 73, P6 1128 |
| M10 | solution: the most saved added to the sum, not taken off | P1 1755, P2 1755, P6 1755 |

## Benchmarks

The bench builds two lists of 10^5 values from 1 to 10^5 once and makes 100 calls of the ★ arm on runs of their first 50000 to 99999 positions, each run's length drawn from the checksum so far. Each call copies its run into two new lists, as the arm takes `Vec`s. The C mirror sorts with `qsort` and searches by hand; Rust uses `partition_point` and Go `sort.Search`. It checks clean as first written. Every implementation prints `100 calls: checksum 334466564`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.26 s against Rust's 0.35 s (0.35 s with overflow checks on), C's 1.61 s and Go's 1.32 s; Python takes 5.9 s.
