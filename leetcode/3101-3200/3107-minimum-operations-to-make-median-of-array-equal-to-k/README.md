# 3107. Minimum Operations to Make Median of Array Equal to K

You are given an integer array `nums` and a **non-negative** integer
`k`. In one operation, you can increase or decrease any element by 1.

Return the **minimum** number of operations needed to make the
**median** of `nums` *equal* to `k`.

The median of an array is defined as the middle element of the array
when it is sorted in non-decreasing order. If there are two choices for
a median, the larger of the two values is taken.

```
nums = [2,5,6,8,5],   k = 4  ->  2
nums = [2,5,6,8,5],   k = 7  ->  3
nums = [1,2,3,4,5,6], k = 4  ->  0
```

**Constraints:** `1 <= nums.length <= 2 * 10^5`; `1 <= nums[i] <=
10^9`; `1 <= k <= 10^9`.

## Approaches

Sorted, the median sits at index n / 2. Moving values never needs to
change their order, so the cheapest way is: if the median is below k,
it and every value above it that is still below k rise to k; otherwise
it and every value below it that is still above k fall to k.

| file | mechanism |
|---|---|
| `median.kara` ★ | sorted, then one walk up from the median while values are below k, or one walk down while they are above. O(n log n) |
| `median_fold.kara` | one `map` and `sum` over the sorted values: up to the median, the amount above k; from the median on, the amount below k; at most one side costs anything. O(n log n) |
| `median_heaps.kara` | no sort: a largest-first `PriorityQueue` keeps the smallest n / 2 + 1 values, the median on top, and a smallest-first one the rest; the lower queue's values above k fall, or the median and the upper queue's values below k rise. O(n log n) |
| `median_counts.kara` | a `SortedMap` from value to count, walked in order with the rank so far: each value's copies at or below the median's rank and above k fall, its copies at or above that rank and below k rise. O(n log n) |
| `median_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` sorted in place with `sort_unstable`, then one index loop with both conditions; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
values from 1 to 10^9 for k = 1, 5 * 10^8 and 10^9; then 20000 random
arrays of 1 to 40 values from 1 to 100, each with k from 1 to 100, the
answers summed and a checksum. `median.py` mirrors the ★ arm, and its
output is byte-identical.

```
2 3 0
10311118671148 57174941380 13443068767550
20000 random arrays: operation sum 2220182, checksum 623317437
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the median of the changed array is k exactly when one
value is k, n / 2 of the others are at most k and the rest at least k,
so every value is tried as the one made k and every choice of n / 2
others as the lower side, each value moved only as far as its side
needs, and the cheapest kept. It draws 2000 random arrays of 1 to 9
values from 1 to 12, each with k from 1 to 12, all before any arm
answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | every value and k moved up by 1000: the same count |
| P4 | k already the median: 0 |
| P5 | every value and k doubled: twice the count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, operation sum 11699: checksum
761484383, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `combinations`
for the lower side, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the lower median taken | P1 850, P4 709, P6 850 |
| M2 | ★: every other value raised | P1 426, P6 426 |
| M3 | fold: the median never falls | P1 998, P6 998 |
| M4 | fold: values above k charged as rising too | P1 1474, P4 1469, P6 1474 |
| M5 | heaps: lower values below k charged too | P1 655, P4 1731, P6 655 |
| M6 | heaps: the median's own rise not counted | P1 845, P6 845 |
| M7 | counts: the median not counted on the lower side | P1 998, P6 998 |
| M8 | counts: every copy below k raised | P1 1403, P4 1731, P6 1403 |
| M9 | solution: the median never falls | P1 998, P6 998 |
| M10 | solution: a rise charged negative | P1 845, P6 845 |

## Benchmarks

The bench runs the ★ arm on 20 arrays of 200000 values from 1 to
10^9, built first, each answered for k a tenth of the way up, at the
middle and nine tenths up, in all five languages, every answer folded
into the checksum. Each language sorts with its own library sort
(`qsort` in C, `sort.Slice` in Go). Every implementation prints `20
arrays of 200000 values, 3 targets each: checksum 301175034`.

BENCHTAB

## Verification

All five arms print the same output as `median.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The heaps arm was first written as Rust writes it: two `BinaryHeap`s,
the upper one of `Reverse[i64]`, pushed `Reverse(..)` and read back
through a `|Reverse(x)|` pattern. `karac check` named only the pattern,
with E0001 (Kāra's `PriorityQueue` holds the value itself), and `karac
fix` rewrote the whole idiom in 7 edits: `BinaryHeap[i64]` with
`BinaryHeap.new()` became `PriorityQueue[i64]` with
`PriorityQueue.max_first()` (Rust's heap pops the largest first, Kāra's
the smallest), `BinaryHeap[Reverse[i64]]` became a plain smallest-first
`PriorityQueue[i64]`, and the `Reverse` wrapping and pattern were
dropped. The other three arms of my own and the differential checked
clean as written.

LeetCode's Rust template took 16 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the `mut nums: Vec<i32>`
parameter became `nums: own Vec[i32]` with `let mut nums = nums;`, as
E0002 names; `sort_unstable` became `sort`; `Vec<..>` became `Vec[..]`;
the `0i64` suffix was dropped; `&&` became `and` twice; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, the closure's `|&x|` became `|x|`
and `Solution::` became `Solution.`.
