# 3134. Find the Median of the Uniqueness Array

You are given an integer array `nums`. The uniqueness array of `nums` is
the sorted array that contains the number of distinct elements of all
the subarrays of `nums`. Return the median of the uniqueness array; when
there are two choices for a median, the smaller of the two is taken.

```
nums = [1, 2, 3]         ->  1    [1, 1, 1, 2, 2, 3]
nums = [3, 4, 3, 4, 5]   ->  2
nums = [4, 3, 5, 4]      ->  2
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`.

## Approaches

The uniqueness array has `total = n(n + 1)/2` entries, and the median is
the one at sorted place `(total - 1)/2`: the least `k` with more than
`(total - 1)/2` subarrays of at most `k` distinct values.

| file | mechanism |
|---|---|
| `median.kara` ★ | binary search on `k`, each step counting the subarrays of at most `k` distinct values with a sliding window over a `Map` of counts: `entry().or_insert()` on the way in, `remove` when a count reaches zero on the way out. O(n log n) |
| `median_array.kara` | the ★ search with the values renumbered 0 to `m - 1` through a `SortedMap` filled by `iter_mut`, so the window's counts live in a `Vec` and the distinct count is kept by hand. O(n log n) |
| `median_tally.kara` | every subarray's distinct count found by growing each start's subarray over a `Set`, tallied by count, and the tally walked to the median place. O(n^2) |
| `median_climb.kara` | `k` climbs from 1 until the count passes the place; each count is a window over a `Map` from value to the last place it was seen, a value dropping out when the start passes its last place. O(n times the median) |
| `median_solution.kara` | a Rust solution as LeetCode's Rust users write it: binary search on the answer with a `check` closure that slides a window over a `HashMap<i32, i32>`, `usize` indices and an `i64` count; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 2000
values of 1 to 300; then 2000 random arrays of 1 to 30 values of 1 to 1,
2, 5 or 30, the medians summed and folded into a checksum. `median.py`
mirrors the ★ arm, and its output is byte-identical.

```
1 2 2
254
2000 random arrays: median sum 5291, checksum 548408401
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray's distinct values are put in a `Set`,
the counts listed and sorted, and the middle one (the smaller of two
middles) is the answer. It draws 2000 random arrays of 1 to 12 values
of 1 to 1, 2, 4 or 12, all before any arm answers.

| | property |
|---|---|
| P1 | the median is the literal reading's |
| P2 | the array reversed: the same median |
| P3 | every value `v` renamed `7 v + 3`: the same median |
| P4 | the median is at least 1 and at most the number of distinct values |
| P5 | `n` different values: the median of the subarrays' lengths, the least `k` with more than `(total - 1)/2` subarrays of length at most `k` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, median sum 3366: checksum
67839829, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `len(set(...))`
of every slice sorted and indexed in the middle, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Two first mutants stopped the differential with
a runtime error under both backends and were swapped for the M3 and M5
listed below: the array arm with the distinct count never lowered ran
its window's start off the end (index out of bounds), and the tally arm
with every count tallied one low never reached the median place (its own
panic).

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the search stops at the place itself, one too early | P1 144, P5 486, P6 144 |
| M2 | ★: the window holds one distinct value too many | P1 1001, P5 1508, P6 1001 |
| M3 | array: the search never reaches the count of all distinct values | P1 293, P6 293 |
| M4 | array: two neighbouring values renumbered alike | P1 629, P5 1162, P6 629 |
| M5 | tally: one Set kept across every start | P1 1038, P5 1846, P6 1038 |
| M6 | tally: the walk stops at the place itself | P1 144, P5 486, P6 144 |
| M7 | climb: the climb starts at 2 | P1 999, P4 669, P5 492, P6 999 |
| M8 | climb: the climb stops one subarray short of the place | P1 144, P5 486, P6 144 |
| M9 | solution: half the subarrays needed, rounded down | P1 46, P5 147, P6 46 |
| M10 | solution: each window counted one subarray short | P1 994, P4 81, P5 1846, P6 994 |

## Benchmarks

The bench runs the ★ arm on ten arrays of 100000 values, the
constraints' longest, of 1 to 10, 30, 100, 300, 1000, 3000, 10000,
30000 and 100000 (twice), all drawn before any is answered, in all five
languages. Rust and Go use their standard hash maps; C has none, so its
window counts live in an open-addressing table with linear probing and
backward-shift deletion. Every implementation prints `10 arrays of
100000 values: checksum 163533832`.

BENCHTAB

## Verification

All five arms print the same output as `median.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ and array arms first wrote the search bounds Rust's way, `let (mut
low, mut high) = (1, n);`. `karac check` refuses `mut` inside a pattern
with E0001 and says `mut` goes before the whole pattern, and `karac fix`
rewrote both as `let mut (low, high) = (1, n);`. The tally and climb
arms and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 23 fixes; a second run found nothing left. `use
std::collections::HashMap;` became `struct Solution {}`; `Vec<i32>`
became `Vec[i32]` and `HashMap<i32, i32>` with `HashMap::new()` became
`Map[i32, i32]` with `Map.new()`; the closure's `|k: usize| -> bool`
became `|k: i64|`; the `as i64` casts on `total` and on the window's
length were dropped; `get_mut(&nums[l])` and `remove(&nums[l])` lost
their `&`; `let (mut lo, mut hi)` became `let mut (lo, hi)`; and in the
glue `|&x|` became `|x|`, `Solution::` became `Solution.` and the `as
i64` on the result was dropped. The `as i32` casts were kept as
written.
