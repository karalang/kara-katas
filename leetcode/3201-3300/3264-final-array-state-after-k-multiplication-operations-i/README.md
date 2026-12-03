# 3264. Final Array State After K Multiplication Operations I

You are given an integer array `nums`, an integer `k`, and an integer
`multiplier`. You need to perform `k` operations on `nums`. In each
operation, find the minimum value `x` in `nums`; if there are multiple
occurrences of the minimum value, select the one that appears first.
Replace the selected minimum value `x` with `x * multiplier`. Return an
integer array denoting the final state of `nums` after performing all
`k` operations.

```
nums = [2, 1, 3, 5, 6], k = 5, multiplier = 2  ->  [8, 4, 6, 5, 6]
nums = [1, 2], k = 3, multiplier = 4           ->  [16, 8]
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`, `1
<= k <= 10`, `1 <= multiplier <= 5`.

## Approaches

Each operation multiplies the element that comes first in the order of
(value, index), so any structure that keeps that order answers it.

| file | mechanism |
|---|---|
| `state.kara` ★ | the operations as stated: `k` scans for the first smallest value. O(n k) |
| `state_heap.kara` | a `PriorityQueue` of (value, index), smallest first: pop the front, multiply it, push it back; the final state read back from the queue's elements. O(n + k log n) |
| `state_sorted.kara` | a `SortedSet` of (value, index): `pop_first`, multiply, insert. O(n log n + k log n) |
| `state_order.kara` | the indices kept sorted by (value, index); after a multiply the front index can only move back, so it is carried back as one step of an insertion sort. O(n log n + k n) |
| `state_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` and `nums.iter().enumerate().min_by_key(|&(i, &x)| (x, i))` for each operation; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and three
more (a multiplier of 1, ties broken by the first index, and one value
taking every turn), one line each; the constraints' most (100 values of
100 with `k = 10` and multiplier 5, and 100 random values with
multipliers 2 and 5), each final state folded to a hash, on one line;
then 3000 random arrays of 1 to 100 values from 1 to 100, `k` from 1
to 10 and a multiplier from 1 to 5, folded into a sum and a checksum.
`state.py` mirrors the ★ arm, and its output is byte-identical.

```
[8, 4, 6, 5, 6]
[16, 8]
[3, 1, 2]
[45, 45, 15, 15]
[256, 400]
277473643 609887743 653409652
3000 random arrays: value sum 89553984, checksum 230163808
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `k` times, the minimum value found with `min`, its
first occurrence with `position`, and that element multiplied. It draws
2000 random arrays of 1 to 8 values from 1 to 6, so that ties are
common, with `k` from 1 to 10 and a multiplier from 1 to 5, all before
any arm answers.

| | property |
|---|---|
| P1 | the final state is the literal reading's |
| P2 | each value is its start times a power of the multiplier, and with a multiplier over 1 the powers add up to `k` |
| P3 | a multiplier of 1: nothing changes |
| P4 | every value multiplied by 7: the final state multiplied by 7 |
| P5 | one more operation on the final state: the state after `k + 1` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, value sum 260744659: checksum 346137009, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, with `list.index(min(..))`, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last smallest value taken on a tie | P1 534, P6 534 |
| M2 | ★: index 1 never looked at | P1 1133, P6 1133 |
| M3 | heap: the queue popping its largest first | P1 1428, P6 1428 |
| M4 | heap: the multiplier added, not multiplied | P1 1987, P2 1987, P3 2000, P4 2000, P6 1987 |
| M5 | sorted: the largest pair taken out | P1 1428, P6 1428 |
| M6 | sorted: every pair inserted with index 0 | P1 1609, P2 1545, P3 1174, P5 1375, P6 1609 |
| M7 | order: ties ordered by the later index first | P1 225, P5 364, P6 225 |
| M8 | order: the multiplied index carried back past smaller values only | P1 270, P5 258, P6 270 |
| M9 | solution: the last smallest value taken on a tie | P1 534, P6 534 |
| M10 | solution: the multiplier added, not multiplied | P1 1987, P2 1987, P3 2000, P4 2000, P6 1987 |

## Benchmarks

The bench runs the ★ arm on 80000 arrays of 100 values from 1 to 100,
the constraints' most, each with `k = 10` and a multiplier from 1 to 5,
all drawn before any is answered, in all five languages. Each language
copies the array before operating on it, as the Kāra arm does. Every
implementation prints `80000 arrays of 100 values, k = 10: value sum
411981024, checksum 332307338`.

BENCHTAB

## Verification

All five arms print the same output as `state.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written. The heap arm's
`PriorityQueue[(i64, i64)]` of tuples, ordered smallest first by
default, and `queue.into_iter()` to read the elements back in no
particular order; the sorted arm's `SortedSet` of tuples with
`pop_first`; and the order arm's tuple comparison `(state[a], a) <
(state[b], b)` inside a `while` condition all passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 16 fixes; a second run found nothing left. `struct Solution {}`
was added; the parameter `mut nums: Vec<i32>` became `nums: own
Vec[i32]` with `let mut nums = nums;` as the body's first line, since a
plain Kāra parameter borrows; `|&(i, &x)|` became `|(i, x)|`; and in the
glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|` lost its `&` and
`Solution::` became `Solution.`. `min_by_key` with a tuple key, its
`.unwrap()` destructured as `let (i, _)`, and `nums[i] *= multiplier`
passed as written.
