# 2615. Sum of Distances

You are given a 0-indexed integer array `nums`. There exists an array
`arr` of length `nums.length`, where `arr[i]` is the sum of `|i - j|`
over all `j` such that `nums[j] == nums[i]` and `j != i`. If there is no
such `j`, set `arr[i]` to be 0. Return the array `arr`.

```
nums = [1,3,1,1,2]  ->  [5,0,3,4,0]
nums = [0,5,3]      ->  [0,0,0]
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `dist.kara` ★ | the indices are grouped by value in a `Map`; within a group in increasing order, the k-th index p is answered as p * k less the sum of the indices before it, plus the sum of those after it less p for each of them. O(n) |
| `dist_sweep.kara` | two sweeps with no grouping: each value keeps how many times it has been seen and the sum of those indices, so index i gains count * i - sum going left to right and sum - count * i going right to left. O(n) |
| `dist_naive.kara` | the statement read directly: for each index, every other index holding the same value, and the distances added up. O(n^2) |
| `dist_rec.kara` | recursion, divide and conquer: each half answered by a recursive call, and the pairs across the middle answered from each value's count and index sum on the other side. Depth: log n. O(n log n) |
| `dist_iter.kara` | iterators: the indices grouped by value with `fold`, and each index answered by `map` and `sum` over the distances to the others in its group |
| `dist_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `Vec<i64>` out, `use std::collections::HashMap`, `HashMap<i32, Vec<usize>>` filled with `or_insert_with(Vec::new)`, `vec![0i64; n]`, `groups.values()` and `for (k, &p) in places.iter().enumerate()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one number, a pair, four of one value, and two values
interleaved), then 2000 random arrays of 1 to 10 numbers up to 4 and 3
of 1500 numbers up to 20, as a total of every answer and a checksum.
`dist.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that adds `|i - j|` over every
other equal place, on 5000 random arrays of 1 to 12 numbers up to 5, and
the two agreed on all of them.

## Check and fix

The ★ arm was first written with `i as i64`, `places.len() as i64` and
a `let k = k as i64;` rebinding, as a Rust programmer would. `check`
reports three redundant casts (W0309: the value is already `i64`, as a
Kāra length and range index are) and `karac fix` removes them in one
call, the rebinding with them. The iter arm was first written with a
`|mut groups, i|` closure for its `fold`; `check` reports it (E0001: a
closure parameter takes no `mut`) and `karac fix` drops the `mut` and
writes `let mut groups = groups;` at the top of the body. `check` flagged
none of the other three Kāra arms.

The template wrote `use std::collections::HashMap;`, `Vec<i32>`,
`Vec<i64>` and `HashMap<i32, Vec<usize>>`, `HashMap::new()`,
`Vec::new`, `|&p|` and `|&x|` closures, `&x` and `&p` patterns, `as
i64` casts, `vec![0i64; n]`, `struct Solution;` and a `Solution::`
call. `check` reports 12 errors and `karac fix` carries the arm in one
call, reporting 26 edits. The `use` goes, as `Map` is in Kāra's prelude,
and `HashMap` becomes `Map`; the generic brackets, the struct and the
`::` paths take Kāra's spelling; `usize` becomes `i64` and the casts to
`i64` go with it, leaving `let q = p;` and `.map(|p| p)` behind; `vec!`
becomes `Vec.filled(n, 0)`; and the `&` leaves the patterns. The `as
i32` in the adapter stands. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every pair of places holding the same number, its distance
added to both. It checks 400 random arrays of 1 to 10 numbers up to 4,
all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the answer reversed |
| P3 | every number x renamed 3x + 1: the same answer |
| P4 | a copy with every number raised by 100 placed after it: the answer twice over |
| P5 | a new number of its own placed after each one: twice the answer at the old places, 0 at the new |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 10194: checksum 367386696,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the count after taken as m - k | P1 368, P2 368, P4 400, P5 400, P6 368 |
| M4 | ★: the first place of each group skipped | P1 325, P2 325, P4 325, P6 325 |
| M5 | ★: the sum before never grown | P1 282, P2 300, P4 325, P6 282 |
| M7 | sweep: the right sweep never run | P1 325, P2 325, P6 325 |
| M9 | sweep: the count never advanced going left to right | P1 218, P2 218, P4 218, P6 218 |
| M11 | sweep: the right sweep run left to right | P1 325, P6 325 |
| M12 | naive: every other place counted, equal or not | P1 356, P4 400, P5 400, P6 356 |
| M15 | naive: each distance one longer | P1 325, P5 325, P6 325 |
| M16 | naive: the last place never answered | P1 265, P2 310, P4 265, P5 265, P6 265 |
| M17 | rec: the base case at three | P1 181, P2 112, P5 181, P6 181 |
| M20 | rec: the right half never recursed into | P1 234, P2 256, P4 310, P5 145, P6 234 |
| M21 | rec: the left counts never advanced | P1 149, P2 203, P4 149, P5 75, P6 149 |
| M22 | iter: each place its own distance 1 | P1 400, P5 400, P6 400 |
| M23 | iter: the distances squared | P1 283, P5 325, P6 283 |
| M25 | iter: the distances halved | P1 325, P5 290, P6 325 |
| M30 | solution: the sum before grown by 1 | P1 303, P2 315, P4 325, P5 325, P6 303 |
| M31 | solution: the groups keyed by the number mod 3 | P1 225, P3 341, P4 341, P5 330, P6 225 |

P1 and P6 kill all seventeen, P5 twelve, P2 and P4 ten each, and P3
one.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit. Any slip that skews
the answer on every array with a repeated number, and skews it
differently on the array reversed, fails P1, P2 and P6 on all 325 such
arrays:
the sum after left out, the last place of each group skipped, the
counts not cleared between sweeps, the right sweep signed the other
way, only the places after, the distance signed, the left half never
answered across, the right half signed the other way, only the places
before, and the distances signed (M1, M6, M8, M10, M13, M14, M18, M19,
M24, M26, as M7). An edit that moves each place's answer by a multiple of
its own index, either way, fails on the same arrays (M3, M27, M28, M29,
as M2).

P3 was first a renaming to 7x + 3, and killed nothing: no arm reads a
number except to compare it, and the one edit that keys the groups by
the number mod 3 maps 7x + 3 to the same groups as x. Renamed 3x + 1,
every number falls in one group mod 3 and P3 kills that edit (M31);
the rest of the run was unchanged.

## Verification

Every arm prints the same output as `dist.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing
on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.29 to 0.78 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 4.3 s; the differential
takes 0.61 to 1.2 s.

## Benchmarks

The bench builds 50000 numbers up to 1000 once from its own generator,
then makes 200 passes, each giving 50 places the generator picks a new
number and asking for the distances, and folds their total plus the
pass into the checksum. It uses the ★ arm's grouping in all five
languages: a `Map` in Kāra, a `HashMap` in Rust, a map in Go and a dict
in Python, and in C a counting pass by value into one array of places,
as the values are at most 1000. Every implementation prints `200 passes
over 50000 numbers: checksum 5506615`, under both a `KARAC_AUTO_PAR=0`
build and a default one.

BENCHTAB
