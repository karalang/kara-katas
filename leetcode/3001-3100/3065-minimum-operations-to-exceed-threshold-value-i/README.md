# 3065. Minimum Operations to Exceed Threshold Value I

You are given a **0-indexed** integer array `nums`, and an integer `k`.

In one operation, you can remove one occurrence of the smallest element
of `nums`.

Return *the **minimum** number of operations needed so that all
elements of the array are greater than or equal to* `k`.

```
nums = [2, 11, 10, 1, 3], k = 10  ->  3
nums = [1, 1, 2, 4, 9], k = 1     ->  0
nums = [1, 1, 2, 4, 9], k = 9     ->  4
```

**Constraints:** `1 <= nums.length <= 50`; `1 <= nums[i] <= 10^9`;
`1 <= k <= 10^9`; at least one index `i` has `nums[i] >= k`.

## Approaches

| file | mechanism |
|---|---|
| `ops.kara` ★ | a value below k must go and one at least k never has to, so the answer is the values below k, counted by `filter` and `count`. O(n) |
| `ops_sorted.kara` | the values sorted, and `partition_point` finds where the ones below k end. O(n log n) |
| `ops_heap.kara` | the operations played out: the values in a `PriorityQueue`, smallest first, removed while the smallest is below k. O(n log n) |
| `ops_fold.kara` | a `fold` adding `(v < k) as i64` for each value. O(n) |
| `ops_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.iter().filter(\|&&x\| x < k).count() as i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
values, LeetCode's most, 1 to 49 and then 10^9, with k = 10^9 and,
reversed, with k = 1; then the total and a checksum over 20000 random
arrays of 1 to 50 values from 1 up to 5, 100 or 10^9, k from the same
range and k itself added when no value reaches it. `ops.py` mirrors the
★ arm and its output is byte-identical.

```
3 0 4
49 0
20000 random lists: 237654 operations, checksum 632514717
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the smallest value found by a scan and one copy of it
removed, again and again, until every value left is at least k. It
draws 2000 random arrays of 1 to 8 values from 1 up to 3, 6 or 20, k
from the same range and k added when no value reaches it, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | 5 added to every value and to k: the same answer |
| P4 | k added at the end: the same answer |
| P5 | a 1 added at the end: one more operation when k > 1, the same when k = 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 3853 operations: checksum
902041356, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading that plays the removals out over the
same arrays gives the same total and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: values equal to k counted too | P1 1319, P4 2000, P5 345, P6 1319 |
| M2 | ★: the first value never counted | P1 860, P2 895, P6 860 |
| M3 | sorted: the split placed after the values equal to k | P1 1319, P4 2000, P5 345, P6 1319 |
| M4 | sorted: the values never sorted | P1 779, P2 1176, P4 207, P5 1467, P6 779 |
| M5 | heap: a smallest value equal to k removed too | P1 1319, P4 2000, P5 345, P6 1319 |
| M6 | heap: the largest value looked at first | P1 1366, P5 1655, P6 1366 |
| M7 | fold: values equal to k counted too | P1 1319, P4 2000, P5 345, P6 1319 |
| M8 | fold: the count started at 1 | P1 2000, P6 2000 |
| M9 | solution: one operation fewer | P1 2000, P6 2000 |
| M10 | solution: k lowered by one at the call | P1 759, P5 355, P6 759 |

## Benchmarks

The bench builds 20000 arrays of 50 values up to 10^6, LeetCode's
longest, all first, then asks each 20 times by the ★ arm in all five
languages, k raised by 1000 each round so no answer repeats a round's,
every answer folded into the checksum. Every implementation prints
`20000 arrays of 50 values, 20 rounds: checksum 653992899`.

BENCHTAB

## Verification

All five arms print the same output as `ops.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `filter(|v| *v < k)`
on a `Vec`'s `iter()`, `partition_point` on a sorted clone, `while let
Some(smallest) = heap.peek()` with `*smallest`, and a bool cast `(*v <
k) as i64` in a `fold`.

The differential first wrote `for (c, (nums, k)) in
cases.iter().enumerate()` and then `let k = *k;`. The check refused the
`*` (E0209): a tuple pattern in a `for` over a `Vec`'s `iter()` binds
the `i64` part as a copy, so the line went.

LeetCode's Rust template took 10 `karac fix` edits in one run, the glue
included: `struct Solution {}` came for the `impl`; `Vec<i32>` became
`Vec[i32]`; the closure's `|&&x|` became `|x|`, the comparison `x < k`
reading through the reference unchanged; `|&x| x as i32` in the glue
became `|x| x as i32`; `&Vec<i64>` became `ref Vec[i64]`;
`Solution::` became `Solution.`; and the glue's final `as i64`, a
lossless widening, was dropped.
