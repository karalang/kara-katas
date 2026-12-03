# 3287. Find the Maximum Sequence Value of Array

You are given an integer array `nums` and a positive integer `k`. The
value of a sequence `seq` of size `2 * x` is defined as `(seq[0] OR
seq[1] OR ... OR seq[x - 1]) XOR (seq[x] OR seq[x + 1] OR ... OR seq[2 *
x - 1])`. Return the maximum value of any subsequence of `nums` having
size `2 * k`.

```
nums = [2,6,7], k = 1      ->  5
nums = [4,2,5,6,7], k = 2  ->  2
```

**Constraints:** `2 <= nums.length <= 400`, `1 <= nums[i] < 2^7`, `1 <=
k <= nums.length / 2`.

## Approaches

Every value is below `2^7`, so an OR of any picks is one of 128 values;
the first half of the subsequence ends before some index `i` and the
second starts there.

| file | mechanism |
|---|---|
| `sequence.kara` ★ | `before[i][j][v]`, some `j` of the first `i` values OR to `v`, and `after[i][j][v]` for the values from `i` on, as tables of booleans; the largest `v xor w` over every split. O(n k 128 + n 128^2) |
| `sequence_bits.kara` | each set of reachable ORs as one `u128`, a pick moving every set bit `v` to `v \| x`, walked with `trailing_zeros`; only the `k`-pick sets kept per split. O(n k 128 + n 128^2) |
| `sequence_reach.kara` | how soon and how late: the shortest prefix from which `k` picks OR to `v`, the latest start of a suffix from which they OR to `w`, and the largest `v xor w` whose prefix ends by the suffix's start. O(n k 128 + 128^2) |
| `sequence_sets.kara` | the reachable ORs as `SortedSet`s, one per count of picks, rolled over the values from each side, the left side's `k`-pick set saved at every split. O(n k 128 log 128 + n 128^2) |
| `sequence_solution.kara` | a Rust solution as LeetCode's Rust users write it: tables `f` and `g` of `vec![vec![vec![false; m]; k + 2]; n + 1]`, filled forwards and backwards; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`k = 1` on two values, equal values, and a split of six powers of
two), on one line; 400 values below `2^7`, the constraints' most, with
`k` = 1, 50 and 200, and 400 single-bit values with `k = 3`, on one
line; then 2000 random arrays of 2 to 12 values below 16 with `k` from 1
to half the length, folded into a sum and a checksum. The random values
include 0, which the constraints leave out; every arm handles it the
same way. `sequence.py` mirrors the ★ arm, and its output is
byte-identical.

```
[5, 2, 3, 0, 63]
127 120 0 126
2000 random arrays: value sum 19707, checksum 565090391
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence of `2k` values, by bitmask over the
indices, its first `k` ORed, its last `k` ORed, the two xored, and the
largest value. It draws 2000 random arrays of 2 to 10 values below 8,
so that ORs collide, with `k` from 1 to half the length, all before any
arm answers.

| | property |
|---|---|
| P1 | the value is the literal reading's |
| P2 | the value has no bit outside the OR of the whole array |
| P3 | every value shifted left 2 bits: the value times 4 |
| P4 | the array reversed: the same value |
| P5 | `k = 1`: the largest xor of two values |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, value sum 9412: checksum 632193615, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, over every subsequence, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each pick xored into the prefix, not ORed | P1 672, P4 467, P6 672 |
| M2 | ★: the last split never tried | P1 538, P4 302, P5 302, P6 538 |
| M3 | bits: each pick's OR forgetting the picks before it | P1 718, P6 718 |
| M4 | bits: the split at k never tried | P1 538, P4 302, P5 296, P6 538 |
| M5 | reach: the prefix made to end before the suffix's start | P1 850, P5 503, P6 850 |
| M6 | reach: the prefix counts rolled upwards, one value picked twice | P1 697, P4 316, P6 697 |
| M7 | sets: the counts rolled upwards, one value picked twice | P1 750, P6 750 |
| M8 | sets: the saved prefixes shifted one place | P1 294, P6 294 |
| M9 | solution: a value never skipped on the left | P1 454, P4 735, P5 570, P6 454 |
| M10 | solution: the two ORs ORed, not xored | P1 1067, P5 391, P6 1067 |

## Benchmarks

The bench runs the ★ arm on 6 arrays of 400 values below `2^7`, the
constraints' most, all drawn before any is answered, asked with `k` =
200, 175, 150, 125, 100 and 75, in all five languages. Each language
copies a split's tables from its neighbour before adding a value, as
the Kāra arm's `clone()` does; C keeps each table as one flat allocation
and copies with `memcpy`. Random arrays this long OR to nearly every
bit on both sides, so the values are small; the work is the tables.
Every implementation prints `6 arrays of 400 values: value sum 264,
checksum 64584`.

BENCHTAB

## Verification

All five arms print the same output as `sequence.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

Three of the four arms of my own checked clean as written: nested
`Vec.filled` tables with a layer assigned whole from
`before[i].clone()`; two rolling passes over one `Vec[Vec[bool]]` each,
with `first` and `last` tables; and a `Vec[SortedSet[i64]]` built with
`map(|_| SortedSet.new())`, rolled through a `mut ref`. The bits arm
took `(1 as u128) << (v | x)`, `rest &= rest - 1` and `left >> v & 1 ==
1` on `u128` as written; its `rest.trailing_zeros() as i64` drew a
warning, "redundant cast: the value is already 'i64'", and `karac fix`
took the cast out (1 fix).

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 21 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `let k = k as usize` became
`let k = k as i64`; the three-deep `vec![..]` tables became nested
`Vec.filled(..)`; the index casts `nums[i] as usize` went; `let mut ans
= 0` became `let mut ans: i32 = 0`; and in the glue `&Vec<i64>` became
`ref Vec[i64]`, `|&v|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` went. The ranges `0..=k`, `(1..=n).rev()` and
`k..=n - k`, and `ans.max((x ^ y) as i32)`, passed as written.
