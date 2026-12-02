# 3073. Maximum Increasing Triplet Value

Given an array `nums`, return *the **maximum value** of a triplet* `(i,
j, k)` *such that* `i < j < k` *and* `nums[i] < nums[j] < nums[k]`.

The **value** of a triplet `(i, j, k)` is `nums[i] - nums[j] +
nums[k]`.

```
nums = [5, 6, 9]     ->  8
nums = [1, 5, 3, 6]  ->  4
```

**Constraints:** `3 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`;
the input is generated such that at least one triplet meets the given
condition.

## Approaches

For a middle value v, the best last value is the largest after it,
when that is larger than v, and the best first value is the largest
before it that is smaller than v, so every arm pairs a suffix maximum
with a predecessor search.

| file | mechanism |
|---|---|
| `triplet.kara` ★ | the predecessor in a `SortedSet` of the values seen, `seen.range(i64.MIN, v).next_back()`, the last value from a suffix maximum. O(n log n) |
| `triplet_sorted.kara` | the values before kept in a sorted `Vec`, the predecessor and each value's place both found by `partition_point`. O(n^2) in moves, O(n log n) in comparisons |
| `triplet_fenwick.kara` | a Fenwick tree of maxima over the values' ranks, each value marked at its rank as it is passed, so the largest smaller value is the maximum over the ranks below. O(n log n) |
| `triplet_right.kara` | right to left: the largest value after the middle as a running maximum, and the values before counted in a `SortedMap` that the walk empties as it passes them, `lower(v)` giving the predecessor. O(n log n) |
| `triplet_solution.kara` | a Rust solution as LeetCode's Rust users write it: a suffix maximum and a `BTreeSet`, the predecessor by `set.range(..nums[j]).next_back()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 20000
values drawn up to 10^9, and 20000 rising (the triplet 19998, 19999,
20000 is worth 19999); then, over 3000 random arrays of 3 to 40 values
from 1 up to 5, 30 or 10^9, how many have no increasing triplet and are
passed over, and the values' total and a checksum over the rest.
`triplet.py` mirrors the ★ arm with a sorted list and `bisect`, and its
output is byte-identical.

```
8 4
999903039 19999
3000 random arrays, 212 with no triplet: value sum 843123186177, checksum 86884100
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every triple of places i < j < k with nums[i] < nums[j]
< nums[k], and the largest value among them. It draws 2000 random
arrays of 3 to 10 values from 1 up to 4, 8 or 50, all before any arm
answers, and asks the arms only about the 1224 with a triplet.

| | property |
|---|---|
| P1 | the value is the literal reading's |
| P2 | 7 added to every value: the value plus 7 |
| P3 | every value doubled: the value doubled |
| P4 | a 1 put in front: no smaller value |
| P5 | 1000 appended: at least the value plus 1000 less the largest |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 1224 with a triplet, value sum
18935: checksum 343737357, 36720 checks over 5 arms: 0 failures` under
every lane in Verification, and a Python reading over every triple of
the same arrays gives the same count, total and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M4 replaces a mutant that appended the values
before unsorted: an arm that found no triplet returned i64.MIN, and
doubling it for P3 overflowed and stopped the run.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a last value equal to the middle allowed | P1 66, P6 66 |
| M2 | ★: a first value equal to the middle allowed | P1 631, P6 631 |
| M3 | sorted: a first value equal to the middle allowed | P1 631, P6 631 |
| M4 | sorted: the smallest value before taken, not the largest smaller | P1 287, P4 232, P6 287 |
| M5 | fenwick: a later value written over a larger one | P1 128, P4 22, P6 128 |
| M6 | fenwick: the middle added, not taken off | P1 1224, P2 1224, P6 1224 |
| M7 | right: a value passed by kept with a count of 0 | P1 407, P6 407 |
| M8 | right: a last value equal to the middle allowed | P1 66, P6 66 |
| M9 | solution: only the first value kept as a first value | P1 574, P2 438, P4 189, P5 190, P6 574 |
| M10 | solution: the last value read one larger | P1 499, P3 499, P6 499 |

## Benchmarks

The bench builds 100 arrays of 10000 values up to 10^9, all first, then
answers each twice by the ★ arm in all five languages, every answer
folded into the checksum: Kāra's `SortedSet` and Rust's `BTreeSet`,
both read by `range(..).next_back()`; a treap written out in C and Go,
as neither has an ordered set; and a sorted list with `bisect.insort`
in Python. Every implementation prints `100 arrays of 10000 values, 2
rounds: checksum 612890472`.

BENCHTAB

## Verification

All five arms print the same output as `triplet.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

`SortedSet` has no `lower`, though `SortedMap` does, so the ★ arm
asks `seen.range(i64.MIN, v).next_back()`, which is what `karac fix`
also wrote for the solution arm. The four arms of my own checked clean
as written: `if let Some(first) = .. .next_back()` with `*first`,
`if let Some((first, _)) = before.lower(v)`, `i & -i` steps in the
Fenwick tree, and `Vec.filled(n, i64.MIN)`.

LeetCode's Rust template took 17 `karac fix` edits in one run, the glue
included: `use std::collections::BTreeSet` gave way to `struct Solution
{}`; `BTreeSet::new()` became `SortedSet.new()`; `set.range(..nums[j])`
became `set.range(i32.MIN, nums[j])`, and `if let Some(&l) =
.. .next_back()` became `if let Some(l) = .. .next_back().cloned()`;
`vec![0; n]` became `Vec.filled(n, 0)`; `let mut ans = 0` gained `:
i32`; `Vec<i32>` became `Vec[i32]`, `&Vec<i64>` became `ref Vec[i64]`,
`|&x|` became `|x|`, `Solution::` became `Solution.` and the glue's
final `as i64` was dropped.
