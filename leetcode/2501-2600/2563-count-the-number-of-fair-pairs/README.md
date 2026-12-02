# 2563. Count the Number of Fair Pairs

Given a 0-indexed integer array `nums` of size `n` and two integers
`lower` and `upper`, return the number of fair pairs. A pair `(i, j)` is
**fair** if `0 <= i < j < n` and `lower <= nums[i] + nums[j] <= upper`.

```
nums = [0,1,7,4,4,5], lower = 3, upper = 6   ->  6
nums = [1,7,9,2,5],   lower = 11, upper = 11 ->  1
```

**Constraints:** `1 <= nums.length <= 10^5`; `nums.length == n`;
`-10^9 <= nums[i] <= 10^9`; `-10^9 <= lower <= upper <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `pairs.kara` ★ | the order of a pair does not change its sum, so sort; for each number the fair partners after it are one run, bounded by two `partition_point` searches on the tail. O(n log n) |
| `pairs_two.kara` | two pointers: the pairs with a sum at most `upper` less those at most `lower - 1`, each counted by pointers walking in from both ends of the sorted numbers. O(n log n) |
| `pairs_naive.kara` | the statement as written: every pair `i < j` tested. O(n^2) |
| `pairs_rec.kara` | divide and conquer as a merge sort counts: the pairs within each half by recursion, the pairs across the halves by two pointers over the sorted halves, then the halves merged. O(n log n) |
| `pairs_iter.kara` | iterators: the sorted numbers `enumerate`d, each `map`ped to the size of its run of fair partners, and `sum`med |
| `pairs_solution.kara` | LeetCode's Rust template: a `mut nums: Vec<i32>` parameter, `sort_unstable`, `partition_point` on `&nums[i + 1..]`, `i64` sums; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random cases of 1 to 12 numbers from -20 to 20 with
bounds from -20 to 20, and 20 of 1 to 2000 numbers from -10^9 to 10^9
with bounds in the same range, as a total and a checksum. `pairs.py`
mirrors the ★ arm with `bisect` and its output is byte-identical. The
mirror was checked against every pair tried by brute force on 20000
random cases of 1 to 12 numbers (to 3, to 20 and to 10^9, bounds up to
twice that), and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written. The
merge-sort arm wrote Rust's `let (mut from, mut to) = ..` twice; `check`
reports 4 errors and `karac fix` makes 6 edits, each to
`let mut (from, to) = ..`.

The template wrote `struct Solution;`, a `mut nums: Vec<i32>` parameter,
`&nums[i + 1..]`, `|&y|` patterns, `as i64` widenings and a `Solution::`
call. `check` reports 7 errors, among them E0002 for the parameter's
`mut` ("a parameter's mode is written in its type"), and `karac fix`
carries the arm in one call, reporting 15 edits: the parameter becomes
`nums: own Vec[i32]` with `let mut nums = nums;` in the body, the `&`s
go, `sort_unstable` becomes `sort`, and the `as i64` widenings of an
`i32` added to an `i64` are dropped. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every pair `i < j` tried, its sum held against the bounds. It
checks 400 random cases of 1 to 10 numbers from -20 to 20 with bounds
from -45 to 45; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every number negated and the bounds negated and swapped: the same answer |
| P3 | the bounds split at their middle: the two answers add up to it |
| P4 | every number raised by 3 and both bounds by 6: the same answer |
| P5 | the first number put again at the end: the answer plus the numbers whose sum with the first is fair |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 2583: checksum 50654339,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the lower bound taken as strict | P1 56, P2 89, P3 79, P5 17, P6 56 |
| M3 | ★: the numbers left unsorted | P1 147, P2 161, P5 140, P6 147 |
| M6 | ★: the partners after the next one | P1 267, P5 139, P6 267 |
| M8 | two: one pair counted per step | P1 229, P5 232, P6 229 |
| M9 | two: the wrong pointer moved | P1 211, P5 154, P6 211 |
| M11 | two: the bound strict | P1 83, P2 132, P5 32, P6 83 |
| M13 | naive: pairs of neighbours only | P1 240, P5 219, P6 240 |
| M14 | naive: the upper bound ignored | P1 189, P2 279, P3 283, P5 171, P6 189 |
| M15 | naive: the sum read as a difference | P1 227, P4 211, P5 226, P6 227 |
| M18 | rec: the merge left out | P1 157, P2 157, P5 169, P6 157 |
| M19 | rec: the right half not counted | P1 219, P2 167, P5 214, P6 219 |
| M20 | rec: the left values walked from the largest | P1 171, P2 168, P5 147, P6 171 |
| M22 | iter: the tail from the number itself | P1 276, P5 139, P6 276 |
| M23 | iter: the upper search strict | P1 52, P2 89, P3 70, P5 13, P6 52 |
| M26 | iter: the first number skipped | P1 232, P2 199, P5 166, P6 232 |
| M27 | solution: the bounds swapped in the call | P1 282, P3 119, P5 249, P6 282 |
| M28 | solution: the numbers capped at 10 | P1 93, P2 161, P4 69, P5 57, P6 93 |

P1, P5 and P6 kill all seventeen, P2 ten, P3 four and P4 two.

None of the thirty-one first edits survived, crashed or failed
differently under the two backends, so none was replaced.

Fourteen are not kept, and none survives. Nine fail exactly as a kept
edit: the lower bound made exclusive in four other arms (the two
pointers' count at `lower`, the merge's strict window, the iter and
template arms' inclusive search: M7, M17, M25, M30, as M1); the ★
arm's upper search strict (M2, as M23); the ★ and template arms' tail
from the number itself (M4, M29, as M22); and the iter and template
arms' sort left out (M24, M31, as M3). Two fail alike, every ordered
pair counted (M5, the ★ arm searching from the start; M12, the naive
arm's inner loop from 0). The other three (M10, the two pointers' upper
count one past; M16, the naive arm's last number never paired; M21, the
recursion stopping at a run of two) fail in ways of their own and are
left out only because each arm keeps three.

## Verification

Every arm prints the same output as `pairs.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 1.0 s, except the O(n^2) naive arm at
11 s on its 20 arrays of up to 2000 numbers, and the differential 0.7 s;
under `karac __mir-llvm-asan` the arms take 0.5 to 1.3 s and the
differential 0.7 s.

## Benchmarks

The bench builds 300 arrays of 2000 numbers from -10^9 to 10^9 once from
its own generator, then makes 10 passes. Each pass raises one number of
every array (picked by the generator) by the pass, then asks every
array, starting at an offset the checksum so far picks, with bounds the
generator draws, and folds each answer plus the pass into the checksum.
The bench uses the ★ arm in all five languages (C sorts with `qsort`,
Python searches with `bisect`). Every implementation prints `10 passes
over 300 arrays of 2000 numbers: checksum 59004266`.

BENCHTAB
