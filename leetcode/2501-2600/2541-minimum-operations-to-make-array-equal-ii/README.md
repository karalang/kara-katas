# 2541. Minimum Operations to Make Array Equal II

You are given two integer arrays `nums1` and `nums2` of equal length `n`
and an integer `k`. You can perform the following operation on `nums1`:

- Choose two indexes `i` and `j` and increment `nums1[i]` by `k` and
  decrement `nums1[j]` by `k`. In other words, `nums1[i] = nums1[i] + k`
  and `nums1[j] = nums1[j] - k`.

`nums1` is said to be **equal** to `nums2` if for all indices `i` such
that `0 <= i < n`, `nums1[i] == nums2[i]`.

Return the **minimum** number of operations required to make `nums1`
equal to `nums2`. If it is impossible to make them equal, return `-1`.

```
nums1 = [4,3,1,4], nums2 = [1,3,7,1], k = 3   ->  2
nums1 = [3,8,5,2], nums2 = [2,4,1,6], k = 1   ->  -1
```

**Constraints:** `n == nums1.length == nums2.length`; `2 <= n <= 10^5`;
`0 <= nums1[i], nums2[j] <= 10^9`; `0 <= k <= 10^5`.

## Approaches

An operation moves `k` from one value to another, so each value's
difference from its target must be a multiple of `k`, the surpluses
must equal the deficits, and each operation clears one step of `k` from
a surplus and one from a deficit. With `k` = 0 nothing moves.

| file | mechanism |
|---|---|
| `ops.kara` ★ | one pass: each difference a multiple of `k` or the answer is -1, the steps up and down summed apart, and the answer the steps down when the two agree. O(n) |
| `ops_sums.kara` | by sums: the differences multiples of `k` that sum to 0, and the answer the total of their absolute values over `2k`. O(n) |
| `ops_naive.kara` | the operations carried out: each value with a surplus paired with each with a deficit in turn, as many operations as both allow made between them, and the answer the operations made if every value then meets its target. O(n^2) |
| `ops_rec.kara` | recursion: the ★ arm's pass as a recursion on the index carrying the steps up and down, ending early at a remainder; tail calls, as deep as the arrays are long |
| `ops_iter.kara` | iterators: the differences from a `zip`, each `map`ped to its steps as an `Option` (`None` where `k` does not divide it), and a `try_fold` that stops at the first `None` and sums the steps up and down |
| `ops_solution.kara` | LeetCode's Rust template: two `Vec<i32>` and an `i32` in, `i64` out; the ★ arm's pass over the values widened to `i64`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and six
more (`k` = 0 with equal arrays and with unequal ones, a lone surplus,
one value, 10^9 moved one at a time, and a value that needs no move);
then 2000 random cases of 1 to 6 values to 10 with `k` to 3, and 20 of
1 to 1000 values to 4 * 10^8 with `k` to 10^5, three in four of them
with starts a balanced number of steps of `k` from their targets, as
how many are possible, their operations and a checksum. `ops.py`
mirrors the ★ arm and its output is byte-identical, and the mirror was
checked on 3000 random cases of 1 to 4 values against a breadth-first
search over the arrays one operation apart, and the two agreed on every
case. The harness's random cases start at one value, below the
constraint's two, which every arm takes. The naive arm runs in under
seven seconds under `karac __mir-run` at 1000 values; the bench takes
cases of 10^5.

## Check and fix

`check` reported nothing on the five Kāra arms as first written.

The template wrote `struct Solution;`, `Vec<i32>` twice in the method
and twice in the adapter, `let (mut plus, mut minus) = (0i64, 0i64);`
and a `Solution::min_operations` call. `check` reports those 8 errors
and `karac fix` carries the arm in one call, reporting 15 edits, among
them `let mut (plus, minus) = (0, 0)`. The `*a as i64 - *b as i64`
widening and the `nums1 == nums2` comparison of the two `Vec`s stand as
written. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the fewest operations by a breadth-first search over the
arrays one operation apart, each value kept within `k` of the span
between its start and its target, which a shortest sequence never needs
to leave. It checks 300 random cases of 1 to 4 values to 6 with `k` to
3, three in four of them balanced; 50 with `k` = 0, half of them equal;
and 50 balanced ones with `k` = 1. All are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the arrays swapped: the same answer |
| P3 | both arrays reversed: the same answer |
| P4 | `k` then 0 appended to the first, 0 then `k` to the second: one more operation when `k` > 0, else the same answer |
| P5 | a possible case with its first start raised by 1: impossible |
| P6 | each arm agrees with at least three of the other five |

