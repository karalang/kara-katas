# 3184. Count Pairs That Form a Complete Day I

Given an integer array `hours` representing times in hours, return an
integer denoting the number of pairs `i`, `j` where `i < j` and
`hours[i] + hours[j]` forms a complete day. A complete day is defined
as a time duration that is an exact multiple of 24 hours.

```
hours = [12, 12, 30, 24, 24]  ->  2
hours = [72, 48, 24, 3]       ->  3
```

**Constraints:** `1 <= hours.length <= 100`,
`1 <= hours[i] <= 10^9`.

## Approaches

Only each hour's remainder mod 24 matters: two hours make a whole day
when their remainders add to 0 or 24.

| file | mechanism |
|---|---|
| `day.kara` ★ | every pair `i < j` tried, its sum checked mod 24. O(n^2) |
| `day_counts.kara` | one pass, each hour paired with the earlier hours whose remainder completes the day, kept as an `Array[i64, 24]` of counts. O(n) |
| `day_groups.kara` | the hours grouped by remainder in a `Map`; remainders `r` and `24 - r` pair across their groups, and 0 and 12 within their own, `c (c - 1) / 2` ways. O(n) |
| `day_sorted.kara` | the remainders sorted, the 0s paired among themselves, then two pointers from both ends looking for sums of 24, runs of equal remainders multiplied and the 12s paired within their run. O(n log n) |
| `day_solution.kara` | a Rust solution as LeetCode's Rust users write it for this version: the double loop on `i32`, each hour reduced mod 24 before the sum so that two values near 10^9 do not overflow; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[5]`; 10^9 twice, each 16 past a whole day, so no pair; and 12,
36, 60 and 84, all six pairs); 100 multiples of 24, all 4950 pairs;
then 20000 random arrays of 1 to 100 hours, the constraints' longest,
alternately of 1 to 10^9 and of 1 to 48, folded into a checksum.
`day.py` mirrors the ★ arm, and its output is byte-identical.

```
[2, 3, 0, 0, 6]
4950
20000 random arrays: pair sum 1397972, checksum 833845159
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair `i < j` is tried, and its sum counts when it
is a whole number of 24-hour days, the days found by division and
multiplied back. It draws 2000 random arrays of 1 to 12 hours of 1 to
60, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | every hour raised by a day: the same count |
| P4 | an hour of 24 appended: one more for every hour that is a whole number of days |
| P5 | no more than the `n (n - 1) / 2` pairs there are |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, pair sum 1853: checksum
819229855, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same pairs,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: half days counted as whole | P1 991, P4 539, P6 991 |
| M2 | ★: an hour paired with itself | P1 824, P4 2000, P5 13, P6 824 |
| M3 | counts: an hour counted before it is looked up | P1 824, P4 2000, P5 13, P6 824 |
| M4 | counts: remainders taken mod 12 | P1 896, P4 539, P6 896 |
| M5 | groups: remainders 11 and 13 never paired | P1 113, P6 113 |
| M6 | groups: a group of c paired within as c^2 / 2 | P1 123, P4 342, P5 1, P6 123 |
| M7 | sorted: the whole-day hours never paired | P1 53, P4 390, P6 53 |
| M8 | sorted: a run of c 12s paired as c^2 / 2 | P1 74, P5 1, P6 74 |
| M9 | solution: half days counted instead | P1 1030, P4 746, P6 1030 |
| M10 | solution: the first hour never paired | P1 374, P2 502, P4 72, P6 374 |

## Benchmarks

The bench runs the ★ arm on 15000 arrays of 100 hours of 1 to 10^9,
the constraints' longest and largest, all drawn before any is answered,
in all five languages. Every implementation prints `15000 arrays of 100
hours: pair sum 3094917, checksum 495911717`.

BENCHTAB

## Verification

All five arms print the same output as `day.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 10 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; and in the
glue `|&x|` lost its `&`, `Solution::` became `Solution.` and the `as
i64` on the result was dropped. The `x as i32` cast was kept as
written.
