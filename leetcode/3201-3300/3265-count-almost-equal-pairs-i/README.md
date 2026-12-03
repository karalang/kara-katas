# 3265. Count Almost Equal Pairs I

You are given an array `nums` consisting of positive integers. Two
integers `x` and `y` are **almost equal** if both can become equal
after performing the following operation at most once: choose either
`x` or `y` and swap any two digits within the chosen number. Return the
number of indices `i < j` such that `nums[i]` and `nums[j]` are almost
equal. An integer may have leading zeros after the operation.

```
nums = [3, 12, 30, 17, 21]  ->  2
nums = [1, 1, 1, 1, 1]      ->  10
nums = [123, 231]           ->  0
```

**Constraints:** `2 <= nums.length <= 100`, `1 <= nums[i] <= 10^6`.

## Approaches

A swap can only shorten a number, by moving a 0 to its front, so of two
almost equal numbers with different lengths the longer one is the one
swapped; with equal lengths the same swap works in either.

| file | mechanism |
|---|---|
| `pairs.kara` ★ | sorted ascending, each number lists every value one swap of its own digits makes, itself included, as a `Set`, and counts the earlier numbers holding one of them in a `Map`. O(n log n + n d^2) |
| `pairs_brute.kara` | every pair compared digit by digit, the shorter padded with zeros: almost equal when no position differs, or exactly two do with crossed digits. O(n^2 d) |
| `pairs_mutual.kara` | the definition pair by pair: each number's one-swap values in a `Vec`, and a pair counted when either holds the other. O(n^2 d^2) |
| `pairs_padded.kara` | no sorting: every number written with seven digits, so that one swap in either padded form makes the other exactly when the numbers are almost equal, and a `Map` of padded forms seen so far. O(n d^2) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable`, a `HashSet` of swaps made on `x.to_string().into_bytes()` and parsed back with `parse::<i32>()`, and a `HashMap` counted with `entry(x).or_insert(0)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (a swap that makes a leading zero, two swaps needed, and equal
numbers), on one line; 100 numbers, the constraints' most (one or two
swaps of 1234567, one or two swaps of 1000000, and random numbers up to
10^6), on one line; then 3000 random arrays of 2 to 30 numbers, each
0 to 2 random swaps of one of seven bases, folded into a sum and a
checksum. `pairs.py` mirrors the ★ arm, and its output is
byte-identical.

```
[2, 10, 0, 6, 0, 10]
650 4950 0
3000 random arrays: pair sum 52883, checksum 905622612
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each pair, every value one swap of two digits makes
in either number, the digits taken arithmetically rather than as text,
and the pair counted when either number's values hold the other. It
draws 2000 random arrays of 2 to 10 numbers, each 0 to 2 random swaps
of one of nine bases rich in zeros, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | the array written twice: four times the count, plus `n` |
| P4 | every number multiplied by 10: the same count |
| P5 | at least the pairs of equal numbers, at most every pair |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, pair sum 4949: checksum 878037333, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, swapping the characters of `str(x)`, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the numbers taken largest first | P1 914, P6 914 |
| M2 | ★: each number seen at most once | P1 441, P3 1491, P5 91, P6 441 |
| M3 | brute: any two differing positions accepted | P1 1516, P6 1516 |
| M4 | brute: the digits compared only as far as the shorter number | P1 1079, P6 1079 |
| M5 | mutual: only the first number of a pair swapped | P1 598, P2 790, P3 790, P6 598 |
| M6 | mutual: a swap never undone, so later values take several | P1 371, P4 396, P6 371 |
| M7 | padded: the last digit never swapped | P1 769, P4 769, P6 769 |
| M8 | padded: only swaps of equal digits made | P1 1136, P6 1136 |
| M9 | solution: each number counted once however often it occurs | P1 441, P3 1491, P5 91, P6 441 |
| M10 | solution: the number itself left out of its own values | P1 850, P3 1938, P4 387, P5 337, P6 850 |

## Benchmarks

The bench runs the ★ arm on 4500 arrays of 100 numbers, the
constraints' most, each number 0 to 2 random swaps of one of four
7-digit bases, all drawn before any is answered, in all five languages.
Each language builds a fresh hash set of swapped values per number,
through the decimal text and back, as the Kāra arm does; C uses a small
open-addressing table of its own. Every implementation prints `4500
arrays of 100 numbers: pair sum 3619488, checksum 232173036`.

BENCHTAB

## Verification

All five arms print the same output as `pairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm did not check as I first wrote it, and `karac fix` repaired
all three of its errors and one in the harness.
`String.from_iter(swapped.iter())` was refused
(E_WHERE_CLAUSE_ASSOC_TYPE_EQ_NOT_SATISFIED) because the iterator yields
`ref char`, and fix added `.cloned()`; `seen.get(v).copied()` twice was
refused with E0236, Kāra having no `copied` on an `Option[ref T]`, and
fix rewrote both to `.cloned()`; the harness's `.map(|c|
c.to_digit(10).unwrap()).collect()` into a `Vec[i64]` was refused with
E0200, since `collect` does not widen the `u32` digits, and fix wrapped
each in `as i64`. The padded arm's `seen[form] =
seen.get(form).cloned().unwrap_or(0) + 1` with a `String` key was
refused with E0500: an index assignment moves its key before its value
is computed, so `form` was gone by the `get`; fix computed the value
into a `let` first. The brute and mutual arms checked clean as written,
among them a `match` on `differ.len()` with a guardless `2 =>` arm, and
`made[i].contains(nums[j])`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 31 fixes; a second run found nothing left. The `use
std::collections::{HashMap, HashSet}` line became `struct Solution {}`;
`mut nums: Vec<i32>` became `nums: own Vec[i32]` with `let mut nums =
nums;`; `sort_unstable()` became `sort()`; `HashMap` and `HashSet`
became `Map` and `Set`; `x.to_string().into_bytes()` became
`x.to_string().bytes().to_vec()`; `String::from_utf8(..).unwrap()
.parse::<i32>()` became `i32.parse(String.from_utf8(..).unwrap())`; `for
&x in &nums` and `for y in &set` became `for x in ref nums` and `for y
in ref set`; `cnt.get(y).unwrap_or(&0)` lost its `&`; and `let mut ans =
0` gained `: i32`. `*cnt.entry(x).or_insert(0) += 1` passed as written.
