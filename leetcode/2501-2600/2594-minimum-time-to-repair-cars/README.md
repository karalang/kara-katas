# 2594. Minimum Time to Repair Cars

You are given an integer array `ranks` representing the ranks of some
mechanics, `ranks[i]` being the rank of the `i`th mechanic. A mechanic
with a rank `r` can repair `n` cars in `r * n^2` minutes. You are also
given an integer `cars` representing the total number of cars waiting
in the garage to be repaired. Return the minimum time taken to repair
all the cars. All the mechanics can repair the cars simultaneously.

```
ranks = [4,2,3,1], cars = 10  ->  16    (2, 2, 2 and 4 cars)
ranks = [5,1,8], cars = 6     ->  16    (1, 4 and 1 cars)
```

**Constraints:** `1 <= ranks.length <= 10^5`; `1 <= ranks[i] <= 100`;
`1 <= cars <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `repair.kara` ★ | in t minutes a mechanic of rank r repairs the integer square root of t / r cars (`(t / r).isqrt()`), and the cars covered grow with t, so binary search the least t covering every car, between 1 and what the best mechanic needs alone. O(n log(r cars^2)) |
| `repair_count.kara` | the same binary search over a histogram of the ranks in an `Array[i64, 101]`: there are only 100 possible ranks, so each test of a time costs one square root per rank present, times the mechanics sharing it |
| `repair_heap.kara` | no search: the cars handed out one at a time, each to the mechanic who would finish it soonest, from a `PriorityQueue` of (finishing time with one more car, rank, cars so far); the last car handed out finishes at the answer. O(cars log n) |
| `repair_rec.kara` | the binary search as recursion: each call halves the range of times that might be the answer. log(r cars^2) deep |
| `repair_iter.kara` | iterators inside the binary search: each time's cars counted by `map`ping every rank to its square root and `sum`ming, the bound taken from the ranks with `min` |
| `repair_solution.kara` | LeetCode's Rust template: `Vec<i32>` ranks and `i32` cars in, `i64` out, each mechanic's count as `((mid / r as i64) as f64).sqrt() as i64`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and four
more (one mechanic and one car, the slowest mechanic alone, two equal
mechanics sharing ten cars, one mechanic of rank 100 with 10^6 cars,
which takes 10^14 minutes), then a mechanic of every rank from 1 to 100
sharing 100000 cars, then 2000 random teams of 1 to 6 mechanics of rank
up to 10 with 1 to 20 cars and 20 teams of 1 to 100 mechanics of rank
up to 100 with 1 to 10000 cars, each as a total of the answers and a
checksum. `repair.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against a brute force that
tries every split of the cars among the mechanics, on 3000 random
teams of 1 to 4 mechanics of rank up to 6 with 1 to 8 cars, and the two
agreed on all of them.

## Check and fix

`check` flagged one of the five Kāra arms as first written. The iter
arm wrote Rust's `let (mut lo, mut hi) = ...`; E0001 says `mut` inside a
pattern is Rust syntax and in Kāra goes before the whole pattern, and
`karac fix` writes `let mut (lo, hi) = ...` in one call (three edits).
The ★, count, heap and rec arms were clean. A second call finds nothing
on any of them.

The template wrote `Vec<i32>`, `for &r in`, two `as i64` widenings,
`struct Solution;` and a `Solution::` call. `check` reports 4 errors and
`karac fix` carries the arm in one call, reporting 7 edits: the generic
brackets take Kāra's spelling, the `&` leaves the pattern, the struct
gets its braces, the `::` path becomes `.`, and the two `as i64` casts
on `i32` values go, since Kāra widens them on its own. The `as f64`,
`.sqrt()` and `as i64` of the floating-point square root stand; the
square roots here stay below 2^24, so the float root floors exactly. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way of splitting the cars among the mechanics tried by
recursion, each split's time the longest any one mechanic works, and
the least such time kept. It checks 400 random teams of 1 to 4
mechanics of rank up to 6 with 1 to 8 cars, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | twice the cars: no less than the answer, and at most four times it |
| P3 | every rank doubled: twice the answer |
| P4 | one more car: no less than the answer |
| P5 | the team written twice over with twice the cars: the same answer |
| P6 | each arm agrees with at least three of the other five |

