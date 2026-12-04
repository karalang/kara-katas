# 3388. Count Beautiful Splits in an Array

You are given an array `nums`. A split of it into three non-empty
parts, `nums1`, `nums2` and `nums3`, joined back in that order, is
beautiful when `nums1` is a prefix of `nums2` or `nums2` is a prefix of
`nums3`. Return the number of beautiful splits.

```
nums = [1,1,2,1]  ->  2
nums = [1,2,3,4]  ->  0
```

**Constraints:** `1 <= nums.length <= 5000`, `0 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `splits.kara` ★ | the split at `i` and `j` meets the first condition when `j - i >= i` and `nums[i..]` agrees with the whole array for `i` places, and the second when `n - j >= j - i` and `nums[j..]` agrees with `nums[i..]` for `j - i` places; both read from Z-arrays, one for the whole array and one for each suffix in turn, each taken over a `Slice`. O(n^2) time, O(n) space |
| `splits_rows.kara` | the table of longest common prefixes, `lcp(i, j) = lcp(i + 1, j + 1) + 1` when the values agree, built a row at a time from the bottom, keeping only the row below; the first condition's row 0, which would come last, read first by `take_while(..).count()`. O(n^2) time, O(n) space |
| `splits_hashes.kara` | polynomial hashes of every prefix under two primes, in a `struct` with its own `impl`, so any run's hash comes from two prefixes and a power; two runs taken as equal when both hashes agree, through a closure over `all`. O(n^2) |
| `splits_borders.kara` | the prefix function of each suffix: by Fine and Wilf's theorem, the first `2L` values repeat with period `L` exactly when their shortest period, `2L - π[2L - 1]`, divides `L`, which answers both conditions. O(n^2) |
| `splits_solution.kara` | a Rust solution as LeetCode's Rust users write it: the whole table of longest common prefixes as `vec![vec![0; n + 1]; n + 1]`, filled with `(0..n).rev()`, and every split tested in one `if`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (too short to split, every value the same, and a pattern repeated
three times), on one line; then 5000 values, the constraints' most,
from 0 to 50 (every value 0, the most splits there can be, random
values, and 0, 1, 2 repeated), on one line; then 2000 random arrays of
1 to 30 values from 0 to a top of 0 to 3, folded into a sum and a
checksum. `splits.py` mirrors the ★ arm, and its output is
byte-identical.

```
[2, 0, 0, 9, 3]
[10411667, 83, 3930372]
2000 random arrays: sum 76543, checksum 282071147
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every split into three non-empty parts, the parts copied
out, kept when the first is a prefix of the second or the second a
prefix of the third, a prefix compared element by element. It draws
2000 random arrays of 1 to 12 values from 0 to a top of 0 to 2, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to `(n - 1)(n - 2) / 2`, the number of splits |
| P3 | every value `v` renamed `3v + 1`: the same answer |
| P4 | a value seen nowhere else put last: an answer no less |
| P5 | a value seen nowhere else put first: at least as many as the old array's splits whose second part is a prefix of the third |
| P6 | each arm agrees with at least three of the other four |

P5 holds because each such split, moved one place on, keeps its second
and third parts. It prints `2000 arrays, sum 16575: checksum 82544142,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same arrays, the same parts compared, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M2 first dropped the room check on the second
condition, which changes nothing: the suffix at j agrees with the suffix
at i for no more places than remain after j, so an agreement of j - i
places already leaves room for them. It was replaced by the room check
on the first condition dropped.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the Z-box reuse taking the full mirror value | P1 427, P6 427 |
| M2 | ★: the first condition's room check dropped | P1 467, P6 467 |
| M3 | rows: the head's agreement counted one short | P1 664, P6 664 |
| M4 | rows: the row below never moved up | P1 735, P5 730, P6 735 |
| M5 | hashes: the power never raised past the first | P1 1589, P5 1525, P6 1589 |
| M6 | hashes: the first condition comparing one value short | P1 779, P6 779 |
| M7 | borders: a mismatch not falling back along the border chain | P1 4, P6 4 |
| M8 | borders: the period's divisibility not asked, only a border | P1 782, P6 782 |
| M9 | solution: the first condition's length test reversed | P1 1025, P6 1025 |
| M10 | solution: the table's next cell taken from the row, not the diagonal | P1 524, P5 126, P6 524 |

## Benchmarks

The bench runs the ★ arm on 5000 values, the constraints' most, from 0
to 2, drawn once; then 2 rounds, the r-th setting one value anew and
counting again, in all five languages. Every implementation prints `2
rounds over 5000 values: sum 5076, checksum 81216`. Kāra, Rust and Go
build a fresh Z-array for each suffix, as the ★ arm does; C writes each
into one buffer it allocates once per call.

BENCHTAB

## Verification

All five arms print the same output as `splits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `nums[i..]` passed where
a `ref Slice[i64]` is asked and indexed inside, `min(right - k, z[k -
left])`, `(0..n).map(|i| (0..n - i).take_while(|k| nums[k] == nums[i +
k]).count()).collect()`, a row of the table replaced whole with `below
= row;`, a `struct` built with the shorthand `Hashes { modulus, prefix,
power }`, a closure `same` that walks an array of two `Hashes` with
`all`, and a border chain walked by `while b > 0 and s[k] != s[b]`.
The Z-array arm, written with Rust's `let (mut left, mut right) = (0,
0);`, drew E0001, `mut` going before the whole pattern; one `karac fix`
run reported 3 fixes, writing `let mut (left, right) = (0, 0);`. The
differential's literal reading, written the same way, took the same fix.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `vec![vec![0; n + 1]; n +
1]` became `Vec.filled(n + 1, Vec.filled(n + 1, 0))`; both `&&` became
`and` and `||` `or`; and in the glue `&Vec<i64>` became `ref`, `|&x|`
lost its `&`, `Solution::` became `Solution.` and the closing `as i64`
was dropped. `(0..n).rev()`, `(i..n).rev()`, `j - i` on lengths and the
`i32` count returned passed as written. Its table holds `(n + 1)^2`
values, so on the 5000-value line it takes about 1.6 GB under the
interpreter and 30 seconds there.
