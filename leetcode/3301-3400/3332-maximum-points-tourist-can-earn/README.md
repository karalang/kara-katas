# 3332. Maximum Points Tourist Can Earn

A tourist visits a country of `n` cities, every pair joined by a road,
for exactly `k` days, and may start in any city. On day `i`, a tourist
in city `curr` either stays and earns `stayScore[i][curr]`, or moves to
another city `dest` and earns `travelScore[curr][dest]`. Return the
most points the tourist can earn.

```
n = 2, k = 1, stayScore = [[2,3]],
travelScore = [[0,2],[1,0]]                    ->  3
n = 3, k = 2, stayScore = [[3,4,2],[2,1,2]],
travelScore = [[0,2,1],[2,0,4],[3,2,0]]        ->  8
```

**Constraints:** `1 <= n <= 200`, `1 <= k <= 200`, `stayScore` is `k`
by `n` and `travelScore` is `n` by `n`, scores from 1 to 100 except
`travelScore[i][i] = 0`.

## Approaches

| file | mechanism |
|---|---|
| `tourist.kara` ★ | a table by city of the most points with the tourist there at the start of a day, rolled forward one day at a time: from each city, staying earns that day's stay score and moving earns the travel score to where it goes, each kept with `max`; the answer `best.iter().max().unwrap_or(0)`. O(k n^2) |
| `tourist_memo.kara` | recursion with a memo: the most from a day on, starting it in a city, is the better of staying and each move, each plus the rest from where it leaves the tourist; the memo, a `Vec[Vec[i64]]` holding -1 until worked out, passed down as `mut ref`. O(k n^2) |
| `tourist_back.kara` | the table rolled backward from the last day: for each city, the most still to earn starting a day there; the answer the best starting city on the first day. O(k n^2) |
| `tourist_rows.kara` | as iterators: the days `fold`ed over a row of best scores by city, each new entry a `map(..).max()` over the cities the day starts in, with an `if` as the operand of `+`. O(k n^2) |
| `tourist_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![0; n]` of the best per city, a fresh one each day filled with `ndp[dest].max(v)` over every pair of cities, and `*dp.iter().max().unwrap()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one city, staying every day; travel worth more than any stay, so
the tourist goes back and forth; and one day), on one line; then 200
cities and 200 days, the constraints' most, once with random scores up
to 100 and once with every stay worth 100 and every move 1; then 2000
random tours of 1 to 12 cities and 1 to 12 days, scores from 1 to a top
of 1 to 100, folded into a sum and a checksum. `tourist.py` mirrors the
★ arm, and its output is byte-identical.

```
[3, 8, 18, 26, 10]
[20000, 20000]
2000 random tours: sum 569486, checksum 690570244
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every itinerary, a first city and then where the
tourist is at the end of each day, counted through like an odometer;
each day earns the stay score when the city is the same and the travel
score when it changes; the largest total. It draws 2000 random tours of
1 to 4 cities and 1 to 4 days, scores from 1 to a top of 1 to 100, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no less than staying in any one city every day, and no more than the sum over the days of the most that day could earn |
| P3 | the cities numbered backward: the same answer |
| P4 | every score doubled: the answer doubled |
| P5 | the days in reverse order and every travel score turned around, from `b` to `a` for `a` to `b`: the same answer |
| P6 | each arm agrees with at least three of the other four |

P5 holds because an itinerary walked backward earns the same: a stay
leaves the city as it was, so the day's stay score is read at the same
city from either end. It prints `2000 tours, sum 190336: checksum
738326168, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same tours, every
`itertools.product` of the cities `k + 1` long, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each move scored the other way round | P1 685, P6 685 |
| M2 | ★: the first day skipped | P1 2000, P2 1737, P5 1056, P6 2000 |
| M3 | memo: the recursion stopping a day early | P1 2000, P2 1736, P5 1056, P6 2000 |
| M4 | memo: moves only to cities numbered higher | P1 794, P3 1085, P5 1085, P6 794 |
| M5 | back: a stay earning nothing | P1 1418, P2 1014, P6 1418 |
| M6 | back: a move judged by what is ahead in the city it leaves | P1 319, P2 62, P3 133, P5 501, P6 319 |
| M7 | rows: the stay and travel scores swapped over | P1 1797, P2 797, P6 1797 |
| M8 | rows: the worst city at the end taken | P1 1385, P2 623, P5 1186, P6 1385 |
| M9 | solution: each city's entry the last pair's, not the best | P1 1185, P2 668, P3 1406, P5 1137, P6 1185 |
| M10 | solution: no day starting in city 0 | P1 1299, P2 756, P3 1169, P5 763, P6 1299 |

## Benchmarks

The bench runs the ★ arm on 10 tours of 200 cities and 200 days, the
constraints' most, scores from 1 to a top of 1 to 100, all drawn before
any is answered, in all five languages. Every implementation prints `10
tours of 200 cities and 200 days: sum 118000, checksum 257008677`. C
swaps two rows rather than making a new one each day.

BENCHTAB

## Verification

All five arms print the same output as `tourist.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `max(next[to],
best[from] + earned)` with `earned` from an `if` expression, `best =
next` each day, `best.iter().max().unwrap_or(0)`, a recursive function
taking the memo as `mut ref Vec[Vec[i64]]`, `Vec.filled(k, Vec.filled(n,
-1))`, `(0..k).rev()`, a `fold` whose accumulator is a `Vec[i64]` and
whose closure body is a `map` of `map(..).max().unwrap()` collected,
with `if` as an operand of `+`, and `last.into_iter().max().unwrap()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 30 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `let n = n as
usize;` became `as i64`; `vec![0; n]` became `Vec.filled(n, 0i32)`;
and in the glue `&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&x|`
lost its `&`, `Solution::` became `Solution.` and the closing `as i64`
was dropped. `ndp[dest].max(v)` and `*dp.iter().max().unwrap()` passed
as written. `for i in 0..k as usize` also passed as written and drew no
`usize_outside_ffi` warning, though the `let` beside it was rewritten;
that is noted for review rather than changed by hand, as in 3307.
