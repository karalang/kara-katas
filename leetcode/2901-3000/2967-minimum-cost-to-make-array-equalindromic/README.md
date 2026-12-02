# 2967. Minimum Cost to Make Array Equalindromic

You are given a **0-indexed** integer array `nums` having length `n`.

You are allowed to perform a special move **any** number of times
(**including zero**) on `nums`. In one **special move** you perform
the following steps **in order**:

- Choose an index `i` in the range `[0, n - 1]`, and a **positive**
  integer `x`.
- Add `|nums[i] - x|` to the total cost.
- Change the value of `nums[i]` to `x`.

A **palindromic number** is a positive integer that remains the same
when its digits are reversed. An array is considered **equalindromic**
if all the elements in the array are equal to an integer `y`, where
`y` is a **palindromic number** less than `10^9`.

Return *an integer denoting the **minimum** possible total cost to
make* `nums` ***equalindromic** by performing any number of special
moves.*

```
nums = [1, 2, 3, 4, 5]       ->  6
nums = [10, 12, 13, 14, 15]  ->  11
nums = [22, 33, 22, 33, 22]  ->  22
```

**Constraints:** `1 <= n <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `equal.kara` ★ | the cost of moving everything to y falls until the median and rises after it, so the best palindrome is the nearest one at or below the median or at or above it; each found by stepping from the median and reversing the digits arithmetically. O(n log n), plus the walks |
| `equal_mirror.kara` | mirrored halves: the median's first half, one less or one more, mirrored onto the second, with the all-nines one digit shorter and 10..01 one digit longer; the best candidate on each side compared. O(n log n) |
| `equal_search.kara` | the palindromes of one length rise with their first half, so the last at most the median and the first at least it are found by bisecting the halves; each cost from prefix sums and a `partition_point`. O(n log n) |
| `equal_select.kara` | no sort: the median by quickselect, then a walk outward a step at a time on both sides, a number a palindrome when its text reads the same reversed. O(n) on average, plus the walk |
| `equal_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `is_pal` comparing `x.to_string()` with `chars().rev().collect::<String>()`, and the cost as a closure `\|y: i32\| -> i64 { .. }`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The walks are short: a 9-digit palindrome is fixed by its first five
digits, so one is never more than about 10^4 away.

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, up to 10^9, and 10^5 copies of 10^9; then a
total and a checksum over 2000 random cases of 1 to 60 numbers up to
100, 10^5 or 10^9. `equal.py` mirrors the ★ arm and its output is
byte-identical.

```
6 11 22
26356083546476 100000
2000 random cases: 5117041167464 total cost, checksum 570645739
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every y from 1 to 999 taken in turn, kept when its
digits read the same both ways, and the least total of |x - y| over
the kept ones. With every number at most 300, 303 is always closer
than anything past 999. It draws 2000 random cases of 1 to 12 numbers
up to 9, 50 or 300, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same cost |
| P3 | every number written twice: twice the cost |
| P4 | never below the cost of moving everything to the median |
| P5 | at most the cost of moving everything to 1, and 0 exactly when every number is one palindrome |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 330553 total cost: checksum
677985334, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the palindrome below the median tried | P1 323, P6 323 |
| M2 | ★: the walk started at the smallest number, not the median | P1 1566, P6 1566 |
| M3 | mirror: the all-nines palindrome one digit shorter never tried | P1 1, P6 1 |
| M4 | mirror: the half one less never mirrored | P1 90, P6 90 |
| M5 | search: the numbers above y counted one short | P1 2000, P3 2000, P5 303, P6 2000 |
| M6 | search: the halves searched from one digit too long | P1 1903, P5 725, P6 1903 |
| M7 | select: the median itself skipped on the way down | P1 395, P5 9, P6 395 |
| M8 | select: only the palindrome below the median tried | P1 323, P6 323 |
| M9 | solution: the walk started at the largest number | P1 1499, P5 372, P6 1499 |
| M10 | solution: each distance taken with its sign | P1 1913, P4 1913, P5 1485, P6 1913 |

## Benchmarks

The bench draws 1000 arrays of 1000 numbers up to 10^9, all first,
then answers each 3 times by the ★ arm in all five languages, every
cost folded into the checksum. The work is the sort and the walks to
the nearest palindromes. Every implementation prints `1000 arrays of
1000 numbers, 3 rounds: checksum 92394985`.

BENCHTAB

## Verification

All five arms print the same output as `equal.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of my arms took `karac fix`. The mirror arm wrote `10.pow(length
/ 2)` with an `i64` exponent, refused (E0200) as Rust refuses it, and
the fix added `as u32` to all three; the search arm wrote `let (mut
lo, mut hi) = ..`, and the fix moved `mut` before the pattern. The
differential's P3 first doubled the numbers with `flat_map(|x| [x,
x].to_vec())`; `flat_map` takes an `Iterator`, not a collection, and
the check said so (E0200) and the fix added `.into_iter()`. The select
arm's `let back: String = text.chars().rev().collect();` checked clean.

LeetCode's Rust template took 21 `karac fix` edits in one run, the
wrapper included. The fix lifted the nested `is_pal` out of the method
to the top level, and rewrote its `s.chars().rev().collect::<String>()
== s` as `String.from_iter(s.chars().rev()) == s`. The closure's `->
i64` return moved onto its binding, `let cost: Fn(i32) -> i64 = |y:
i32| { .. }`; `struct Solution {}` came for the `impl`; the `mut nums:
Vec<i32>` parameter became `nums: own Vec[i32]` rebound by `let mut
nums = nums;`; both `!is_pal(..)` became `not is_pal(..)`; the
`&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took `.`,
and the `|&x|`s lost their `&`. `(x - y).abs() as i64` and the `.sum()`
it feeds passed as written.
