# 3169. Count Days Without Meetings

You are given a positive integer `days` representing the total number
of days an employee is available for work, starting from day 1, and a
2D array `meetings` of size `n` where `meetings[i] = [start_i, end_i]`
are the first and last days of meeting `i`, inclusive. Return the count
of days when the employee is available for work but no meetings are
scheduled. Meetings may overlap.

```
days = 10, meetings = [[5, 7], [1, 3], [9, 10]]  ->  2
days = 5,  meetings = [[2, 4], [1, 3]]           ->  1
days = 6,  meetings = [[1, 6]]                   ->  0
```

**Constraints:** `1 <= days <= 10^9`, `1 <= meetings.length <= 10^5`,
`1 <= meetings[i][0] <= meetings[i][1] <= days`.

## Approaches

`days` is too large to walk, so every arm works from the meetings'
ends in sorted order: the free days are the gaps between the stretches
the meetings cover.

| file | mechanism |
|---|---|
| `days.kara` ★ | the meetings sorted by start, and a sweep keeping the last day covered so far, adding each gap before a meeting that starts past it and the days after the last. O(m log m) |
| `days_events.kara` | +1 at each start and -1 the day after each end in a `SortedMap`, and a sweep over the days where the count changes adding every stretch where it is 0. O(m log m) |
| `days_merged.kara` | the meetings sorted with `sort_by_key`, merged by a `match` with a guard on `spans.last()` into disjoint spans, and the days the spans cover taken from `days`. O(m log m) |
| `days_ends.kara` | the starts and the ends sorted apart, and a two-pointer walk taking a start before an end on the same day, counting the meetings running and the days when none is. O(m log m) |
| `days_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut meetings` sorted by `sort_unstable_by_key`, then the same sweep over `Vec<Vec<i32>>` rows; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (one meeting over all 10^9 days; 10^9 days with only the first
covered); then three cases of 10^5 meetings, the constraints' most,
within 10^9 days, lasting up to 10^4, up to 10^5 and up to 10^7 days;
then 3000 random cases of 1 to 30 days with 1 to 6 meetings of up to 8
days, folded into a checksum. `days.py` mirrors the ★ arm, and its
output is byte-identical.

```
[2, 1, 0, 0, 999999999]
[609565993, 9752366, 3035]
3000 random cases: 22770 free days, checksum 69976428
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every day from 1 to `days` is checked against every
meeting, and the days that no meeting covers are counted. It draws 2000
random cases of 1 to 30 days with 1 to 6 meetings of 1 to 8 days, all
before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the meetings in the opposite order: the same count |
| P3 | the calendar run backwards, day `d` made `days + 1 - d`: the same count |
| P4 | every day made two: twice the count |
| P5 | ten more days at the end: ten more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 14968 free days: checksum
94695529, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases, the same check of
every day against every meeting, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a gap of one day missed | P1 516, P3 419, P4 516, P6 516 |
| M2 | ★: the covered end set by each meeting, even one inside another | P1 293, P3 398, P6 293 |
| M3 | events: a meeting's end overwrites the change already there | P1 291, P2 374, P3 530, P6 291 |
| M4 | events: the last day left out of the tail | P1 2000, P4 2000, P6 2000 |
| M5 | merged: a merged span's end set by the meeting merged in | P1 383, P2 226, P3 667, P6 383 |
| M6 | merged: each span one day short | P1 2000, P4 2000, P6 2000 |
| M7 | ends: an end taken before a start on the same day | P1 735, P4 735, P6 735 |
| M8 | ends: the day a meeting ends counted as free | P1 2000, P4 2000, P6 2000 |
| M9 | solution: each gap one day too long | P1 2000, P4 2000, P6 2000 |
| M10 | solution: the meetings sorted by their ends | P1 638, P2 489, P3 676, P6 638 |

## Benchmarks

The bench runs the ★ arm on 16 cases of 100000 meetings, the
constraints' most, within 10^9 days, lasting up to 10^3, 10^4, 10^5 and
10^6 days by turns, all drawn before any is answered, each answered 2
rounds over, in all five languages. Every implementation prints `16
cases of 100000 meetings, 2 rounds: 12559421108 free days, checksum
423334520`.

BENCHTAB

## Verification

All five arms print the same output as `days.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ends arm first wrote `let (mut i, mut j) = (0, 0);`, `mut` inside
the pattern (E0001: in Kāra `mut` goes before the whole pattern), and
one `karac fix` run made it `let mut (i, j) = (0, 0);`. Every other arm
and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 16 fixes; a second run found nothing left. `struct
Solution {}` was added; the `mut meetings` parameter became `meetings:
own Vec[Vec[i32]]` with `let mut meetings = meetings;` as the body's
first line; `sort_unstable_by_key` became `sort_by_key`; `ans` and
`last` were given `i32` types; and in the glue `Vec<Vec<i32>>` became
`Vec[Vec[i32]]`, `|&(s, e)|` lost its `&`, `vec![..]` became a list
literal, `Solution::` became `Solution.`, and the `as i64` on the
result was dropped. The `as i32` casts in the glue were kept as
written.
