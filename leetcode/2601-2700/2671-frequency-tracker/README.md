# 2671. Frequency Tracker

Design a data structure that keeps track of the values in it and answers
some queries regarding their frequencies. Implement the
`FrequencyTracker` class: `FrequencyTracker()` initializes the object
with an empty array; `void add(int number)` adds `number` to the data
structure; `void deleteOne(int number)` deletes one occurrence of
`number` from the data structure, and does nothing if it is not
present; `bool hasFrequency(int frequency)` returns `true` if there is a
number in the data structure that occurs `frequency` number of times,
otherwise `false`.

```
add(3), add(3), hasFrequency(2)        ->  true
add(1), deleteOne(1), hasFrequency(1)  ->  false
hasFrequency(2), add(3), hasFrequency(1)  ->  false, true
```

**Constraints:** `1 <= number <= 10^5`; `1 <= frequency <= 10^5`; at
most `2 * 10^5` calls in all.

## Approaches

Each arm is the class and a driver, `answers`, that runs a list of
operations, 0 for `add`, 1 for `deleteOne` and 2 for `hasFrequency`, and
returns the answers to the questions.

| file | mechanism |
|---|---|
| `tracker.kara` ★ | a `Map` holds each number's count, and a `Vec`, grown as counts grow, how many numbers have each count; adding or deleting moves one number from one count to the next, and asking for a frequency reads one slot. O(1) each |
| `tracker_buckets.kara` | a `Map` of each number's count and a `Vec` of `Set`s, one for each count, holding the numbers that have it; a frequency is present when its set is not empty. O(1) expected each |
| `tracker_naive.kara` | every number added is kept in a `Vec`, once for each time; deleting removes one entry, and asking for a frequency counts, for every entry, how many entries equal it. O(n^2) a question |
| `tracker_rec.kara` | recursion: the distinct numbers kept in a sorted `Vec` beside their counts, a number found or placed by a recursive binary search; asking for a frequency splits the counts in halves recursively until one holds it. Depth: log n |
| `tracker_iter.kara` | iterators: a `Map` of each number's count, kept with `entry(..).or_insert(0)`, and a question is `any` over the map's `values` |
| `tracker_solution.kara` | LeetCode's Rust template: two `HashMap<i32, i32>` fields, `fn new() -> Self`, `&mut self` and `&self` methods, a count held by `let c = self.cnt.entry(number).or_insert(0)` while the other field is updated through `*self.freq.entry(*c).or_insert(0) -= 1`, `if let Some(c) = self.cnt.get_mut(&number)`, `map_or(false, \|&f\| f > 0)`, and a driver with `FrequencyTracker::new()` and `for &(kind, value)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (a delete of a number never added, a frequency asked after it was
left, and two numbers sharing a frequency until one leaves it), then
2000 random runs of 1 to 20 operations on numbers from 1 to 5 with
frequencies asked from 1 to 4, and 3 runs of 2000 operations on 60
numbers drawn up to 100000 with frequencies asked from 1 to 60, as the
count of answers that are true and a checksum. The big runs have 2000
operations, not 2 * 10^5, because the naive arm's questions are
quadratic; at 3000 it took 10.4 s under `karac __mir-run`.
`tracker.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a `Counter` replayed operation by operation,
on 5000 random runs of 1 to 25 operations on numbers from 1 to 6, and
the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `use std::collections::HashMap;`, `HashMap<i32, i32>`
twice, `HashMap::new()` twice, `&mut self` twice and `&self`,
`get_mut(&number)` and `get(&frequency)`, a `|&f|` closure,
`FrequencyTracker::new()`, `Vec::new()` and `for &(kind, value)`.
`check` reports 14 errors and `karac fix` carries the arm in one call,
reporting 20 edits. The `use` goes and `HashMap` becomes `Map`; `&mut
self` becomes `mut ref self` and `&self` a bare `self`, which borrows;
the `&`s leave the arguments, the closure and the loop pattern; and the
`::` paths become `.`. The `entry(..).or_insert(0)` counter held in `c`
while `self.freq` is updated stands as Rust wrote it, as do the `*`
dereferences and the driver's `as i32` casts. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: at each question, the operations before it replayed from the
start on a count for each number, a delete taking one away only from a
number present, and the answer whether any number's count is the
frequency asked. It checks 400 random runs of 1 to 16 operations on
numbers from 1 to 4, with frequencies asked from 1 to 4, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answers are the statement read literally |
| P2 | every number x renamed 1000 + 7 x: the same answers |
| P3 | a delete of a number never added before every operation: the same answers |
| P4 | every operation done twice, each frequency asked doubled: the same answers |
| P5 | a new number added first: the same answers, except that a question for frequency 1 is true |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 runs, 239 true: checksum 478366198, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
count and checksum of the literal answers were checked against a
dictionary of counts replayed in Python. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: a count falling to 1 not recorded | P1 5, P4 5, P5 1, P6 5 |
| M3 | ★: a frequency present when no number has it | P1 41, P6 41 |
| M4 | ★: a delete leaving the count | P1 35, P4 33, P5 14, P6 35 |
| M9 | buckets: a count falling to 1 not recorded | P1 3, P4 3, P6 3 |
| M10 | buckets: the highest frequency never found | P1 145, P5 174, P6 145 |
| M11 | buckets: a delete leaving the count | P1 22, P4 10, P6 22 |
| M14 | naive: a delete taking the first number too | P1 68, P3 122, P5 90, P6 68 |
| M15 | naive: each count one high | P1 210, P4 144, P5 250, P6 210 |
| M16 | naive: only the first half of the numbers asked about | P1 85, P4 77, P5 96, P6 85 |
| M17 | rec: the search landing past an equal number | P1 66, P4 148, P6 66 |
| M18 | rec: only the left half searched for a frequency | P1 51, P5 56, P6 51 |
| M20 | rec: a new number counted 0 | P1 151, P4 40, P5 175, P6 151 |
| M23 | iter: a new number counted 2 | P1 204, P4 162, P5 228, P6 204 |
| M24 | iter: every number asked to have the frequency | P1 261, P5 230, P6 261 |
| M25 | iter: one more than the frequency matching too | P1 21, P4 21, P6 21 |
| M30 | solution: a count of 1 never deleted | P1 25, P4 23, P6 25 |
| M31 | solution: a delete taken as an add | P1 145, P3 121, P6 145 |

P1 and P6 kill all seventeen, P4 eleven, P5 ten, P3 two and P2 none:
the numbers are only keys, so no slip here looks at their values.

All thirty-one edits were killed, and none crashed or failed differently
under the two backends. Fourteen are not kept, and none fails with the
counts of a kept edit; every arm already had three edits that failed in
ways of their own. Eleven fail alike in groups across the arms: the old
count kept on an add, a frequency matched by any count at least it, and
a count matching any frequency up to it (M1, M7, M13, M21, M27); a
frequency present only for two numbers (M5, M8); a delete taking every
copy, or emptying the count (M12, M26); and a count deleted below zero
(M19, M22), which fails on one run of the 400. The other three, the ★
arm's delete leaving the old count and the template's unseen frequency
taken as present and new count not recorded on a delete (M6, M28, M29),
fail in ways of their own and were left over.

## Verification

Every arm prints the same output as `tracker.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.30 to 0.46 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-llvm-asan`, 1.0 s, and under
`karac __mir-run`, 4.9 s; the differential takes 0.57 to 0.86 s.

## Benchmarks

The bench draws a pool of 50000 numbers up to 100000 once from its own
generator, then makes 10000000 calls on one tracker: adds and deletes of
numbers from the pool, adds twice as often, and questions for
frequencies from 1 to 40, every answer folded into the checksum. It uses
the ★ arm's two tables in all five languages: Kāra's `Map`, Rust's
`HashMap`, Go's `map` and Python's `dict` for the counts, and in C, which
has no map, an open-addressing table with linear probing. Every
implementation prints `10000000 operations on 50000 numbers: checksum
603353518`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
