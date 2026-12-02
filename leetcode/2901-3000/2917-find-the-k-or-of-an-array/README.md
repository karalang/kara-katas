# 2917. Find the K-or of an Array

You are given an integer array `nums`, and an integer `k`. Let's
introduce **K-or** operation by extending the standard bitwise OR. In
K-or, a bit position in the result is set to `1` if at least `k`
numbers in `nums` have a `1` in that position.

Return *the K-or of* `nums`.

```
nums = [7, 12, 9, 8, 9, 15],     k = 4  ->  9
nums = [2, 12, 1, 11, 4, 5],     k = 6  ->  0
nums = [10, 8, 5, 9, 11, 6, 8],  k = 1  ->  15
```

**Constraints:** `1 <= nums.length <= 50`; `0 <= nums[i] < 2^31`;
`1 <= k <= nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `k_or.kara` ★ | bit by bit, the numbers with the bit set counted with `filter` and `count`, the bit or-ed in when at least `k` have it. O(31 n) |
| `k_or_tally.kara` | one pass over the numbers into a fixed `Array[i64, 31]` of tallies, each number peeled bit by bit from the low end, then the tallies read back. O(31 n), the numbers walked once |
| `k_or_fold.kara` | one iterator chain: the bits kept by `filter` when enough numbers have them, then `fold`ed together with `\|`. O(31 n) |
| `k_or_columns.kara` | the numbers written out as 31-digit binary strings with `f"{x:031b}"` and read by columns, the answer built back from the columns high bit first. O(31 n) |
| `k_or_solution.kara` | a Rust solution as LeetCode's Rust users write it: an `i32` loop over 31 bits, the count taken with `filter(\|&&x\| ..).count()` cast to `i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
numbers of `2^31 - 1` with `k = 50`, LeetCode's most; then the count
of zero answers and a checksum of 20000 random cases of 1 to 50 numbers
below 2^31, each bit set with a random chance from 1 in 2 to 1 in 8,
with a random `k` up to n. `k_or.py` mirrors the ★ arm and its output
is byte-identical.

```
9 0 15
2147483647
20000 random cases: 10638 zero, checksum 190348574
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, in arithmetic rather than bits: for each power of two
up to 2^30, the numbers whose quotient by it is odd counted, and the
power added when at least `k` are. It draws 1500 random cases of 1 to 8
numbers and 300 of up to 50, each bit set with a chance from 1 in 2 to
4 in 5, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | `k = 1` gives the OR of every number, `k = n` their AND |
| P4 | a 0 appended: the same answer |
| P5 | for `k < n`, the answer for `k + 1` has no bit the answer for `k` lacks |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 63 zero: checksum 291082036, 54000
checks over 5 arms: 0 failures` under every lane in Verification, and a
Python count over the same cases gives the same count and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a bit kept only when more than k have it | P1 1473, P3 1523, P6 1473 |
| M2 | ★: bit 30 never looked at | P1 1225, P3 1700, P6 1225 |
| M3 | tally: every bit peeled counted as set | P1 1350, P3 1800, P6 1350 |
| M4 | tally: the peel stops before the top bit | P1 1525, P3 1800, P6 1525 |
| M5 | fold: the bit's index or-ed in, not its power | P1 1737, P3 1800, P6 1737 |
| M6 | fold: one number short is enough | P1 1314, P3 1570, P6 1314 |
| M7 | columns: 32 digits written, the columns shifted | P1 1737, P3 1800, P6 1737 |
| M8 | columns: a column kept when it falls short | P1 1800, P3 1800, P5 976, P6 1800 |
| M9 | solution: the clear bits counted | P1 1688, P3 1449, P4 1474, P6 1688 |
| M10 | solution: each kept bit replaces the answer | P1 1698, P3 1800, P5 337, P6 1698 |

## Benchmarks

The bench draws 4000 arrays of 50 numbers, LeetCode's most, each bit
set with a random chance from 1 in 2 to 1 in 8, all first, then answers
each 30 times by the ★ arm in all five languages, `k` stepping through
1 to 50. Every implementation prints `4000 arrays of 50, 30 rounds:
checksum 889465867`.

BENCHTAB

## Verification

All five arms print the same output as `k_or.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The columns arm's
`f"{x:031b}"` zero-pads to 31 binary digits as Rust's format spec
does.

LeetCode's Rust template took 9 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the `|&&x|` and `|&x|` patterns lost their `&`s;
`Solution::` took `.`, and the `as i64` widening the answer was dropped
as lossless. The `count() as i32` stayed, a narrowing.
