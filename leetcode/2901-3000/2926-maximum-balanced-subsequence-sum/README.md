# 2926. Maximum Balanced Subsequence Sum

You are given a **0-indexed** integer array `nums`. A subsequence of
`nums` of length `k` with indices `i0 < i1 < ... < ik-1` is
**balanced** if `nums[ij] - nums[ij-1] >= ij - ij-1` for every `j` in
`[1, k - 1]`. A subsequence of length 1 is balanced.

Return *an integer denoting the **maximum** possible **sum of
elements** in a **balanced** subsequence of* `nums`.

```
nums = [3, 3, 5, 6]  ->  14   (indices 0, 2, 3)
nums = [5, -1, -3, 8] -> 13   (indices 0, 3)
nums = [-2, -1]      ->  -1
```

**Constraints:** `1 <= nums.length <= 10^5`; `-10^9 <= nums[i] <=
10^9`.

The condition `nums[j] - nums[i] >= j - i` is `nums[i] - i <= nums[j] -
j`: a subsequence is balanced exactly when its keys `nums[i] - i` never
fall. A positive number only ever helps, so with any positive number the
answer is the best sum of a non-falling run of keys over the positive
numbers, and with none it is the largest number alone.

## Approaches

| file | mechanism |
|---|---|
| `balanced.kara` ★ | the keys sorted and deduplicated, each positive number's rank found with `partition_point`; the best sum ending at `i` is `nums[i]` plus the best one ending at a key no larger, read from a prefix-maximum Fenwick tree over the ranks and written back. O(n log n) |
| `balanced_stairs.kara` | a `SortedMap` from key to the best sum ending at it, kept as a staircase: every entry above a new key that its sum already matches is removed, so sums rise with keys and the best before a key is its `floor`. O(n log n) |
| `balanced_offline.kara` | offline by key: the positive numbers taken in order of `(nums[i] - i, i)` with `sort_by_key`, so every earlier one with a key no larger is already in, and a prefix-maximum Fenwick tree over positions gives the best sum ending before `i`. O(n log n) |
| `balanced_segment.kara` | a recursive segment tree over the keys' ranks as a `struct` with `mut ref self` methods; the ranks from a `SortedSet` of the keys numbered in order into a `Map`. O(n log n) |
| `balanced_solution.kara` | a Rust solution as LeetCode's Rust users write it: the keys sorted and deduplicated, `binary_search(&k).unwrap()` for the rank, a Fenwick tree in a `Vec<i64>` walked with `j & (!j + 1)`, `i32` numbers widened to `i64`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers of 10^9 and 10^5 of -10^9, LeetCode's most; then a checksum of
2003 random arrays, 2000 of 1 to 300 numbers and 3 of 10^5, from -bound
to bound for a bound of 10, 1000 or 10^9, a third flat and the rest
rising by 1 or 2 with their index. `balanced.py` mirrors the ★ arm and
its output is byte-identical.

```
14 13 -1
1000000000 -1000000000
2003 random arrays: checksum 243643801
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every nonempty set of indices tried, kept when each
step from one taken index to the next rises in value at least as far as
it moves along, and the largest sum kept. It draws 1800 random arrays
of 1 to 12 numbers from -20 to 20, a third flat and the rest rising by
1 or 2 with their index, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -10^9 put first, or appended last: the same answer |
| P3 | each number raised by 100 times its index, so that every subsequence is balanced: the sum of the positive numbers, or the largest number when none is positive |
| P4 | the answer is at least the largest number and at most the larger of that and the sum of the positive numbers |
| P5 | the answer is at least the answer of each half |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 arrays, 119 negative: checksum 850546187,
54000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python search over the same arrays gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a strictly smaller key only | P1 255, P6 255 |
| M2 | ★: the answer the last sum, not the best | P1 801, P4 598, P5 462, P6 801 |
| M3 | stairs: the steps above never pruned | P1 174, P5 90, P6 174 |
| M4 | stairs: the best before read from the key above | P1 1331, P3 1586, P5 129, P6 1331 |
| M5 | offline: equal keys taken last index first | P1 255, P6 255 |
| M6 | offline: a sum stored one place to the right | P1 644, P3 1586, P6 644 |
| M7 | segment: the prefix stops before the key itself | P1 75, P2 55, P5 12, P6 75 |
| M8 | segment: the rank map skips the smallest key | P1 31, P2 31, P5 59, P6 31 |
| M9 | solution: the read keeps only the last node | P1 620, P2 731, P3 1048, P5 267, P6 620 |
| M10 | solution: the update walk stops one short | P1 425, P2 693, P3 824, P5 78, P6 425 |

## Benchmarks

The bench draws 30 arrays of 10^5 numbers, LeetCode's most, from -bound
to bound for a bound of 1000 or 10^9, a third flat and the rest rising
by 1 or 2 with their index, all first, then answers each 3 times by the
★ arm in all five languages; the C mirror finds a rank with its own
upper-bound search. Every implementation prints `30 arrays of 100000, 3
rounds: checksum 833961406`.

BENCHTAB

## Verification

All five arms print the same output as `balanced.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The ★ arm found the rank the way Rust does, `match
sorted.binary_search(keys[i]) { Ok(at) => at + 1, Err(at) => at + 1 }`.
The check refused it (E0200): Kāra's `binary_search` gives an
`Option[i64]`, not a `Result`. Its fix rewrote the match through
`partition_point`, keeping both arms: `at` is the count of keys no
larger, and the `Ok` arm, taken when the key before `at` is the one
sought, reads `let at = at - 1; at + 1`. Every key is in the list, so
both arms give `at`, but the fix cannot know that and the arm keeps the
rewrite as written. The other three arms checked clean as written.

LeetCode's Rust template took 25 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]` and `vec![0i64; m + 1]` `Vec.filled(m + 1, 0)`;
`sort_unstable` became `sort`; the `as i64` widenings of `i32` numbers
and of `usize` indices were dropped as lossless, and `0i64` lost its
suffix; `binary_search(&k)` lost its `&`; `Solution::` took `.`, and
`|&x|` lost its `&`. Each `!j` in the Fenwick walk came out as `~ j`,
with a space: the first pass wrote `not j`, as for a `bool`, and the
next replaced only the `not`. That is kara `B-2026-12-02-207`; the
template keeps the fix's output as written, and runs the same.
