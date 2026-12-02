# 2945. Find Maximum Non-decreasing Array Length

You are given a **0-indexed** integer array `nums`.

You can perform any number of operations, where each operation involves
selecting a **subarray** of the array and replacing it with the **sum**
of its elements. For example, if the given array is `[1, 3, 5, 6]` and
you select subarray `[3, 5]` the array will convert to `[1, 8, 6]`.

Return *the* ***maximum*** *length of a* ***non-decreasing*** *array
that can be made after applying operations.*

A **subarray** is a contiguous **non-empty** sequence of elements
within an array.

```
nums = [5, 2, 2]     ->  1
nums = [1, 2, 3, 4]  ->  4
nums = [4, 3, 2, 6]  ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^5`.

Every final array is a cut of `nums` into consecutive pieces, each
replaced by its sum, so the question is the most pieces whose sums
never fall. With prefix sums `pre`, a piece ending at `i` may follow
one ending at `j` when `pre[i] - pre[j] >= last[j]`, that is when
`pre[j] + last[j] <= pre[i]`; the latest such `j` has the most pieces
and the smallest last piece, so it is always the one to take.

## Approaches

| file | mechanism |
|---|---|
| `merge.kara` ★ | the candidate ends kept in a `VecDeque` with rising reach `pre[j] + last[j]`: the front advanced while the next one still fits under `pre[i]`, since `pre` only rises; a new end drops every candidate at the back that reaches no less. O(n) |
| `merge_search.kara` | the same candidates on a stack, nothing taken from the bottom: the latest that fits found by `partition_point`. O(n log n) |
| `merge_sorted.kara` | the candidates in a `SortedMap` from reach to end, pruned the same way with `last` and `pop_last` so that it rises in both, the best end the `floor` of `pre[i]`. O(n log n) |
| `merge_scan.kara` | no structure: the earlier ends scanned from `i - 1` down, the first that fits taken. It walks back about one piece. O(n^2) at worst |
| `merge_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i64` prefix sums over `usize` indices, a `VecDeque<usize>`, and `while let Some(&b) = q.back()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, at random up to 10^5, then falling from 10^5
to 1; then a length total and a checksum over 2000 random cases of 1 to
300 numbers up to 3, 100 or 10^5. `merge.py` mirrors the ★ arm and its
output is byte-identical.

```
1 4 3
642 374
2000 random cases: length total 45938, checksum 163327079
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to cut the array into consecutive pieces,
each piece replaced by its sum, kept when the sums never fall, and the
most pieces of any kept cut. It draws 1000 random cases of 1 to 12
numbers up to 3, 20 or 1000, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every number tripled: the same answer |
| P3 | the sum of all put last: one more |
| P4 | the first two numbers joined into one: no more |
| P5 | the answer is from 1 to the length, and the length when the array never falls |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, length total 3517: checksum
193283771, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the statement over the same
cases gives the same total and checksum. On a failure it prints the
first ten and then the count by property.

A first draft of P4 also said the joined array loses at most one
piece. The differential refused it on all five arms at once: joining
the first two can force a larger first piece and lose several, as
`[218, 644, 260, 277, 279, 716, 344, 418]` does.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a beaten candidate never dropped from the back | P1 39, P6 39 |
| M2 | ★: the last piece taken as empty | P1 827, P6 827 |
| M3 | search: the bottom candidate always taken | P1 885, P3 1000, P5 100, P6 885 |
| M4 | search: a piece no larger than the last refused | P1 255, P3 73, P5 43, P6 255 |
| M5 | sorted: the floor taken strictly below | P1 255, P3 73, P5 43, P6 255 |
| M6 | sorted: a beaten entry never dropped | P1 61, P3 42, P6 61 |
| M7 | scan: a piece equal to the last refused | P1 255, P3 73, P5 43, P6 255 |
| M8 | scan: the last piece taken as its last number | P1 525, P6 525 |
| M9 | solution: one candidate too many kept at the front | P1 461, P3 391, P5 100, P6 461 |
| M10 | solution: each end one more than the end before | P1 827, P6 827 |

## Benchmarks

The bench draws 50 arrays of 10^5 numbers, LeetCode's most, up to
10^5, all first, then answers each 4 times by the ★ arm in all five
languages: C and Go keep the deque as an array with a moving head,
Rust as a `VecDeque`. Every implementation prints `50 arrays of 100000
numbers, 4 rounds: checksum 534804180`.

BENCHTAB

## Verification

All five arms print the same output as `merge.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: the `VecDeque` index
`candidates[1]`, `partition_point` with a closure over the reach table,
and `SortedMap.floor` and `pop_last` all behaved as Rust's do.

LeetCode's Rust template took 23 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`, and the
`use std::collections::VecDeque;` went, the type being in scope;
`Vec<..>` and `VecDeque<..>` became `Vec[..]` and `VecDeque[..]`;
`vec![0i64; n + 1]` became `Vec.filled(n + 1, 0)`; `&&` became `and`;
`while let Some(&b) = q.back()` became `while let Some(b) =
q.back().cloned()`; the `as i64` widenings of an `i32` were dropped as
lossless; `Solution::` took `.`, and the `|&x|` lost its `&`.
