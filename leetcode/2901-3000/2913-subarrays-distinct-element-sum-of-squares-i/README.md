# 2913. Subarrays Distinct Element Sum of Squares I

You are given a **0-indexed** integer array `nums`.

The **distinct count** of a subarray of `nums` is defined as:

- Let `nums[i..j]` be a subarray of `nums` consisting of all the indices
  from `i` to `j` such that `0 <= i <= j < nums.length`. Then the number
  of distinct values in `nums[i..j]` is called the distinct count of
  `nums[i..j]`.

Return *the sum of the **squares** of **distinct counts** of all
subarrays of* `nums`.

A subarray is a contiguous **non-empty** sequence of elements within an
array.

```
nums = [1, 2, 1]  ->  15
nums = [1, 1]     ->  3
```

**Constraints:** `1 <= nums.length <= 100`; `1 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `counts.kara` ★ | each start grows its subarray one number at a time, a `[false; 101]` table marking what it has seen, so the distinct count is known at every end and its square added. O(n²), which 100 numbers allow |
| `counts_set.kara` | the statement as written: every subarray's slice collected into a `Set`, its `len` the distinct count. O(n³) inserts |
| `counts_last.kara` | by right end: `counts[l]` is the distinct count of `nums[l..=r]`; moving `r` on adds one to exactly the starts after the number's last place (kept in a `Map`), and a count `d` that grows adds `2d + 1` to the running sum of squares. O(n²) |
| `counts_iter.kara` | as iterator chains: each start's subarrays are a `scan` carrying a `SortedSet`, yielding the distinct count at each end, the squares summed by `map` and `sum`. O(n² log n) |
| `counts_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashSet` per start, `(set.len() * set.len()) as i32` summed, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100
distinct numbers and 100 equal ones, LeetCode's most; then the total
and a checksum of 1000 random cases of 1 to 100 numbers from 1 to a
random bound up to 100. `counts.py` mirrors the ★ arm and its output is
byte-identical.

```
15 3
8670850 5050
1000 random cases: sums total 632844428, checksum 700014382
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray, its distinct count found by counting
the positions whose number does not occur earlier in the subarray, and
the squares summed. It draws 600 random cases of 1 to 40 numbers from 1
to a random bound up to 100, all before any arm answers.

| | property |
|---|---|
| P1 | the answer equals the literal reading |
| P2 | the numbers reversed: the same answer |
| P3 | every number x made 101 - x: the same answer |
| P4 | the answer is between n(n + 1) / 2, every subarray counting at least 1, and the sum of every subarray's length squared |
| P5 | the numbers written twice: at least twice the answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `600 cases, sums total 20931236: checksum
730518990, 18000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python sum over the same cases gives the same total
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number never marked seen | P1 490, P6 490 |
| M2 | ★: the count added, not its square | P1 581, P6 581 |
| M3 | set: each subarray's last number left out | P1 600, P2 473, P4 27, P6 600 |
| M4 | set: the count times the length | P1 490, P6 490 |
| M5 | last: a count's growth taken as d + 1 | P1 581, P6 581 |
| M6 | last: no number's last place remembered | P1 490, P6 490 |
| M7 | iter: the start's number inserted each time | P1 581, P6 581 |
| M8 | iter: the largest square taken, not the sum | P1 586, P2 473, P4 13, P6 586 |
| M9 | solution: each subarray starts one past its start | P1 600, P2 473, P4 27, P6 600 |
| M10 | solution: the size added, not its square | P1 581, P6 581 |

## Benchmarks

The bench draws 15000 cases of 100 numbers, LeetCode's most, from 1 to
a random bound up to 100, all first, then answers each twice by the ★
arm in all five languages. Every implementation prints `15000 cases of
100, 2 rounds: sums total 86669373772, checksum 136164237`.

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

The four arms of my own checked clean as written, the `scan` over a
`SortedSet` state included. The harness first ran 10000 random cases;
the set arm's O(n³) took over two minutes under the interpreter, so it
runs 1000.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashSet` went and
`HashSet::new()` became `Set.new()`; `struct Solution {}` came for the
`impl`; `Vec<..>` became `Vec[..]`; `let mut ans = 0` took `: i32`;
`Solution::` took `.`; the `|&x|` lost its `&`, and the `as i64`
widening the answer was dropped as lossless.
