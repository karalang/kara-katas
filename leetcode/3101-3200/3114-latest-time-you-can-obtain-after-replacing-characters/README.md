# 3114. Latest Time You Can Obtain After Replacing Characters

You are given a string `s` representing a 12-hour format time where
some of the digits (possibly none) are replaced with a `'?'`.

12-hour times are formatted as `"HH:MM"`, where `HH` is between `00`
and `11`, and `MM` is between `00` and `59`. The earliest 12-hour time
is `00:00`, and the latest is `11:59`.

Replace all the `'?'` characters in `s` with digits so that the time
obtained is a valid 12-hour format time and is the **latest** possible.
Return the resulting string.

```
s = "1?:?4"  ->  "11:54"
s = "0?:5?"  ->  "09:59"
```

**Constraints:** `s.length == 5`; `s[2]` is `':'`; all other
characters are digits or `'?'`; at least one valid time can be
obtained.

## Approaches

| file | mechanism |
|---|---|
| `latest.kara` ★ | each `'?'` takes the largest digit that still leaves a valid time, left to right: the first hour digit is 1 unless the second is fixed above 1, the second is 1 after a 1 and 9 after a 0, then 5 and 9 for the minutes. O(1) |
| `latest_split.kara` | hours and minutes chosen apart, since neither limits the other: the largest hour from 11 down, and the largest minute from 59 down, whose two digits fit the pattern's half, each found with `find` over a falling range. At most 72 tries |
| `latest_scan.kara` | every time from 11:59 down to 00:00 written out with `f"{h:02}:{m:02}"` and compared with the pattern character by character; the first match wins. At most 720 tries |
| `latest_fill.kara` | a recursive depth-first fill: the first `'?'` left takes 9 down to 0 in turn, and the first full string that is a valid time is the latest. At most 10^4 tries |
| `latest_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.into_bytes()`, byte literals, and `String::from_utf8(..).unwrap()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and
`"??:??"`; then every valid time from 00:00 to 11:59 under each of the
16 ways to hide its digits behind `'?'`, 11520 patterns, the answers
read as minutes after midnight, summed, and a checksum. `latest.py`
mirrors the ★ arm, and its output is byte-identical.

```
11:54 09:59 11:59
11520 patterns: minute sum 6212160, checksum 910220111
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of writing a digit into each `'?'` is formed
(a recursive fill, each `'?'` given 0 to 9 in turn), the ones that are times
from 00:00 to 11:59 are kept, and the latest, compared as text, is the answer. It draws
2000 random patterns, each a valid time with every digit hidden by a
coin toss, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer fits the pattern and is a time from 00:00 to 11:59 |
| P3 | the answer asked again, with no `'?'` left: itself |
| P4 | the first digit still shown hidden too: no earlier answer |
| P5 | both minute digits hidden: the same hour, then `:59` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 patterns, minute sum 1073378: checksum
168903323, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same patterns, the latest of
all 720 times that fit, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M4 first skipped hour 11, so a pattern only 11
fits found no hour and unwrap stopped both backends; it was replaced by
the one listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a fixed 1 after the hour's '?' read as too large | P1 81, P4 41, P6 81 |
| M2 | ★: the hour after a 1 run to 12 | P1 575, P2 575, P3 575, P6 575 |
| M3 | ★: the tens of minutes capped at 4 | P1 1006, P4 34, P5 2000, P6 1006 |
| M4 | split: the earliest hour taken | P1 1160, P4 593, P6 1160 |
| M5 | split: the earliest minute taken | P1 1518, P4 325, P5 2000, P6 1518 |
| M6 | scan: the times walked from 00:00 up | P1 1801, P4 918, P5 2000, P6 1801 |
| M7 | scan: a shown digit matched by any digit up to it | P1 361, P2 361, P3 361, P6 361 |
| M8 | fill: the digits tried smallest first | P1 1801, P4 918, P5 2000, P6 1801 |
| M9 | fill: minutes up to 99 taken as valid | P1 1006, P2 1006, P3 1006, P5 2000, P6 1006 |
| M10 | solution: the last minute digit filled with 8 | P1 1013, P4 13, P5 2000, P6 1013 |

## Benchmarks

The bench runs the ★ arm on 1500000 random patterns, each a valid time
with every digit hidden by a coin toss, built first, in all five
languages, every answer read as minutes and folded into the checksum.
The C mirror fills a 6-byte buffer in place; the others build a new
string per answer as the ★ arm does. Every implementation prints
`1500000 patterns: checksum 380403204`.

BENCHTAB

## Verification

All five arms print the same output as `latest.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run of 7
fixes; a second run found nothing left. `struct Solution {}` was added;
`s.into_bytes()` became `s.bytes().to_vec()`; `||` became `or`;
`String::from_utf8` became `String.from_utf8`; and in the glue
`&String` became `ref String`, `Solution::` became `Solution.`, and the
`s.clone()` handed to the method became `s`.
