# 1887. Reduction Operations to Make the Array Elements Equal

Given an integer array `nums`, your goal is to make all elements in
`nums` equal. To complete one operation, follow these steps:

1. Find the largest value in `nums`. Let its index be `i` (0-indexed)
and its value be `largest`. If there are multiple elements with the
largest value, pick the smallest `i`. 2. Find the next largest value in
`nums` strictly smaller than `largest`. Let its value be `nextLargest`.
3. Reduce `nums[i]` to `nextLargest`.

Return the number of operations to make all elements in `nums` equal.

```
nums = [5,1,3]        ->  3
nums = [1,1,1]        ->  0
nums = [1,1,2,2,3]    ->  4
```

**Constraints:** `1 <= nums.length <= 5 * 10^4`, `1 <= nums[i] <= 5 *
10^4`.

The arms are `fn reduction_operations(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `reduction_operations.kara` ★ | every value steps down once for each distinct value below it, so with a copy sorted, each value adds the count of distinct values before it. O(n log n) |
| `reduction_operations_counting.kara` | the values counted by value up to the largest, then walked upward, each group adding its count times the distinct values met below it. O(n + max) |
| `reduction_operations_sorted_map.kara` | the statement a group at a time: the values counted in a `SortedMap`, and the largest group, all its copies one operation each, stepped down into the next largest until one value is left. O(n log n) |
| `reduction_operations_fold.kara` | a sorted copy's neighbouring pairs, from `windows(2)`, folded into the distinct values seen below and the operations so far. O(n log n) |
| `reduction_operations_solution.kara` | a Rust solution as LeetCode's Rust users write it (sorted largest first, each change of value adding the count of values before it), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 0 4`);
seven edges, one value, two equal, two apart, four distinct values
rising and falling, two pairs, and one value below three equal ones (`0
0 1 6 6 2 3`); the constraints' most, 5 * 10^4 distinct values, as many
drawn at random up to 5 * 10^4, and as many alternating 1 and 5 * 10^4
(`the most: 1249975000 642716189 25000`); and 3000 random cases of 1 to
12 values from 1 to 6 (`3000 random cases: 279 already equal, checksum
142712145`). `reduction_operations.py` mirrors the ★ arm, and its output
is byte-identical; Python's step-by-step run of the statement agrees
with it on 3000 more random cases. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★ and counting arms and the harness check clean as
first written. The sorted map arm first asked for the next largest key
with Rust's `last_key_value()`, refused with E0236, and `karac fix`
wrote Kāra's `last()` (1 fix). The fold arm first called `fold` straight
on `windows(2)`, refused with E0236 because `windows` gives a `Vec` of
slices and not an iterator, and `karac fix` put `.into_iter()` before
the `fold` (1 fix); the same check also showed E0200 on the closure's
`(below, ops)` pattern, whose type was left unknown by the missing
method, and it went with the fix. The Rust solution takes 12 fixes by
`karac fix`'s count, and its diff is: `struct Solution {}` added; `mut
nums: Vec<i32>` to `nums: own Vec[i32]` and a `let mut nums = nums;` in
the body; `sort_unstable_by` to `sort_by`; `let mut ans = 0` to `let mut
ans: i32 = 0`, as it adds `i as i32`; and in the harness, `Vec<i64>` to
`Vec[i64]`, `|&x|` to `|x|`, `Solution::` to `Solution.`, and the `as
i64` on the answer dropped, as an `i32` widens to `i64` by itself. The
solution takes `i32`s, so its harness narrows the list. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: one operation at a time, the first largest value stepped down
to the largest value strictly below it, until no value is below another.
It runs 2000 random cases drawn as the harness draws them. Each arm
meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the values in reverse order take as many operations |
| P3 | every value seven higher takes as many operations |
| P4 | a value above every other adds one operation for each distinct value below it |
| P5 | every value twice takes twice the operations, and none are needed exactly when every value is the same |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 21762107, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: every step taken as a new distinct value | P1 1525, P4 1525, P5 2000, P6 6100 |
| M2 | ★: each value after the first one operation too many | P1 1839, P4 2000, P5 2000, P6 7356 |
| M3 | counting: each group adding one count, not one for each copy | P1 1380, P5 1811, P6 1380 |
| M4 | counting: the largest value never counted | P1 1811, P4 1944, P5 249, P6 1811 |
| M5 | sorted map: the walk stopped with two values left | P1 1811, P4 2000, P5 249, P6 1811 |
| M6 | sorted map: a group stepping down adding one copy to the next | P1 1362, P4 1562, P5 1562, P6 1362 |
| M7 | fold: each value adding one operation | P1 1605, P4 1811, P5 2000, P6 1605 |
| M8 | fold: the distinct values below reset to one at each change | P1 1562, P4 1811, P6 1562 |
| M9 | solution: each change adding one operation | P1 1637, P4 1811, P5 1811, P6 1637 |
| M10 | solution: sorted smallest first | P1 1310, P4 1525, P6 1310 |

## Benchmarks

The bench builds 20 arrays of 5 * 10^4 numbers up to 5 * 10^4 once, and
makes 300 calls of the ★ arm, each call's array drawn from the checksum
so far. Each call is handed the list itself, copies it and sorts the
copy with each language's own sort: C's `qsort`, Rust's `sort_unstable`,
the algorithm Kāra's integer `sort` uses, and Go's `slices.Sort`. It
checks clean as first written. Every implementation prints `300 calls:
checksum 459899659`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.37 s against Rust's 0.26 s (0.32 s with overflow checks
on), C's 1.9 s and Go's 1.5 s; Python takes 5.3 s.
