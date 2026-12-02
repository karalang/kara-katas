# 3185. Count Pairs That Form a Complete Day II

Given an integer array `hours` representing times in hours, return an
integer denoting the number of pairs `i`, `j` where `i < j` and
`hours[i] + hours[j]` forms a complete day. A complete day is defined
as a time duration that is an exact multiple of 24 hours.

```
hours = [12, 12, 30, 24, 24]  ->  2
hours = [72, 48, 24, 3]       ->  3
```

**Constraints:** `1 <= hours.length <= 5 * 10^5`,
`1 <= hours[i] <= 10^9`.

## Approaches

The problem of 3184 at 5000 times the length, so no arm tries the pairs
one by one: only each hour's remainder mod 24 matters, and two hours
make a whole day when their remainders add to 0 or 24.

| file | mechanism |
|---|---|
| `day.kara` ★ | one pass, each hour paired with the earlier hours whose remainder completes the day, kept as an `Array[i64, 24]` of counts. O(n) |
| `day_groups.kara` | the hours grouped by remainder in a `Map`; remainders `r` and `24 - r` pair across their groups, and 0 and 12 within their own, `c (c - 1) / 2` ways. O(n) |
| `day_sorted.kara` | the remainders sorted, the 0s paired among themselves, then two pointers from both ends looking for sums of 24, runs of equal remainders multiplied and the 12s paired within their run. O(n log n) |
| `day_halves.kara` | all 24 counts first, then every hour matched against all the hours that complete it, itself excluded when it is its own complement, and the total halved since each pair is met from both ends. O(n) |
| `day_solution.kara` | a Rust solution as LeetCode's Rust users write it: `cnt = [0i64; 24]` indexed `as usize`, the complement looked up before the hour is counted; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[5]`; 10^9 twice, each 16 past a whole day, so no pair; and 12,
36, 60 and 84, all six pairs); three arrays of 500000 hours, the
constraints' longest: all whole days, every one of the 124999750000
pairs counting, then hours of 1 to 10^9 and of 1 to 48; then 20000
random arrays of 1 to 100 hours, alternately of 1 to 10^9 and of 1 to
48, folded into a checksum. `day.py` mirrors the ★ arm, and its output
is byte-identical.

```
[2, 3, 0, 0, 6]
124999750000 5208218346 5208175259
20000 random arrays: pair sum 1376650, checksum 695148935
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

The differential prints `2000 arrays, pair sum 1907: checksum
955255860, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same pairs,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an hour counted before it is looked up | P1 810, P4 2000, P5 13, P6 810 |
| M2 | ★: remainders taken mod 12 | P1 907, P4 538, P6 907 |
| M3 | groups: remainders 11 and 13 never paired | P1 125, P6 125 |
| M4 | groups: a group of c paired within as c^2 / 2 | P1 139, P4 356, P6 139 |
| M5 | sorted: the whole-day hours never paired | P1 48, P4 403, P6 48 |
| M6 | sorted: a run of c 12s paired as c^2 / 2 | P1 94, P6 94 |
| M7 | halves: an hour matched with itself | P1 239, P4 602, P6 239 |
| M8 | halves: each remainder counted once at most | P1 460, P4 403, P6 460 |
| M9 | solution: an hour counted before it is looked up | P1 810, P4 2000, P5 13, P6 810 |
| M10 | solution: the complement taken mod 23 | P1 180, P2 92, P4 728, P6 180 |

## Benchmarks

The bench runs the ★ arm on 3 arrays of 500000 hours of 1 to 10^9, the
constraints' longest and largest, all drawn before any is answered,
each answered 32 rounds over, in all five languages. Every
implementation prints `3 arrays of 500000 hours, 32 rounds: pair sum
499993472896, checksum 759334625`.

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
which reported 11 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; `[0i64; 24]`
became `[0; 24]` and `0i64` became `0`, the default integer already
being `i64`; and in the glue `|&x|` lost its `&` and `Solution::`
became `Solution.`. The `x as i32` cast and the two `as usize` index
casts were kept as written: neither `karac check` nor `karac fix` says
anything about a `usize` index, though design.md keeps `usize` for FFI
and indexes with `i64`.
