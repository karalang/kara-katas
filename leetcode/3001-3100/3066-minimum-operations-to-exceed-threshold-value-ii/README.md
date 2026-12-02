# 3066. Minimum Operations to Exceed Threshold Value II

You are given a **0-indexed** integer array `nums`, and an integer `k`.

In one operation, you will:

- Take the two smallest integers `x` and `y` in `nums`.
- Remove `x` and `y` from `nums`.
- Add `min(x, y) * 2 + max(x, y)` anywhere in the array.

**Note** that you can only apply the described operation if `nums`
contains at least two elements.

Return *the **minimum** number of operations needed so that all
elements of the array are greater than or equal to* `k`.

```
nums = [2, 11, 10, 1, 3], k = 10  ->  2
nums = [1, 1, 2, 4, 9], k = 20    ->  4
```

**Constraints:** `2 <= nums.length <= 2 * 10^5`; `1 <= nums[i] <= 10^9`;
`1 <= k <= 10^9`; the input is generated such that an answer always
exists.

The values made can pass `i32`: the arms keep everything in `i64`, and
the solution arm widens to `i64` before it merges.

## Approaches

| file | mechanism |
|---|---|
| `merge.kara` ★ | the values in a `PriorityQueue`, smallest first; while the smallest is below k, the two smallest come out and 2x + y goes in. Every operation is forced, so counting them is the answer. O(n log n) |
| `merge_queues.kara` | two queues: the values sorted, and each value made pushed to the back of a `VecDeque`; the values made never decrease, so the smallest left is at the front of one queue or the other. O(n log n) for the sort, O(n) after |
| `merge_counts.kara` | a multiset: the values counted in a `SortedMap`, the smallest taken off by `first()`, its count lowered or its key removed. O(n log n) |
| `merge_negated.kara` | `PriorityQueue.max_first()` over the negated values, so the largest negation is the smallest value. O(n log n) |
| `merge_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BinaryHeap<Reverse<i64>>` collected from the values widened to `i64`, two popped at once with `if let (Some(Reverse(x)), Some(Reverse(y)))`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 200000
ones, LeetCode's most, with k = 10^5, and 200000 values from 10^9 down
to 10^9 - 199999 with k = 10^9, where the 199999 values below k go
two to an operation; then the total and a checksum over 5000 random arrays of 2
to 100 values from 1 up to 5, 100 or 10^9, k up to three times the top
and never past the values' sum, which the last value left always
reaches. `merge.py` mirrors the ★ arm with `heapq` and its output is
byte-identical.

```
2 4
199903 100000
5000 random lists: 122177 operations, checksum 956236606
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the operations played out on a plain list, the two
smallest found by a scan and removed, `min(x, y) * 2 + max(x, y)`
pushed, until no value is below k. It draws 2000 random arrays of 2 to
8 values from 1 up to 3, 6 or 20, k up to three times the top and never
past the values' sum, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | every value and k doubled: the same answer |
| P4 | at least half and at most all of the values below k, since each operation takes one or two of them away for good |
| P5 | k equal to the smallest value: no operation |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 5228 operations: checksum
509219944, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading that plays the operations out over
the same arrays gives the same total and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the larger value doubled, not the smaller | P1 108, P6 108 |
| M2 | ★: a smallest value equal to k merged too | P1 483, P4 227, P5 2000, P6 483 |
| M3 | queues: each value made put at the front of its queue | P1 659, P6 659 |
| M4 | queues: a smallest value equal to k merged too | P1 483, P4 227, P5 2000, P6 483 |
| M5 | counts: each value made counted twice | P1 797, P4 129, P6 797 |
| M6 | counts: a smallest value equal to k merged too | P1 483, P4 227, P5 2000, P6 483 |
| M7 | negated: the larger value doubled, not the smaller | P1 108, P6 108 |
| M8 | negated: the negations kept smallest first | P1 1624, P4 1614, P6 1624 |
| M9 | solution: the larger value doubled, not the smaller | P1 108, P6 108 |
| M10 | solution: the loop stopped with two values left | P1 666, P4 336, P6 666 |

## Benchmarks

The bench builds 2000 arrays of 1000 values up to 10^6, each with a k
up to 3 * 10^6, all first, then answers each 3 times, k raised by one a
round, by the ★ arm in all five languages: a binary min-heap filled one
push at a time, Kāra's `PriorityQueue`, Rust's `BinaryHeap<Reverse>`,
Python's `heapq`, and the same sift up and down written out in C and
Go. Every implementation prints `2000 arrays of 1000 values, 3 rounds:
checksum 291580675`.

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

The two-queue arm first named its queue `Deque`; the check refused it
(E0104) and asked "did you mean 'VecDeque'?", which it is. The other
three of my own checked clean as written: `*heap.peek().unwrap() < k`,
`-*heap.peek().unwrap()` on a largest-first queue, and `let (value,
count) = counts.first().unwrap();` read out of a `SortedMap` with
`*value` and `*count`.

LeetCode's Rust template took 29 `karac fix` edits in one run, the
glue included: `use std::cmp::Reverse` became `import std.cmp.Reverse`
and the `BinaryHeap` import went; `struct Solution {}` came for the
`impl`; the `BinaryHeap<Reverse<i64>>` that `collect()` built became
`PriorityQueue.max_first_from(..collect())` of `PriorityQueue[Reverse[i64]]`;
`Reverse(v)` and the patterns `Some(Reverse(x))` became `Reverse {
value: .. }`, and `.0` became `.value`; `&&` became `and`; `k as i64`,
a lossless widening, was dropped, as was the glue's final `as i64`; the
`Vec<i32>` parameter that `into_iter()` consumes became `own
Vec[i32]`. The `if let` over a tuple of two `pop()`s passed as written.
