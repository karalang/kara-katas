# 2651. Calculate Delayed Arrival Time

You are given a positive integer `arrivalTime`, the arrival time of a
train in hours, and another positive integer `delayedTime`, the amount
of delay in hours. Return the time when the train will arrive at the
station. Times are in the 24-hour format.

```
arrivalTime = 15, delayedTime = 5   ->  20
arrivalTime = 13, delayedTime = 11  ->  0
```

**Constraints:** `1 <= arrivalTime < 24`; `1 <= delayedTime <= 24`.

## Approaches

| file | mechanism |
|---|---|
| `arrival.kara` ★ | the hours added, and the day's 24 taken off by a remainder. O(1) |
| `arrival_wrap.kara` | no remainder: the sum is below 48 under the constraints, so 24 is taken off at most once, when the sum reaches it. O(1) |
| `arrival_naive.kara` | the clock read literally: the hand moves on one hour at a time for each hour of delay, and goes back to 0 when it passes 23. O(delay) |
| `arrival_rec.kara` | recursion: with no delay left the hour is the answer, and otherwise one hour passes and the rest of the delay follows from there. Depth: the delay |
| `arrival_iter.kara` | iterators: the hours of the clock `cycle` forever, and the answer is the one the sum of the two places along, taken by `skip` and `next` |
| `arrival_solution.kara` | LeetCode's Rust template: `i32` in and out, and `rem_euclid(24)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(the last hour plus one, a whole day's delay, the largest of both, and
the smallest), then every pair the constraints allow, 23 arrivals by 24
delays, and 2000 random pairs, each as a total of the answers and a
checksum. `arrival.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against Python's `datetime`, an
hour of a day plus a delay in hours, on all 552 pairs, and the two
agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `struct Solution;` and a `Solution::` call. `check`
reports 2 errors and `karac fix` carries the arm in one call, reporting
3 edits: the struct gets its braces, the `::` path becomes `.`, and the
adapter's `as i64` goes, as the `i32` result widens. `rem_euclid` is
Kāra's too. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the hours since midnight counted, and whole days taken off
while a day remains. It checks every pair the constraints allow, 23
arrivals by 24 delays; a property whose changed pair would leave the
constraints is not checked on that pair.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the arrival an hour later (up to 23): the answer an hour later |
| P3 | the delay an hour shorter (down to 1): the answer an hour earlier |
| P4 | an hour moved from the delay to the arrival: the same answer |
| P5 | both measured back from 24 (a delay under 24): the answer measured back from 24, as an hour of the day |
| P6 | each arm agrees with at least three of the other five |

The differential prints `552 pairs, total 6348: checksum 193302107,
19872 checks over 6 arms: 0 failures` under every lane in Verification;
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
| M1 | ★: a day of 23 hours | P1 321, P2 23, P3 23, P5 529, P6 321 |
| M4 | ★: the delay taken off | P1 540, P3 529, P4 506, P5 253, P6 540 |
| M6 | ★: each hour of delay counted twice | P1 529, P3 529, P4 506, P6 529 |
| M7 | wrap: 24 left as 24 | P1 23, P2 22, P3 23, P5 23, P6 23 |
| M8 | wrap: 23 taken off | P1 299, P2 23, P3 22, P5 529, P6 299 |
| M9 | wrap: a delay within the day ignored | P1 253, P2 22, P3 253, P4 231, P5 506, P6 253 |
| M12 | naive: the hand back to 0 at 23 | P1 321, P2 46, P3 45, P4 23, P5 529, P6 321 |
| M13 | naive: the hand back to 1 | P1 299, P2 23, P3 23, P5 529, P6 299 |
| M15 | naive: the hand back to 0 only past 24 | P1 299, P2 44, P3 23, P5 529, P6 299 |
| M17 | rec: one hour short | P1 552, P5 529, P6 552 |
| M18 | rec: the clock moved on two hours at a time | P1 551, P2 418, P3 518, P4 506, P5 529, P6 551 |
| M19 | rec: the delay halved at each step | P1 506, P3 437, P4 418, P5 529, P6 506 |
| M23 | iter: the hours 1 to 24 | P1 552, P2 22, P3 22, P5 529, P6 552 |
| M25 | iter: the arrival ignored | P1 552, P2 528, P4 506, P6 552 |
| M26 | iter: a 12-hour clock | P1 276, P2 44, P3 44, P5 484, P6 276 |
| M28 | solution: a day of 48 hours | P1 299, P2 297, P3 276, P5 529, P6 299 |
| M29 | solution: the delay taken off | P1 506, P3 529, P4 506, P6 506 |

P1 and P6 kill all seventeen, P3 fifteen, P5 fourteen, P2 twelve and P4
eight.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Four fail in ways of their own but would give their arm a fourth: the
wrap arm one hour late (M10) and wrapping at 23 (M11), and the template
multiplying the hours (M30) and taking noon as midnight (M31). Ten fail
with the same counts as a kept edit, because the same slip fails alike
in every arm: a day of 23 hours (M22, M27, as M1); a day of 25 hours
(M2, as M15, whose hand reaches 25 before going back to 0); one hour
short or late (M3, M14, M24, as M17); a 12-hour clock (M5, M21, as
M26); each hour of delay counted twice, or the hour never moved on (M20,
as M6), which on this range fail on the same pairs; and the arrival
ignored (M16, as M25).

Two edits to the rec arm were replaced before the final run, because
they failed as the naive arm's kept edits did and left the rec arm short
of three of its own: 23 followed by 1 (as M13) and 22 followed by 0 (as
M12). Their places went to M18 and M19.

## Verification

Every arm prints the same output as `arrival.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.18 to 0.69 s under every lane (compile included where there is one),
and the differential 0.41 to 0.48 s.

## Benchmarks

The answer is a single remainder, so the bench asks it of a board: it
builds 1000000 flights, each an arrival and a delay, once from its own
generator, then makes 200 passes, each giving 100 flights the generator
picks new delays and asking every flight's arrival, and folds the total
plus the pass into the checksum. It uses the ★ arm's remainder in all
five languages, the board two arrays in C and vectors or lists in the
rest. Every implementation prints `200 passes over 1000000 flights:
checksum 261094045`, under both a `KARAC_AUTO_PAR=0` build and a default
one.

BENCHTAB
