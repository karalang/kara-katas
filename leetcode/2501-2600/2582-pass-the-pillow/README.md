# 2582. Pass the Pillow

There are `n` people standing in a line labelled from `1` to `n`. The
first person in the line holds a pillow at first. Every second, the
person holding the pillow passes it to the next person in the line, and
once the pillow reaches the end of the line, the direction changes and
it is passed back the other way. Given `n` and `time`, return the label
of the person holding the pillow after `time` seconds.

```
n = 4, time = 5  ->  2
n = 3, time = 2  ->  3
```

**Constraints:** `2 <= n <= 1000`; `1 <= time <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `pillow.kara` ★ | the pillow crosses the line in n - 1 seconds, so time / (n - 1) whole crossings have gone by and time % (n - 1) seconds of the next: an even count leaves it walking forward from person 1, an odd one walking back from person n. O(1) |
| `pillow_table.kara` | a table of one round trip, persons 1 up to n and back down to 2, 2n - 2 entries, read at the time modulo its length. O(n) |
| `pillow_naive.kara` | the passes made one second at a time, the direction turned whenever the next step would leave the line. O(time) |
| `pillow_rec.kara` | recursion over whole crossings: while at least n - 1 seconds are left one crossing is spent and the direction turns, and the seconds left are walked from the end the pillow is at. time / (n - 1) deep |
| `pillow_iter.kara` | iterators: `1..n + 1` `chain`ed to `(2..n).rev()` is one round trip, `cycle`d, and the person at position `time` taken with `nth`. O(time) |
| `pillow_solution.kara` | LeetCode's Rust template: `i32` arguments, the time reduced modulo a round trip of 2n - 2 seconds, and the person read off whichever leg it falls in; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, then 2000 random pairs of n from 2 to 20 and time from 1 to 100,
and 2000 of n and time up to the constraint's 1000, each set as a total
of the answers and a checksum. `pillow.py` mirrors the ★ arm and its
output is byte-identical. The mirror was checked against the passes
made one second at a time for every n from 2 to 40 and every time from
1 to 400, and the two agreed on all 15600 pairs.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `struct Solution;` and a `Solution::` call. `check`
reports 2 errors and `karac fix` carries the arm in one call, reporting
3 edits: the struct gets its braces, the path is written with `.`, and
the wrapper's `as i64` widening goes. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the line held as a list with the pillow at its front, moved
one place along each second, and the list turned around whenever the
pillow reaches its end. It checks 400 random lines of 2 to 12 people
and times of 1 to 60 seconds, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | one round trip, 2n - 2 seconds, more: the same answer |
| P3 | the time taken back from a later whole number of round trips: the same answer, since the trip reads the same both ways |
| P4 | a line of n + time people: person time + 1 |
| P5 | one second more: a neighbour of the answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 lines, total 1581: checksum 201683361,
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
| M1 | ★: a crossing taken as n seconds | P1 167, P2 130, P3 165, P5 90, P6 167 |
| M2 | ★: the seconds left counted modulo n | P1 321, P2 367, P3 312, P5 130, P6 321 |
| M3 | ★: the crossings' parity read backwards | P1 368, P4 394, P6 368 |
| M8 | table: person n twice in the trip | P1 305, P2 355, P3 335, P5 46, P6 305 |
| M10 | table: the table read a second late | P1 400, P3 283, P4 400, P6 400 |
| M11 | table: person n left out of the trip | P1 306, P2 324, P3 294, P5 76, P6 306 |
| M12 | naive: the turn one person early | P1 260, P2 269, P3 218, P6 260 |
| M13 | naive: no turn at person 1 | P1 315, P2 400, P3 381, P6 315 |
| M16 | naive: the direction never turned | P1 367, P2 400, P3 381, P6 367 |
| M17 | rec: the last second of a crossing recursed on | P1 99, P3 129, P4 33, P5 118, P6 99 |
| M18 | rec: the walk forward starting at person 0 | P1 198, P3 283, P4 400, P5 99, P6 198 |
| M21 | rec: a crossing taken as n seconds | P1 325, P2 400, P3 315, P5 74, P6 325 |
| M24 | iter: person 1 twice in the trip | P1 261, P2 363, P3 347, P5 35, P6 261 |
| M25 | iter: the way back not reversed | P1 138, P3 251, P5 54, P6 138 |
| M26 | iter: person 2 left off the way back | P1 254, P2 367, P3 315, P5 39, P6 254 |
| M28 | solution: person n reached a second late | P1 49, P3 79, P5 49, P6 49 |
| M31 | solution: the walk back read as forward | P1 133, P3 252, P5 61, P6 133 |

P1 and P6 kill all seventeen, P3 sixteen, P5 twelve, P2 ten and P4
four. P2 misses every edit that keeps the round trip 2n - 2 long, and
P4 every edit that walks the first crossing right.

Thirty of the first edits were killed. One survived and was replaced:
the rec arm walking a whole crossing as a remainder (`time <= n - 1`)
is equivalent, since a crossing of exactly n - 1 seconds ends at n
going forward and at 1 going back either way. It gave way to M17,
which recurses on the last second of a crossing too. None crashed or
failed differently under the two backends.

Fourteen are not kept, and none survives. Nine fail exactly as a kept
edit: the ★ arm's walk forward starting at person 0 (M4, as M18); the
table and template arms' person 1 twice, or round trip taken as 2n - 1
(M7, M27, as M24); the table arm's way back not reversed (M9, as M25);
the naive arm's pillow starting at person 0 and one second fewer, and
the iter arm's person one second early (M14, M15, M22, as M10); the
rec arm's first walk going back (M20, as M3); and the iter arm's person
n left out (M23, as M11). Five fail alike in a group or alone, none as
a kept edit: the walk back read as forward in the ★ arm and the
direction not turned in the rec arm (M6, M19); the ★ arm's walk back
starting at n - 1 (M5); and the template's walk forward starting at 0
and walk back a person high (M29, M30).

## Verification

Every arm prints the same output as `pillow.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.9 s and the differential 0.5 s; under
`karac __mir-llvm-asan` (compile included) the arms take 0.3 to 0.5 s
and the differential 0.5 s.

## Benchmarks

The bench draws 20,000,000 pairs of n from 2 to 1000 and time from 1 to
1000 from its own generator and answers each as it is drawn, folding
each answer into the checksum. The bench uses the ★ arm in all five
languages, so it measures the generator and the checked arithmetic
around an O(1) answer more than the answer itself. Every implementation
prints `20000000 pairs of n and time to 1000: checksum 998784492`.

BENCHTAB
