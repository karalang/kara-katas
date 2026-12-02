# 3032. Count Numbers With Unique Digits II

Given two **positive** integers `a` and `b`, return *the count of
numbers having **unique** digits in the range* `[a, b]` ***(inclusive)***.

```
a = 1,   b = 20   ->  19
a = 9,   b = 19   ->  10
a = 80,  b = 120  ->  27
```

**Constraints:** `1 <= a <= b <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `unique.kara` ★ | every number from a to b taken apart digit by digit from the bottom, each digit marked in a bit mask, and the number counted when no digit finds its bit already set. O((b - a) log b) |
| `unique_set.kara` | each number written out with `to_string`, its letters gathered in a `Set[char]`, and the number counted when the set is as long as the string: `filter` and `count` over the range. O((b - a) log b) |
| `unique_sorted.kara` | each number's digits collected, sorted, and looked at in neighbouring pairs with `windows(2)`: a repeated digit sorts next to its twin. O((b - a) log b) |
| `unique_digits.kara` | counting without visiting: the numbers up to n with distinct digits counted as a digit DP does, shorter lengths by choosing digits in turn, then n's own length from the top, each place taking any smaller unused digit while the digits above match n's; the answer is the count to b less the count to a - 1. O(log^2 b) |
| `unique_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(a..=b).filter(..).count() as i32`, each number's digits read from `to_string().bytes()` into a `[bool; 10]`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; the
whole range LeetCode allows, 1 to 1000, and its last hundred; then the
numbers counted and a checksum over 20000 random ranges within 1 to
10, 100 or 1000. `unique.py` mirrors the ★ arm and its output is
byte-identical.

```
19 10 27
738 72
20000 random ranges: 1876565 numbers, checksum 225051959
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every number from a to b written out, and every two
places in it compared, the number counted when no two hold the same
digit. It draws 2000 random ranges within 1 to 10, 100 or 1000, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the range cut at its middle: the two halves' answers add up to it |
| P3 | the answer is the answer from 1 to b less the answer from 1 to a - 1 |
| P4 | a alone: the literal reading's answer for a alone |
| P5 | 0 <= the answer <= b - a + 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 ranges, 188832 numbers: checksum
532147525, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same ranges gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: digits sharing their bit with their neighbour, 0 with 1, 2 with 3 | P1 1412, P4 231, P6 1412 |
| M2 | ★: b left out of the range | P1 1729, P2 1652, P3 1622, P4 1794, P6 1729 |
| M3 | set: the set compared with one less than the length | P1 1294, P4 198, P6 1294 |
| M4 | set: the range starting one along | P1 1794, P2 1661, P3 1655, P4 1794, P6 1794 |
| M5 | sorted: the digits never sorted | P1 670, P4 36, P6 670 |
| M6 | sorted: a pair of neighbours equal anywhere enough | P1 1436, P4 896, P6 1436 |
| M7 | digits: zero allowed as the first digit | P1 489, P4 166, P5 379, P6 489 |
| M8 | digits: n itself never counted | P1 515, P4 434, P6 515 |
| M9 | solution: a repeated 0 counted fresh | P1 629, P4 11, P6 629 |
| M10 | solution: the range read as half open | P1 1729, P2 1652, P3 1622, P4 1794, P6 1729 |

## Benchmarks

The bench draws 50000 ranges within 1 to 1000, LeetCode's whole range,
all first, then answers each twice by the ★ arm in all five languages,
every answer folded into the checksum. Every implementation prints
`50000 ranges within 1 to 1000, 2 rounds: checksum 353739860`.

BENCHTAB

## Verification

All five arms print the same output as `unique.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `1 << (rest % 10)`
tested with `seen & bit != 0`, a `Set[char]` collected from
`to_string().chars()`, `windows(2).into_iter().all(..)` over sorted
digits, and the digit DP's `c as i64 - '0' as i64` with a closure that
multiplies out the arrangements.

LeetCode's Rust template took 5 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`to_string().bytes().all(..)` became `to_string().bytes().iter().all(..)`,
as Kāra's `bytes` gives a `Vec`; `!seen[d]` became `not seen[d]`;
`Solution::` took `.` and the final `as i64` went. The inclusive range
`(a..=b)`, `[false; 10]`, `(c - b'0') as usize` and `.count() as i32`
passed as written.
