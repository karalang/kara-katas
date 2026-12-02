# 2916. Subarrays Distinct Element Sum of Squares II

You are given a **0-indexed** integer array `nums`.

The **distinct count** of a subarray of `nums` is defined as:

- Let `nums[i..j]` be a subarray of `nums` consisting of all the indices
  from `i` to `j` such that `0 <= i <= j < nums.length`. Then the number
  of distinct values in `nums[i..j]` is called the distinct count of
  `nums[i..j]`.

Return *the sum of the **squares** of **distinct counts** of all
subarrays of* `nums`.

Since the answer may be very large, return it **modulo** `10^9 + 7`.

A subarray is a contiguous **non-empty** sequence of elements within an
array.

```
nums = [1, 2, 1]  ->  15
nums = [2, 2]     ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^5`.

This is kata 2913 with the bounds raised from 100 to 10^5, which rules
out its quadratic arms.

## Approaches

Every arm sweeps the right end `r` and keeps `d[l]`, the distinct count
of `nums[l..=r]`, for each left end. Moving `r` on adds 1 to `d[l]` for
every `l` after the last earlier place of `nums[r]`, and there each
square grows by `2 d[l] + 1`, so the running sum of squares needs only
the old sum of `d` over that range. The arms differ in how they keep
`d` under range add and range sum.

| file | mechanism |
|---|---|
| `counts.kara` ★ | a lazy segment tree over the left ends, in two `Vec`s passed `mut ref`; one recursive walk both returns the old sum of the range and adds 1 to it. O(n log n) |
| `counts_fenwick.kara` | two Fenwick trees for range add and range sum: a prefix sum of `d` is `i · Σ b1 − Σ b2`, and an add touches each tree at both ends of the range. O(n log n) |
| `counts_blocks.kara` | square-root blocks, each with the sum of its counts and a pending add; partial blocks are walked cell by cell, and the last places are kept in a `Map`. O(n √n) |
| `counts_tree.kara` | the lazy segment tree as a `struct` with `mut ref self` methods: `total` reads a range and `add` adds to it, two walks where the ★ arm takes one, with a `push` method for the pending adds. O(n log n) |
| `counts_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` of last places and recursive `Self::update` and `Self::query` over `&mut Vec<i64>`s on `usize` ranges, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
distinct numbers, LeetCode's most; then a checksum of 302 random cases,
300 of 1 to 300 numbers and 2 of 10^5, each drawn up to a bound of 3,
30, 1000 or 10^5 picked at random so that the small bounds repeat
numbers often. `counts.py` mirrors the ★ arm and its output is
byte-identical, and a brute force in Python agrees with it on 300 small
random arrays.

```
15 3
497683716
302 random cases: checksum 184153511
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray walked from each start, its numbers
gathered in a `Set` as it grows, the squares of the set's size summed
exactly and reduced at the end. It draws 1500 random cases of 1 to 40
numbers, then 300 of up to 200, each up to a bound of 2, 5, 20 or 10^5,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | every number `x` relabelled `100001 - x`: the same answer |
| P4 | every number made the first: `n (n + 1) / 2` |
| P5 | the answer lies between `n (n + 1) / 2` and the sum of `(n - k + 1) k²`, every number distinct |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases: checksum 86259627, 54000 checks
over 5 arms: 0 failures` under every lane in Verification, and a Python
search over the same cases gives the same checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the range starts at the last place itself | P1 1289, P2 1129, P4 1766, P6 1289 |
| M2 | ★: a pending add pushed to the left child only | P1 1205, P2 1189, P6 1205 |
| M3 | fenwick: the second tree takes l, not l - 1 | P1 1750, P2 1189, P6 1750 |
| M4 | fenwick: a prefix stops before index 1 | P1 1117, P2 981, P4 1766, P6 1117 |
| M5 | blocks: a whole block taken one past the range | P1 1459, P2 1021, P4 118, P5 500, P6 1459 |
| M6 | blocks: a cell read without its block's pending add | P1 858, P2 909, P6 858 |
| M7 | tree: a read walks down without pushing | P1 1205, P2 1183, P6 1205 |
| M8 | tree: the range added before it is read | P1 1800, P4 1800, P5 642, P6 1800 |
| M9 | solution: a first sighting starts at 1 | P1 1800, P2 1129, P4 1800, P5 79, P6 1800 |
| M10 | solution: the old counts not doubled | P1 1750, P6 1750 |

## Benchmarks

The bench draws 6 arrays of 10^5 numbers, LeetCode's most, two each up
to a bound of 10, 1000 and 10^5, all first, then answers each twice by
the ★ arm in all five languages. Every implementation prints `6 arrays
of 100000, 2 rounds: checksum 873500653`.

BENCHTAB

## Verification

All five arms print the same output as `counts.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The ★ arm's recursive
`bump` passes its two `mut ref` tables on with `mut sum, mut lazy`, and
the tree arm's methods call each other through `self` with no marker.

LeetCode's Rust template took 84 `karac fix` edits in one run, the
wrapper included. The `use std::collections::HashMap;` line was
removed, and `HashMap<i32, usize>` became `Map[i32, i64]`. Every
`&mut Vec<i64>` parameter became `mut ref Vec[i64]`, and every
`&mut sum` or bare `sum` passed on became `mut sum`. Each `usize` became
`i64`, and the `as i64` casts that `usize` had needed were dropped.
`vec![0i64; 4 * n]` became `Vec.filled(4 * n, 0)`, `Self::` became
`Solution.`, `||` and `&&` became `or` and `and`, `&nums[i]` and
`Some(&p)` lost their `&`, and `struct Solution {}` came for the
`impl`.
