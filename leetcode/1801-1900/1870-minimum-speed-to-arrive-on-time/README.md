# 1870. Minimum Speed to Arrive on Time

You are given a floating-point number `hour`, the amount of time you
have to reach the office. To commute there, you must take `n` trains in
sequential order. You are also given an integer array `dist` of length
`n`, where `dist[i]` is the distance in kilometers of the `i`th train
ride. Each train can only depart at an integer hour, so you may need to
wait between rides: if the first ride takes 1.5 hours, you wait 0.5
hours before the second leaves at the 2 hour mark. Return the minimum
positive integer speed, in kilometers per hour, that all the trains must
travel at for you to reach the office on time, or `-1` if it is
impossible to be on time. The answer will not exceed `10^7`, and `hour`
will have at most two digits after the decimal point.

```
dist = [1,3,2], hour = 6      ->  1
dist = [1,3,2], hour = 2.7    ->  3
dist = [1,3,2], hour = 1.9    ->  -1
```

**Constraints:** `n == dist.length`, `1 <= n <= 10^5`, `1 <= dist[i] <=
10^5`, `1 <= hour <= 10^9`, at most two digits after the decimal point
in `hour`.

The arms are `fn min_speed_on_time(dist: Vec[i64], hour: f64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_speed_on_time.kara` ★ | the time only falls as the speed rises, so a binary search over the speeds 1 to 10^7 for the first on time, the time in floating point: whole hours for every train but the last, a fraction for it. O(n log 10^7) |
| `min_speed_on_time_hundredths.kara` | the same search with no floating point in the test: the hour rounded to whole hundredths, and the comparison multiplied through by the speed. O(n log 10^7) |
| `min_speed_on_time_doubling.kara` | the speed doubled from 1 until it is on time, then a binary search over the last doubling. O(n log answer) |
| `min_speed_on_time_recursive.kara` | the binary search as a recursion over the range of speeds still open. O(n log 10^7) |
| `min_speed_on_time_solution.kara` | a Rust solution as LeetCode's Rust users write it (an early `-1` when the hour leaves nothing for the last train, then the search over `i32` speeds), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 3 -1`);
six edges, one train with an hour, one train of 10^5 with an hour, a
last train of 10^5 with a hundredth of an hour left for it, a whole hour
for each train, a whole hour for each train but the last and nothing for
it, and an hour of `10.92` (`1 100000 10000000 1 -1 4`); the
constraints' most, 10^5 trains of 10^5 with 10^9 hours, with 10^5 hours,
and with a hundredth over 99,999 (`the most: 10 100000 10000000`); and
3000 random cases of 1 to 8 trains of 1 to 20, with an hour in
hundredths from `n - 1` up to about `3 n` (`3000 random cases: 4 late at
any speed, checksum 672895914`). `min_speed_on_time.py` mirrors the ★
arm, and its output is byte-identical; a Python search with the hour as
an exact `Fraction` agrees with it on the edges and on 3000 more random
cases. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 12 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `let (mut lo,
mut hi) = (1, 10_000_000);` to `let mut (lo, hi) = (1i32,
10_000_000i32);`, the suffixes keeping the two `i32` as Rust infers them
from the return; and in the harness, `Vec<i32>` to `Vec[i32]`,
`Solution::` to `Solution.` and an `as i64` dropped. The solution takes
`i32`s and gives an `i32`, so its harness narrows the list. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the speeds tried from 1 up to 10^7, each timed exactly in
hundredths of an hour, and the first on time taken, or `-1` when none
is. It runs 2000 random cases of 1 to 8 trains of 1 to 20, with an hour
in hundredths from `n - 1` up to about `3 n`, at least 1. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the trains before the last in reverse order need the same speed |
| P3 | an hour more is never late, and never needs a faster speed |
| P4 | on time at the speed found and late at one slower, and `-1` only when the hour leaves nothing past the first `n - 1` whole hours |
| P5 | a train of 1 put first takes one whole hour at any speed, so with an hour more the speed is the same |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 262090049, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. The literal reading walks up to 10^7 speeds for a case
no speed meets, so the interpreter takes a few minutes for each edit.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each train but the last taken to leave at the hour it arrives, its wait dropped | P1 1578, P4 1578, P5 966, P6 6312 |
| M2 | ★: a speed that arrives exactly on time taken as late | P1 123, P4 123, P6 492 |
| M3 | hundredths: arriving exactly on time taken as late | P1 123, P4 123, P6 123 |
| M4 | hundredths: the hour cut to hundredths, not rounded | P1 8, P4 8, P5 17, P6 8 |
| M5 | doubling: the search past the last late doubling started one speed too far | P1 557, P4 557, P6 557 |
| M6 | doubling: the doubling run on while a speed is exactly on time | P1 21, P4 21, P6 21 |
| M7 | recursive: the search stopped with two speeds left, the slower taken | P1 866, P4 866, P6 866 |
| M8 | recursive: the last train timed at one speed faster | P1 716, P4 716, P6 716 |
| M9 | solution: an hour of exactly one per train but the last let through to the search | P1 2, P4 2, P6 2 |
| M10 | solution: the last train also rounded up to a whole hour | P1 821, P4 821, P6 821 |

## Benchmarks

The bench builds 200 lists of 1000 distances up to 32768 once, and makes
10^4 calls of the ★ arm, each call's list and hour drawn from the
checksum so far, the hour from 999.01 to 2999. Each call is handed the
list itself, not a copy. It checks clean as first written. Every
implementation prints `10000 calls: checksum 845164411`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.60 s against Rust's 0.57 s (0.55 s with overflow checks
on), C's 0.55 s and Go's 0.89 s; Python takes 17.8 s.