P5 holds only for a possible case: raising a start by 1 can also make
an impossible case possible, by evening out its surpluses and deficits
(`[2]` to `[3]` with `k` = 1). The differential prints `400 cases, 311
possible: checksum 507161516, 14400 checks over 6 arms: 0 failures`
under every lane in Verification; the count and checksum of the literal
answers were checked against a Python search of its own. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: `k` = 0 always possible | P1 38, P5 118, P6 38 |
| M3 | ★: both directions counted | P1 161, P4 231, P6 161 |
| M5 | ★: the last value never looked at | P1 158, P3 37, P4 100, P5 69, P6 158 |
| M7 | sums: the balance not checked | P1 22, P5 114, P6 22 |
| M8 | sums: equal arrays refused | P1 150, P4 70, P6 150 |
| M10 | sums: a difference refused unless it is a multiple of `2k` | P1 114, P4 117, P6 114 |
| M11 | naive: one operation a pair | P1 73, P3 10, P4 63, P6 73 |
| M14 | naive: the surplus read from the starts, not the values so far | P1 28, P2 7, P3 7, P4 161, P6 28 |
| M15 | naive: the pairs from the second value on | P1 64, P2 142, P3 125, P6 64 |
| M16 | rec: a remainder skipped | P1 14, P5 57, P6 14 |
| M17 | rec: a deficit added with its sign | P1 161, P4 70, P6 161 |
| M18 | rec: the difference of the steps returned when they disagree | P1 17, P2 22, P4 17, P5 109, P6 17 |
| M23 | iter: a remainder's steps rounded up | P1 3, P2 6, P5 1, P6 3 |
| M24 | iter: any totals taken | P1 22, P2 22, P5 114, P6 22 |
| M25 | iter: the fold seeded with one step up | P1 236, P2 10, P6 236 |
| M26 | solution: the difference the other way, plus one | P1 232, P2 4, P4 2, P6 232 |
| M27 | solution: the minus total returned while the plus is no larger | P1 10, P2 22, P5 9, P6 10 |

P1 and P6 kill all seventeen, P4 nine, P2 and P5 eight each, and P3
four.

Three of the edits were replaced. One crashed: the sums arm with `k` =
0 never refused divides by zero. Two are equivalent: the sums arm
counting twice the surpluses for the distance, since a balanced case's
surpluses are half of it, and the iter arm zipping the arrays the other
way round, since the steps up and down only trade places. They became
the edits listed above as M8, M10 and M25.

The first version of the differential had P5 for every case, and every
arm failed it on 42: raising a start by 1 makes `[2]` to `[3]` with `k`
= 1 possible. It was narrowed to the possible cases.

Fourteen are not kept, and none survives. Seven fail exactly as a kept
one: the ★ arm's surplus and deficit not compared (M2) as the iter
arm's any totals (M24); the ★ and iter arms' remainder skipped or
counted as no step (M4, M22) as the rec arm's (M16); the sums arm's
distance over `k` (M6) as the ★ arm's both directions (M3); the rec
arm's walk ending a value early (M19) as the ★ arm's last value (M5);
its `k` = 0 always possible (M20) as the ★ arm's (M1); and the iter
arm's deficits counted as surpluses (M21) as the rec arm's sign (M17).
The other seven (M9, M12, M13, M28, M29, M30, M31) fail in ways of
their own, in arms that already hold their kept edits.

## Verification

Every arm prints the same output as `ops.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 s, the naive arm 6.7 s, and the
differential 0.7 s; under `karac __mir-llvm-asan` the arms take 0.4 to
1.1 s and the differential 0.7 s.

## Benchmarks

The bench builds 40 cases of 10^5 values once from its own generator:
targets to 4 * 10^8 and a `k` from 1 to 10^5, each start its target
lifted by `3k` and moved by -3 to 3 steps of `k`, each odd position
undoing the one before, so that the steps balance and the pass reads
every value. It then makes 10 passes. Each pass asks every case,
starting at an offset the checksum so far picks, and folds each answer
plus the pass into the checksum. The bench reads each case as `let
(nums1, nums2, k) = ref cases[..]`. The bench uses the ★ arm in all five
languages. Every implementation prints `10 passes over 40 cases of
100000 values: checksum 510259402`.

BENCHTAB
