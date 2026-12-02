# 3176. Find the Maximum Length of a Good Subsequence I

You are given an integer array `nums` and a non-negative integer `k`. A
sequence of integers `seq` is called good if there are at most `k`
indices `i` in the range `[0, seq.length - 2]` such that `seq[i] !=
seq[i + 1]`. Return the maximum possible length of a good subsequence of
`nums`.

```
nums = [1, 2, 1, 1, 3],    k = 2  ->  4
nums = [1, 2, 3, 4, 5, 1], k = 0  ->  2
```

**Constraints:** `1 <= nums.length <= 500`, `1 <= nums[i] <= 10^9`,
`0 <= k <= min(nums.length, 25)`.

## Approaches

A good subsequence ending at an element either continues one ending in
the same value, at no cost, or one ending in another value, spending
one of the `k` changes.

| file | mechanism |
|---|---|
| `good.kara` ★ | `longest[i][c]`, the longest ending at index `i` with at most `c` changes, from every earlier index: the same value with `c`, another with `c - 1`. O(n^2 k) |
| `good_values.kara` | for every value, the longest ending in it with each number of changes, in a `Map`, beside the longest ending anywhere; an element extends its own value's best, or the overall best with one change fewer, the changes walked from `k` down so that it reads the overall bests from before it. O(n k) |
| `good_memo.kara` | top-down: the longest starting at index `i` with `c` changes left, the next element any later one, memoised over `(i, c)`. O(n^2 k) |
| `good_layers.kara` | one pass per number of changes: in layer `c` an element extends the best of its own value in this layer so far, or the best of any value in layer `c - 1` before it, kept as a `Map` and a running best. O(n k) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: the ★ table as `f` with `vec![vec![1; k + 1]; n]`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[7]` with `k = 0`; `[1, 2, 1, 2, 1, 2]` with `k = 0`, one value
taken; `[5, 5, 9, 5, 5]` with `k = 1`, where the four 5s beat any path
through the 9); three arrays of 500 values, the constraints' longest,
with `k = 25`, the largest allowed, over 3, 40 and 10^9 values; then
3000 random arrays of 1 to 12 values of 1 to 4 with `k` from 0 to the
length, folded into a checksum. `good.py` mirrors the ★ arm, and its
output is byte-identical.

```
[4, 2, 1, 3, 4]
[264, 84, 26]
3000 random arrays: length sum 15745, checksum 826667134
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence is tried, the bits of a mask choosing
the indices, the neighbouring pairs that differ counted, and the longest
with at most `k` of them wins. It draws 2000 random arrays of 1 to 10
values of 1 to 4 with `k` from 0 to the length, all before any arm
answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | every value `v` renamed `10 v + 3`: the same length |
| P3 | the array reversed: the same length |
| P4 | `k` one more: no shorter |
| P5 | at least the count of the commonest value, at most the length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 9048: checksum
704334920, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same masks, gives
the same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: another value extended with no change spent | P1 593, P6 593 |
| M2 | ★: the best read with no changes allowed | P1 1393, P6 1393 |
| M3 | values: the changes walked upward | P1 1138, P5 915, P6 1138 |
| M4 | values: a value's own best not carried | P1 994, P5 416, P6 994 |
| M5 | memo: another value taken with no change spent | P1 593, P6 593 |
| M6 | memo: only subsequences starting at index 0 | P1 88, P3 149, P5 70, P6 88 |
| M7 | layers: the layer below never read | P1 1393, P6 1393 |
| M8 | layers: the layer below read at this element too | P1 1138, P5 915, P6 1138 |
| M9 | solution: one change fewer allowed | P1 677, P6 677 |
| M10 | solution: the same value adding nothing | P1 1363, P5 492, P6 1363 |

## Benchmarks

The bench runs the ★ arm on 12 arrays of 500 values, the constraints'
longest, over 2, 7, 12, ... 57 values, all drawn before any is
answered, each answered with `k = 25`, the largest allowed, in all five
languages. Every implementation prints `12 arrays of 500 values, k = 25:
length sum 1443, checksum 219571768`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 16 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; `k as usize`
became `k as i64`; `vec![vec![1; k + 1]; n]` became `Vec.filled(n,
Vec.filled(k + 1, 1i32))`, the `1` typed so that the table stays `i32`;
`let mut ans = 0` gained its type, `ans: i32`; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`, `Solution::`
became `Solution.` and the `as i64` on the result was dropped. The `x as
i32` and `k as i32` casts were kept as written.
