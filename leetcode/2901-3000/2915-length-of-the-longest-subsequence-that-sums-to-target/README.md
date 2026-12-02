# 2915. Length of the Longest Subsequence That Sums to Target

You are given a **0-indexed** array of integers `nums`, and an integer
`target`.

Return *the **length of the longest subsequence** of* `nums` *that sums
up to* `target`. *If no such subsequence exists, return* `-1`.

A **subsequence** is an array that can be derived from another array by
deleting some or no elements without changing the order of the
remaining elements.

```
nums = [1, 2, 3, 4, 5],    target = 9  ->  3
nums = [4, 1, 3, 2, 1, 5], target = 7  ->  4
nums = [1, 1, 5, 4, 5],    target = 3  ->  -1
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 1000`;
`1 <= target <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `longest.kara` ★ | a 0/1 knapsack on the count: `best[s]` is the longest subsequence so far that sums to `s`, -1 when none does, and each number is taken at most once by walking the sums downward. O(n · target), one row |
| `longest_table.kara` | the knapsack as a full table, `best[i][s]` over the first `i` numbers, each row built from the one before by skipping or taking a number, `None` for a sum out of reach. O(n · target) time and space |
| `longest_memo.kara` | top down: the longest subsequence from index `i` on that sums to `rest`, skip or take, memoized by `(i, rest)`. O(n · target) states |
| `longest_fold.kara` | the knapsack as a `fold` over the numbers: each one maps the previous row of `Option` lengths to a fresh one, built by `map` over the sums. O(n · target) |
| `longest_solution.kara` | a Rust solution as LeetCode's Rust users write it: an `i32` `vec![-1; t + 1]` indexed by `usize`, walked downward with `.rev()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000 ones
with target 1000, LeetCode's most; then the count of cases with no
subsequence, the total length and a checksum of 303 random cases, 300
of 1 to 200 numbers and 3 of 1000, from 1 to a random bound up to 1000,
with targets up to 1000. `longest.py` mirrors the ★ arm and its output
is byte-identical.

```
3 4 -1
1000
303 random cases: 36 with no subsequence, lengths total 4294, checksum 812361484
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subset of the numbers tried, the largest whose
sum is the target kept, -1 when none is. It draws 1500 random cases of
1 to 12 numbers, then 300 of up to 120 that the literal reading is not
asked, numbers up to a random bound up to 20 and targets up to half
their most, all before any arm answers.

| | property |
|---|---|
| P1 | up to 12 numbers, the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | a number above the target appended: the same answer |
| P4 | the target itself appended as a number: the answer, or 1 if there was none |
| P5 | the answer is -1 or between 1 and n, and with the sum of every number as the target it is n |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 471 of the first 1500 with no
subsequence: checksum 51732988, 54000 checks over 5 arms: 0 failures`
under every lane in Verification, and a Python search over the same
cases gives the same count and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the sums walked upward, a number taken again | P1 1035, P5 1501, P6 1298 |
| M2 | ★: the last way to a sum kept, not the longest | P1 310, P2 591, P4 1127, P6 561 |
| M3 | table: a number may never be skipped | P1 783, P2 458, P3 431, P4 332, P6 1053 |
| M4 | table: a number never taken to reach exactly itself | P1 1029, P4 1800, P5 1800, P6 1321 |
| M5 | memo: a number equal to the rest never taken | P1 1029, P4 1800, P5 1800, P6 1321 |
| M6 | memo: a dead end taken as an empty subsequence | P1 358, P5 145, P6 363 |
| M7 | fold: a sum out of reach forgets the row | P1 975, P3 58, P4 1800, P6 1263 |
| M8 | fold: a taken number not counted | P1 1029, P4 1800, P5 1800, P6 1321 |
| M9 | solution: the sum equal to the number skipped | P1 1029, P4 1800, P5 1800, P6 1321 |
| M10 | solution: unreachable sums built on | P1 358, P5 145, P6 363 |

## Benchmarks

The bench draws 40 cases of 1000 numbers, LeetCode's most, each from 1
to a random bound up to 200, with targets from 500 to 1000, all first,
then answers each 5 times by the ★ arm in all five languages. Every
implementation prints `40 cases of 1000 numbers, 5 rounds: lengths
total 29885, checksum 111034700`.

BENCHTAB

## Verification

All five arms print the same output as `longest.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The table and fold
arms merge the skip and take options with a `match` on the pair of
`Option`s and read the answer out with `?? -1`.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the two `as usize` became `as i64`, Kāra's index
type; `vec![-1i32; t + 1]` became `Vec.filled(t + 1, -1i32)`; the
`&x` patterns lost their `&`; `Solution::` took `.`, and the `as i64`
widening the answer was dropped as lossless.