P2 was first the mechanics in reverse order, the same answer. Every arm
ignores the order of the ranks, so no mutant broke it, and it was
replaced by twice the cars, which holds because each mechanic doing
twice its cars takes four times as long. The differential prints `400
teams, total 15028: checksum 562893295, 14400 checks over 6 arms: 0
failures` under every lane in Verification; the total and checksum of
the literal answers were checked against a Python reading of the
statement. On a failure it prints the first ten and then the count by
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
| M1 | ★: the cars counted as t / r, no root | P1 325, P6 325 |
| M5 | ★: one minute more read | P1 384, P2 245, P3 107, P6 384 |
| M6 | ★: the found time stepped past | P1 149, P2 72, P3 179, P4 14, P5 170, P6 149 |
| M7 | count: each rank counted once | P1 95, P5 400, P6 95 |
| M8 | count: the best rank left out | P1 245, P5 271, P6 245 |
| M9 | count: a shared rank's time pooled | P1 93, P3 20, P5 376, P6 93 |
| M12 | heap: each mechanic counted one car in | P1 306, P2 58, P6 306 |
| M13 | heap: the next finish one square short | P1 313, P2 208, P6 313 |
| M14 | heap: one car fewer handed out | P1 359, P2 221, P5 359, P6 359 |
| M18 | rec: a range of two settled at its low end | P1 205, P2 117, P3 261, P4 10, P6 205 |
| M19 | rec: each mechanic counted twice | P1 352, P6 352 |
| M21 | rec: the root taken before dividing | P1 241, P3 154, P5 175, P6 241 |
| M22 | iter: each mechanic one car at most | P1 201, P2 49, P5 298, P6 201 |
| M25 | iter: each rank read one higher | P1 249, P3 249, P5 158, P6 249 |
| M26 | iter: the search stepping two past | P1 242, P2 27, P3 331, P4 10, P6 242 |
| M27 | solution: the root rounded, not floored | P1 300, P2 186, P6 300 |
| M31 | solution: one car fewer | P1 343, P2 182, P3 42, P5 343, P6 343 |

P1 and P6 kill all seventeen, P2 ten, P5 nine, P3 eight and P4 three.
The template's square root rounded rather than floored (M27) is a
natural slip with `f64::sqrt`, and P1 and P2 catch it.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and none
survives. Three fail with the same counts as a kept edit: the
template's found time stepped past (M30, as M6), the count arm's one
car fewer needed (M10, as M31), and the count arm's search stepping two
past (M11, as M26). Nine fail alike in groups that no kept edit
matches, since the same slip in the search fails alike in every arm,
and each group would have taken a place from an arm's own edits: one
car too many needed in the ★, rec, iter and template arms (M2, M17,
M23, M28); the bound too low in the ★, rec and iter arms (M4, M20,
M24); and the search starting at 2 in the ★ arm and the template (M3,
M29). Two fail alone and are left out only for the three-per-arm limit:
the heap arm's slowest mechanic given each car (M15) and its last time
one short (M16).

## Verification

Every arm prints the same output as `repair.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 0.7 s, except the heap arm, which hands
out the 10^6 cars of one case one at a time and takes 8.5 s; the
differential takes 1.1 s. Under `karac __mir-llvm-asan` (compile
included) the arms take 0.4 to 0.7 s, the heap arm 1.4 s, and the
differential 0.8 s.

## Benchmarks

The bench builds 4 teams of 10000 mechanics of rank 1 to 100 once from
its own generator, then makes 20 passes. Each pass sets one rank of
every team (picked by the generator) to a new one, then asks every
team, starting at an offset the checksum so far picks, how long 10^6
cars take, and folds each answer plus the pass into the checksum. The
bench uses the ★ arm's binary search in all five languages; the integer
square root is `isqrt` in Kāra, Rust (`i64::isqrt`) and Python
(`math.isqrt`), and in C and Go a floating-point `sqrt` corrected by a
step either way, which needs `-lm` for C on Linux. Every implementation
prints `20 passes over 4 teams of 10000 mechanics, 10^6 cars: checksum
291063703`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
