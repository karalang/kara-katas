# 3300. Minimum Element After Replacement With Digit Sum

You are given an integer array `nums`. You replace each element in
`nums` with the sum of its digits. Return the minimum element in `nums`
after all replacements.

```
nums = [10,12,13,14]  ->  1
nums = [1,2,3,4]      ->  1
nums = [999,19,199]   ->  10
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= nums[i] <= 10^4`.

## Approaches

| file | mechanism |
|---|---|
| `digits.kara` ★ | each digit sum taken off the end with `% 10` and `/ 10` in a loop, the least kept by `.map(..).min()`. O(n log max) |
| `digits_text.kara` | each value's decimal text, every character's distance from `'0'` summed, and a running minimum from `i64.MAX`. O(n log max) |
| `digits_table.kara` | every digit sum up to the largest value, each from the one for `v / 10` plus `v % 10`, then a lookup per value. O(n + max) |
| `digits_fold.kara` | the digit sum by recursion, the last digit plus that of the rest, and the least from a `fold`. O(n log max) |
| `digits_solution.kara` | a Rust solution as LeetCode's Rust users write it: `into_iter().map(..)` with a loop in the closure that takes digits off `x`, then `min()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples and two
more (10000, the largest value, and 9999, the largest digit sum), on
one line; then 3000 random arrays of 1 to 100 values, the constraints'
most, from 1 to 10000, folded into a sum and a checksum. `digits.py`
mirrors the ★ arm, and its output is byte-identical.

```
[1, 1, 10, 1, 36]
3000 random arrays: least sum 18422, checksum 140636104
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every element replaced by the sum of the digits in its
decimal text, the new array sorted, and its first element taken. It
draws 2000 random arrays of 1 to 10 values from 1 to 10000, and one
more value for each, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 1 to 36, the most the digits of a value up to 10000 sum to |
| P3 | `nums` reversed: the same answer |
| P4 | every value times 10: the same answer |
| P5 | one more value appended: no more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, least sum 23005: checksum 121711974, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, from each value's `str`, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every other digit skipped | P1 1976, P2 101, P4 1774, P6 1976 |
| M2 | ★: the largest digit sum kept, not the least | P1 1794, P5 378, P6 1794 |
| M3 | text: each digit read from '1', not '0' | P1 2000, P2 53, P4 2000, P6 2000 |
| M4 | text: the last value's sum kept, not the least | P1 1386, P3 1707, P5 955, P6 1386 |
| M5 | table: each digit counted as 1 | P1 1975, P4 2000, P6 1975 |
| M6 | table: the largest value left out of the table | P1 2000, P2 2000, P6 2000 |
| M7 | fold: two digits taken as one | P1 1987, P2 594, P4 14, P6 1987 |
| M8 | fold: the fold starting from 9 | P1 1298, P6 1298 |
| M9 | solution: the leading digit left off | P1 2000, P2 52, P6 2000 |
| M10 | solution: each sum starting at 1 | P1 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 2000 arrays of 100 values, the constraints'
most, from 1 to 10000, all drawn before any is answered and then
answered 60 times over, in all five languages. Every implementation
prints `2000 arrays of 100 values, 60 rounds: least sum 511680,
checksum 303952270`.

BENCHTAB

## Verification

All five arms print the same output as `digits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written: `c as i64 - '0' as
i64` on the `char`s of `x.to_string()`, summed into an annotated `i64`;
`i64.MAX` as the start of a running minimum and of a `fold`; a recursive
function whose body is one `if` expression; and a table filled from
`sums[v / 10]`.

The differential's literal reading first wrote `c.to_digit(10).unwrap()
as i64`; the check warned that the cast is needless (`lossless_cast`: a
`u32` widens to `i64` here), and `karac fix` dropped it.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 13 fixes; a second run found nothing left. `struct Solution {}`
was added; `nums: Vec<i32>` became `nums: own Vec[i32]`; the closure's
`|mut x|` became `|x|` with `let mut x = x;` at the top of its body;
`let mut s = 0;` gained an `i32` annotation; and in the glue `&Vec<i64>`
became `ref Vec[i64]`, `|&v|` lost its `&`, `Solution::` became
`Solution.` and the closing `as i64` was dropped. The
`.into_iter().map(..).min().unwrap()` chain and `x /= 10` on an `i32`
passed as written.
