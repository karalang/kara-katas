# 2909. Minimum Sum of Mountain Triplets II

You are given a **0-indexed** array `nums` of integers.

A triplet of indices `(i, j, k)` is a **mountain** if:

- `i < j < k`
- `nums[i] < nums[j]` and `nums[k] < nums[j]`

Return *the **minimum possible sum** of a mountain triplet of* `nums`.
*If no such triplet exists, return* `-1`.

```
nums = [8, 6, 1, 5, 3]      ->  9
nums = [5, 4, 8, 7, 10, 2]  ->  13
nums = [6, 5, 4, 3, 4, 5]   ->  -1
```

**Constraints:** `3 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^8`.

This is #2908 with the limits raised from 50 numbers to 10^5, so the
O(n³) search of that kata is out and every arm here is O(n) or
O(n log n).

## Approaches

| file | mechanism |
|---|---|
| `mountain.kara` ★ | the best mountain with peak `j` uses the smallest number before it and the smallest after it. The smallest after each index is a table built from the back; one sweep forward carries the smallest so far. O(n) |
| `mountain_tables.kara` | both sides as tables built by iterator chains: the running minimum from the front by `scan`, the one from the back by `scan` over the numbers reversed and reversed back, the peaks' sums as one `filter_map` and `min`. O(n), three passes |
| `mountain_sorted.kara` | the right side as a multiset: a `SortedMap` from each number after the peak to its count, the peak's own number taken out as the sweep reaches it, its `first` key the smallest on the right. O(n log n) |
| `mountain_segments.kara` | a segment tree of range minimums in an array of 2n slots, asked for each peak's two sides as ranges. O(n log n) |
| `mountain_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `suf` vector of suffix minimums from `vec![i32::MAX; n + 1]`, a running `pre`, `usize` indices, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, rising to 10^8 and falling again, and falling
to 1 and rising again; then how many of 3005 random cases have no
mountain, the total of the rest and a checksum: 3000 cases of 3 to 1000
numbers and 5 of 10^5, from 1 to a random bound up to 10^8.
`mountain.py` mirrors the ★ arm and its output is byte-identical.

```
9 13 -1
150003000 -1
3005 random cases: 2 with no mountain, sums total 5766594763, checksum 714656428
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the sum of every mountain triplet collected, and the
smallest taken after a sort. It draws 2000 random cases of 3 to 50
numbers, half from 1 to a bound up to 50 so that ties are common, half
to a bound up to 10^8, all before any arm answers; the literal reading
is O(n³), so the cases stay small.

| | property |
|---|---|
| P1 | the answer equals the literal reading |
| P2 | every number one larger: the answer 3 larger, or still -1 |
| P3 | the numbers reversed: the same answer |
| P4 | every number doubled: the answer doubled, or still -1 |
| P5 | a peak is above the smallest number, so the answer is -1 or at least 3 times the smallest number plus 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 77 with no mountain: checksum
276590513, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the table keeps the largest | P1 1923, P6 1923 |
| M2 | ★: the running smallest seeded with the first peak | P1 240, P3 414, P6 240 |
| M3 | tables: the right side read from before the peak | P1 457, P3 764, P6 457 |
| M4 | tables: the back table left reversed | P1 1147, P3 1449, P6 1147 |
| M5 | sorted: the peak never taken out of the right side | P1 1114, P3 1427, P6 1114 |
| M6 | sorted: the right side read from its largest | P1 1819, P3 1839, P6 1819 |
| M7 | segments: the left range skips the first number | P1 240, P3 414, P6 240 |
| M8 | segments: a node takes only its left child | P1 1535, P3 1607, P6 1535 |
| M9 | solution: the second number never a peak | P1 259, P3 432, P6 259 |
| M10 | solution: the first peak's left side skipped | P1 240, P3 414, P6 240 |

## Benchmarks

The bench draws 100 cases of 10^5 numbers, LeetCode's most, from 1 to a
random bound up to 10^8, all first, then answers each 5 times by the ★
arm in all five languages. Every implementation prints `100 cases of
100000, 5 rounds: sums total 1673920, checksum 335627142`.

BENCHTAB

## Verification

All five arms print the same output as `mountain.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The segment-tree arm first built its tree with `MinTree.new(nums.clone())`.
The check warned that the clone copies `nums` for a parameter that only
borrows it (a bare parameter borrows, core semantics §4.1), and its fix
passed `nums` itself. The other arms checked clean as written.

LeetCode's Rust template took 13 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![i32::MAX; n + 1]` became `Vec.filled(n + 1,
i32.MAX)`; `i32::MAX` became `i32.MAX`; `&&` became `and`; `Solution::`
took `.`; the `|&x|` lost its `&`, and the `as i64` that widens the
`i32` answer was dropped as lossless.
