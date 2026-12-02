# 2929. Distribute Candies Among Children II

You are given two positive integers `n` and `limit`.

Return *the **total number** of ways to distribute* `n` *candies among*
`3` *children such that no child gets more than* `limit` *candies.*

```
n = 5, limit = 2  ->  3    ((1, 2, 2), (2, 1, 2), (2, 2, 1))
n = 3, limit = 3  ->  10
```

**Constraints:** `1 <= n <= 10^6`; `1 <= limit <= 10^6`.

The middle size of the three: kata 2928 asks it up to 50 and kata 2927
up to 10^8. Here one pass over the first child's share fits, and so
does a table of 10^6 sums.

## Approaches

| file | mechanism |
|---|---|
| `candies.kara` ★ | the first child's share swept; the other two split what is left, the second taking from `max(0, s - limit)` to `min(s, limit)` and the third the rest, so each share adds the length of that range. O(min(n, limit)) |
| `candies_ie.kara` | inclusion and exclusion written out, four terms over a helper for `C(m + 2, 2)` that is 0 below zero. O(1) |
| `candies_table.kara` | a table over the children: `ways[s]` counts the shares so far adding up to `s`, and a new child's table is windowed sums of the last, read from prefix sums. O(n) time, two `Vec`s of `n + 2` |
| `candies_running.kara` | a running count: as the first share rises by one, the ways the other two can split what is left move by one, up while more than `limit` is left and down after, with a jump from 0 to 1 at `2 limit`. O(min(n, limit)) |
| `candies_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i32` arguments, `use std::cmp::{max, min}`, the first share looped and each count widened to `i64` as it is added, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^6
candies with a limit of 10^6, LeetCode's most, of 1 and of 333334; then
a count of the cases with no way and a checksum over 2003 random cases,
2000 with candies and a limit each up to a bound of 10 or 1000 and 3 up
to 10^6. `candies.py` mirrors the ★ arm and its output is
byte-identical.

```
3 10
500001500001 0 6
2003 random cases: 260 with no way, checksum 154365972
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every share of the first two children tried, the third
taking the rest, counted where all three are within the limit. It draws
1800 random cases of 1 to 40 candies with a limit of 1 to 20, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | a limit of at least `n`: `C(n + 2, 2)`, the count with no limit |
| P3 | `n` and `3 limit - n` give the same answer |
| P4 | the limit raised by one: no fewer ways |
| P5 | the answers for every `n` from 0 to `3 limit` add up to `(limit + 1)^3` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 560 with no way: checksum
701407948, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python count over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the second's least share one too many | P1 808, P2 1368, P3 1221, P5 1800, P6 808 |
| M2 | ★: the first share not held to the limit | P1 1323, P3 1221, P5 1800, P6 1323 |
| M3 | ie: a child over the limit holds only limit | P1 808, P2 1368, P3 1221, P5 1800, P6 808 |
| M4 | ie: two children over counted twice, not three times | P1 790, P3 608, P5 1711, P6 790 |
| M5 | table: a child may take limit + 1 | P1 846, P3 1221, P5 1800, P6 846 |
| M6 | table: two children, not three | P1 1240, P2 1800, P3 1221, P5 1800, P6 1240 |
| M7 | running: the count at 2 limit left starts at 0 | P1 281, P3 713, P5 1800, P6 281 |
| M8 | running: the count falls from limit + 1 left | P1 482, P3 508, P5 1800, P6 482 |
| M9 | solution: 2 limit left skipped | P1 339, P3 816, P5 1800, P6 339 |
| M10 | solution: the second always takes one | P1 959, P2 1800, P3 1221, P5 1800, P6 959 |

## Benchmarks

The bench draws 200 cases of candies and a limit each up to 10^6,
LeetCode's most, half with the limit within 500 of a third of the
candies, all first, then answers each 2 times by the ★ arm in all five
languages. Every implementation prints `200 cases, 2 rounds: checksum
217983031`.

BENCHTAB

## Verification

All five arms print the same output as `candies.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written.

LeetCode's Rust template took 4 `karac fix` edits, the wrapper
included: `use std::cmp::{max, min};` was deleted, since `min` and
`max` are in Kāra's prelude; `struct Solution {}` came for the `impl`;
the `as i64` on the added count was dropped as a lossless widening of
an `i32`; and `Solution::` took `.`.
