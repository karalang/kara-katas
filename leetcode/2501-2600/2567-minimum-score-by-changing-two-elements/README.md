# 2567. Minimum Score by Changing Two Elements

You are given an integer array `nums`. The **low** score of `nums` is
the minimum absolute difference between any two of its numbers, the
**high** score the maximum, and the **score** the sum of the two. You
may change the value of at most two elements. Return the minimum
possible score.

```
nums = [1,4,7,8,5]  ->  3    change 1 and 4 to 5: low 0, high 3
nums = [1,4,3]      ->  0    change 1 and 4 to 3
```

**Constraints:** `3 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `change.kara` ★ | one changed number set equal to another makes the low score 0, so the score is the spread of what is left; two changes do best on the ends of the sorted numbers: the two smallest, the two largest, or one of each. O(n log n) |
| `change_select.kara` | selection without sorting: one pass keeps the three smallest and three largest numbers, all the three choices need. O(n) |
| `change_naive.kara` | the statement as written: every pair of positions changed, set equal to a number left alone, and the spread of the rest; the least kept. O(n^3) |
| `change_rec.kara` | recursion on the sorted numbers: with changes left, the better of spending one on the smallest end or the largest; with none, the spread |
| `change_iter.kara` | iterators: the sorted numbers' `windows` of all but two, each window's last less its first, and the `min` |
| `change_solution.kara` | LeetCode's Rust template: a `mut nums: Vec<i32>` parameter, `sort_unstable`, and `*[..].iter().min().unwrap()` over the three spreads; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random arrays of 3 to 12 numbers to 50, and 20 of 3 to
100 numbers to 10^9, as a total and a checksum. The large group stops
at 100 numbers for the O(n^3) naive arm, which did not finish 20
arrays of up to 2000 numbers under the interpreter in five minutes.
`change.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against every pair of positions changed to every
pair of values from 0 to 9, the low and high scores taken over all
pairs, on 3000 random arrays of 3 to 6 numbers to 8, and the two agreed
on all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written. The
iter arm called `map` on `windows`, which returns a `Vec`; `check`
reports that an adaptor needs `.into_iter()` first (E0236), and `karac
fix` inserts it.

The template wrote `struct Solution;`, a `mut nums: Vec<i32>`
parameter, `|&x|` and a `Solution::` call. `check` reports 5 errors and
`karac fix` carries the arm in one call, reporting 9 edits: the
parameter becomes `nums: own Vec[i32]` with `let mut nums = nums;` in
the body, `sort_unstable` becomes `sort`, and the wrapper's `as i64`
widening is dropped. `*[..].iter().min().unwrap()` is left as written.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every pair of positions changed, each to any number the
array holds, and the low plus the high score of every result taken over
every pair of positions, the least kept. It checks 400 random arrays of
3 to 7 numbers to 20; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every number raised by 7: the same answer |
| P3 | every number tripled: three times the answer |
| P4 | every number taken from 100: the same answer |
| P5 | a copy of a number between the smallest and the largest added: an answer no smaller |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 1551: checksum 346819384,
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
| M1 | ★: the two smallest counted as one | P1 83, P4 180, P6 83 |
| M4 | ★: the numbers left unsorted | P1 314, P4 300, P5 211, P6 314 |
| M5 | ★: the larger of two ends | P1 180, P6 180 |
| M8 | select: the two smallest changed one wider | P1 83, P3 83, P4 180, P6 83 |
| M10 | select: one of each end read one further | P1 264, P4 253, P6 264 |
| M11 | select: the largest started at 25 | P1 400, P2 400, P3 400, P4 400, P6 400 |
| M12 | naive: only one changed | P1 387, P5 89, P6 387 |
| M15 | naive: the last never changed | P1 112, P5 102, P6 112 |
| M16 | naive: the last pair's spread kept | P1 284, P6 284 |
| M17 | rec: only the smallest changed | P1 195, P4 287, P6 195 |
| M18 | rec: one change | P1 383, P6 383 |
| M19 | rec: the spread plus one | P1 400, P3 400, P6 400 |
| M23 | iter: odd windows one wider | P1 224, P3 224, P5 203, P6 224 |
| M24 | iter: the widest window kept | P1 314, P6 314 |
| M26 | iter: the window of the smallest skipped | P1 97, P4 180, P6 97 |
| M29 | solution: the numbers capped at 15 | P1 150, P2 234, P3 249, P4 250, P6 150 |
| M31 | solution: one of each end read from the smallest | P1 81, P6 81 |

P1 and P6 kill all seventeen, P4 eight, P3 five, P5 four and P2 two.

Three of the thirty-one first edits were replaced, each crashing. Two
in the selection arm (the smallest never moved to the front, and the
largest pushed to the wrong place) left an `i64.MIN` or `i64.MAX`
starting value among the three kept, and the sums the harness takes of
the answer overflowed; the iter arm's windows read from their second
number ran past a one-number window. They became M7, M8 and M23.

Fourteen are not kept, and none survives. Thirteen fail exactly as a
kept edit: the two smallest counted as one, or read with the full
spread, in the ★, selection and template arms (M6, M9, M27, as M1); the
two largest counted as one in the ★ arm and the third largest read as
the second in the selection arm (M2, M7, as M26); one of each end never
tried in the ★ arm (M3, as M31); the numbers left unsorted in the
recursive, iter and template arms (M20, M25, M30, as M4); the naive
arm's spread one wide (M13, as M19); the recursive arm's worse end and
the template's largest spread (M21, M28, as M24); and the iter arm's
one change (M22, as M18). The other one (M14, the naive arm's first
number never changed) fails in a way of its own and is left out only
because each arm keeps three.

## Verification

Every arm prints the same output as `change.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.4 s, except the naive arm at 3.1 s,
and the differential 4.4 s; under `karac __mir-llvm-asan` the arms take
0.4 to 0.6 s and the differential 0.9 s.

## Benchmarks

The bench builds 600 arrays of 3000 numbers to 10^9 once from its own
generator, then makes 10 passes. Each pass raises one number of every
array (picked by the generator) by the pass, then asks every array,
starting at an offset the checksum so far picks, and folds each answer
plus the pass into the checksum. The bench uses the ★ arm in all five
languages (C sorts with `qsort`). Every implementation prints `10
passes over 600 arrays of 3000 numbers: checksum 868847465`.

BENCHTAB
