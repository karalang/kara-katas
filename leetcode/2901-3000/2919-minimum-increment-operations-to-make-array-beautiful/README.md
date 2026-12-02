# 2919. Minimum Increment Operations to Make Array Beautiful

You are given a **0-indexed** integer array `nums` having length `n`,
and an integer `k`.

You can perform the following **increment** operation **any** number
of times (**including zero**):

- Choose an index `i` in the range `[0, n - 1]`, and increase `nums[i]`
  by `1`.

An array is considered **beautiful** if, for any **subarray** with a
**size** of `3` or **more**, its **maximum** element is **greater than
or equal** to `k`.

Return *an integer denoting the **minimum** number of increment
operations needed to make* `nums` ***beautiful****.*

A subarray is a contiguous **non-empty** sequence of elements within an
array.

```
nums = [2, 3, 0, 0, 2], k = 4  ->  3
nums = [0, 1, 3, 3],    k = 5  ->  2
nums = [1, 1, 2],       k = 1  ->  0
```

**Constraints:** `3 <= n == nums.length <= 10^5`; `0 <= nums[i] <=
10^9`; `0 <= k <= 10^9`.

## Approaches

Every subarray of three or more holds a number at least `k` exactly
when no three numbers in a row are below `k`, and a number worth
raising is raised to exactly `k`.

| file | mechanism |
|---|---|
| `increments.kara` ★ | the cheapest way with `nums[i]` the last number raised is its own raise plus the cheapest of the three before, kept in three rolling variables; the answer is the cheapest of the last three. O(n) |
| `increments_table.kara` | the same recurrence as a full table `cost[i]`, read back from the three entries before it, or from nothing near the start. O(n) time and space |
| `increments_gap.kara` | a dynamic program on the gap instead: how many numbers since the last one at least `k`, 0, 1 or 2, in a fixed `Array[i64, 3]` of costs; a number is raised (the gap goes back to 0) or left (the gap grows, never to 3). O(n) |
| `increments_fold.kara` | the ★ recurrence as one `fold`, the three rolling costs carried in a tuple and taken apart by the closure's pattern `\|(a, b, c), x\|`. O(n) |
| `increments_solution.kara` | a Rust solution as LeetCode's Rust users write it: an `i64` dp over `0..n` with `std::cmp::max` and `*dp[i - 3..i].iter().min().unwrap()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
zeros with `k = 10^9`, LeetCode's most; then the count of zero answers
and a checksum of 3003 random cases, 3000 of 3 to 300 numbers and 3 of
10^5, up to a bound of 10, 1000 or 10^9, with `k` drawn up to the same
bound. `increments.py` mirrors the ★ arm and its output is
byte-identical.

```
3 2 0
33333000000000
3003 random cases: 649 already beautiful, checksum 393121818
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of which numbers to raise to `k` tried,
kept when every subarray of three or more, each walked for its maximum,
holds a number at least `k`, and the cheapest kept. It draws 1800
random cases of 3 to 12 numbers up to 8 with `k` from 4 to 12, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | `k = 0` gives 0, and the answer is at most the cheapest way of raising every third number from one of the first three |
| P4 | every number and `k` raised by 1: the same answer |
| P5 | every number and `k` doubled: the answer doubles |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 388 already beautiful: checksum
177094071, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases, which checks
only the windows of three, gives the same count and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the next raise only two places back | P1 1354, P2 1142, P3 1235, P6 1354 |
| M2 | ★: the last number always raised | P1 1263, P2 1460, P3 1081, P6 1263 |
| M3 | table: the gap before a raise at most one | P1 995, P3 830, P6 995 |
| M4 | table: a number above k pays its excess | P1 546, P3 1691, P6 546 |
| M5 | gap: the array starts two low numbers in | P1 1287, P2 1460, P3 1094, P6 1287 |
| M6 | gap: no two low numbers in a row | P1 1550, P3 1462, P6 1550 |
| M7 | fold: the oldest cost never moves on | P1 1412, P6 1412 |
| M8 | fold: a number above k earns its excess back | P1 633, P3 1799, P6 633 |
| M9 | solution: the fourth number needs no raise before it | P1 569, P2 778, P6 569 |
| M10 | solution: the answer from the last two only | P1 694, P2 1009, P3 522, P6 694 |

## Benchmarks

The bench draws 60 arrays of 10^5 numbers, LeetCode's most, up to 10^9,
each with its own `k` up to 10^9, all first, then answers each 10 times
by the ★ arm in all five languages. Every implementation prints `60
arrays of 100000, 10 rounds: checksum 931471778`.

BENCHTAB

## Verification

All five arms print the same output as `increments.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written, the fold arm's tuple
pattern in the closure's parameter included.

LeetCode's Rust template took 10 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![0i64; n]` became `Vec.filled(n, 0)`;
`std::cmp::max` became `max`; `|&x|` lost its `&`, and `Solution::`
took `.`. The `*dp[i - 3..i].iter().min().unwrap()` lines stayed as
written: the range slice, the iterator's `min().unwrap()` and the
leading `*` all carry over.
