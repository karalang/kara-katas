# 3168. Minimum Number of Chairs in a Waiting Room

You are given a string `s`. Simulate events at each second `i`: if
`s[i] == 'E'`, a person enters the waiting room and takes one of the
chairs in it; if `s[i] == 'L'`, a person leaves, freeing a chair.
Return the minimum number of chairs needed so that a chair is available
for every person who enters, given that the room is initially empty.

```
s = "EEEEEEE"     ->  7
s = "ELELEEL"     ->  2
s = "ELEELEELLL"  ->  3
```

**Constraints:** `1 <= s.length <= 50`; `s` consists only of `'E'` and
`'L'`; `s` represents a valid sequence of entries and exits.

## Approaches

The chairs needed are the most people inside at once; the arms count
them, simulate the free chairs, or take the largest prefix sum.

| file | mechanism |
|---|---|
| `chairs.kara` ★ | the people inside counted up at each `E` and down at each `L` over `chars()`, the most kept. O(n) |
| `chairs_free.kara` | the room simulated over the bytes with a `match`: an entrant takes a free chair if there is one and a new chair otherwise, and a leaver frees one. O(n) |
| `chairs_scan.kara` | the events mapped to +1 and -1, the running totals made by `scan`, and their `max`. O(n) |
| `chairs_fold.kara` | one `fold` carrying the people inside and the most so far as a pair. O(n) |
| `chairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: a chair count and a count of free chairs over `s.chars()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples and two
more (one `E`; 25 people in and out one at a time); then 50000 random
strings of 1 to 50 events, the constraints' longest, each event an `L`
with chance 0 to 99 in 100 when someone is inside, the chairs summed and
folded into a checksum. `chairs.py` mirrors the ★ arm, and its output is
byte-identical.

```
[7, 2, 3, 1, 1]
50000 random strings: 438503 chairs, checksum 655156776
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the room is tried with 0 chairs, then 1, and so on,
each time simulated event by event, and the first number with a chair
free for everyone who enters is the answer. It draws 2000 random
strings of 1 to 14 events, all before any arm answers.

| | property |
|---|---|
| P1 | the chairs are the literal reading's |
| P2 | one more person in first and out last: one more chair |
| P3 | the string twice: as many more chairs as people left inside |
| P4 | someone in and out first: the same chairs |
| P5 | everyone still inside leaving at the end: the same chairs |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 6727 chairs: checksum 704823347,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same strings, the same trial of 0 chairs
upward, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the most taken before each person enters | P1 2000, P6 2000 |
| M2 | ★: nobody ever leaves | P1 1390, P3 1544, P4 2000, P6 1390 |
| M3 | free: the last free chair never reused | P1 1293, P3 251, P4 707, P6 1293 |
| M4 | free: each leaver frees two chairs | P1 747, P3 1146, P4 1058, P6 747 |
| M5 | scan: a leaver counted as no step | P1 1390, P3 1544, P4 2000, P6 1390 |
| M6 | scan: the steps given out, not the totals | P1 1369, P2 2000, P3 1602, P6 1369 |
| M7 | fold: the most kept from before each event | P1 789, P2 789, P4 135, P5 789, P6 789 |
| M8 | fold: a leaver leaves the count as it is | P1 1390, P3 1544, P4 2000, P6 1390 |
| M9 | solution: a free chair never used up | P1 747, P3 1146, P4 927, P6 747 |
| M10 | solution: free chairs never more than one | P1 214, P3 517, P6 214 |

## Benchmarks

The bench runs the ★ arm on 200000 strings of 50 events, the
constraints' longest, each event an `L` with chance 0 to 99 in 100 when
someone is inside, all drawn before any is answered, each answered 4
rounds over, in all five languages. Every implementation prints `200000
strings of 50 events, 4 rounds: 12553420 chairs, checksum 146108997`.

BENCHTAB

## Verification

All five arms print the same output as `chairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The scan arm was first written as Rust's `scan` is, the closure writing
its state in place (`*inside += step; Some(*inside)`); `karac check`
stopped it (E0200: Kāra's `scan` closure takes the state by value and
returns `Some((next_state, item))`), and one `karac fix` run rewrote the
closure as `{ let inside = inside + step; Some((inside, inside)) }` on
one line, which was then spread over three. Every other arm and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 3 fixes; a second run found nothing left. `struct
Solution {}` was added, and in the glue `Solution::` became `Solution.`
and the `as i64` on the result was dropped. The body was kept as
written.
