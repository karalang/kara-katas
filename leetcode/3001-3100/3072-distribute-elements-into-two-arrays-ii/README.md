# 3072. Distribute Elements Into Two Arrays II

You are given a 1-indexed array of integers `nums` of length `n`.
Let `greaterCount(arr, val)` be the number of elements in `arr` that
are strictly greater than `val`. Distribute the elements of `nums`
between two arrays `arr1` and `arr2` using `n` operations: the first
appends `nums[1]` to `arr1`, the second appends `nums[2]` to `arr2`,
and afterwards `nums[i]` goes to `arr1` if `greaterCount(arr1,
nums[i]) > greaterCount(arr2, nums[i])`, to `arr2` if it is smaller,
and on a tie to the array with fewer elements, or to `arr1` if they
are as long. The result is `arr1` followed by `arr2`.

```
nums = [2,1,3,3]     ->  [2,3,1,3]
nums = [5,14,3,1,2]  ->  [5,3,1,2,14]
nums = [3,3,3,3]     ->  [3,3,3,3]
```

**Constraints:** `3 <= n <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `counts.kara` ★ | the values ranked by a sorted copy without repeats, one Fenwick tree of counts per array, and greaterCount as the array's length minus the count of ranks up to the value's. O(n log n) |
| `counts_sorted.kara` | each array keeps a sorted twin, a new value inserted where `partition_point` says, and greaterCount read off the twin; the array and twin to grow picked as a pair of `mut ref`s. O(n^2) in moves, O(n log n) in comparisons |
| `counts_multiset.kara` | each array's values counted in a `SortedMap`, and greaterCount summed over `range_from(v + 1)`. O(n) per question at worst |
| `counts_segment.kara` | one bottom-up segment tree of counts over the ranks per array, a `struct Counts` with `add` and a pairwise `sum` up the tree. O(n log n) |
| `counts_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BinaryIndexedTree` struct with `update(&mut self, mut x: usize, ..)` and `x & x.wrapping_neg()`, the values ranked by `binary_search`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 5000
values rising, falling, and drawn up to 10^9, each result folded into a
checksum; then 2000 random arrays of 3 to 60 values from 1 up to 3, 50
or 10^9, folded into one checksum. `counts.py` mirrors the ★ arm, and
its output is byte-identical.

```
[2, 3, 1, 3] [5, 3, 1, 2, 14] [3, 3, 3, 3]
749631087 62252842 315817451
2000 random arrays: checksum 108707928
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each value from the third on is held against both
arrays, the values greater than it counted one by one in each, and it
goes where the statement's rules send it. It draws 2000 random arrays
of 3 to 12 values from 1 up to 3, 10 or 1000, all before any arm
answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | the result is a rearrangement of the values |
| P3 | the result starts with the first value |
| P4 | every value doubled: the result doubled |
| P5 | a value above all the others added at the end: it goes to the shorter array, or to `arr1` when they are as long |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, arr1 length sum 8354: checksum
75213623, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, counting the
greater values in each array by `sum`, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the Fenwick add steps one place at a time | P1 517, P5 558, P6 517 |
| M2 | ★: a tie with arrays as long sent to arr2 | P1 1480, P5 1585, P6 1480 |
| M3 | sorted: arr1's count takes values equal too | P1 775, P5 784, P6 775 |
| M4 | sorted: the twin appended to, not kept sorted | P1 928, P5 937, P6 928 |
| M5 | multiset: the sum starts at the value itself | P1 854, P5 885, P6 854 |
| M6 | multiset: arr1's first value counted 0 times | P1 1069, P5 1074, P6 1069 |
| M7 | segment: arr1's count takes the value's own rank too | P1 775, P5 784, P6 775 |
| M8 | segment: each leaf one place to the left | P1 1598, P5 1598, P6 1598 |
| M9 | solution: arr1's count takes values equal too | P1 775, P5 784, P6 775 |
| M10 | solution: every tie sent to arr1 | P1 1219, P5 1749, P6 1219 |

## Benchmarks

The bench runs the ★ arm on 8 arrays of 100000 values from 1 up to
10^9, drawn first, in all five languages, every result folded into the
checksum. Every implementation prints `8 arrays of 100000 values:
checksum 280555003`.

BENCHTAB

## Verification

All five arms print the same output as `counts.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The multiset arm's `counts.range_from(v + 1)` was refused with E0236
(no such method) by the karac the arms were first written against;
`SortedMap.range_from` landed in kara the same day, and the arm checks
clean and runs on a karac built from kara `3ea6d677fa`, with no change
to the arm. The kata waited for that build rather than walk the map by
hand.

LeetCode's Rust template, with the glue, was carried over by `karac
fix`, and a second run found nothing left. `struct Solution {}` was
added; `usize` became `i64`; `Vec<i32>` became `Vec[i32]`;
`vec![0; n + 1]` became `Vec.filled(n + 1, 0)` and `vec![nums[0]]`
the list literal `[nums[0]]`; `&mut self, mut x: usize` became `mut
ref self, x: i64` with a `let mut x = x;` at the top of the body, and
`&self` a plain `self`; the untyped `let mut s = 0` in `query` was
given its `i32`; `BinaryIndexedTree::new` and `Solution::` became
`BinaryIndexedTree.new` and `Solution.`; `binary_search(&x)` became
`binary_search(x)`; the `&x` patterns became `x`; `||` and `&&`
became `or` and `and`; and in the glue `&Vec<..>` became `ref
Vec[..]`.
