# 3244. Shortest Distance After Road Addition Queries II

You are given an integer `n` and a 2D integer array `queries`. There
are `n` cities numbered from `0` to `n - 1`. Initially, there is a
**unidirectional** road from city `i` to city `i + 1` for all `0 <= i
< n - 1`. `queries[i] = [u_i, v_i]` represents the addition of a new
**unidirectional** road from city `u_i` to city `v_i`. After each
query, you need to find the **length** of the **shortest path** from
city `0` to city `n - 1`. There are no two queries such that
`queries[i][0] < queries[j][0] < queries[i][1] < queries[j][1]`.
Return an array `answer` where for each `i` in the range `[0,
queries.length - 1]`, `answer[i]` is the length of the shortest path
from city `0` to city `n - 1` after processing the **first** `i + 1`
queries.

```
n = 5, queries = [[2, 4], [0, 2], [0, 4]]  ->  [3, 2, 1]
n = 4, queries = [[0, 3], [0, 2]]          ->  [1, 1]
```

**Constraints:** `3 <= n <= 10^5`, `1 <= queries.length <= 10^5`,
`queries[i].length == 2`, `0 <= queries[i][0] < queries[i][1] < n`,
`1 < queries[i][1] - queries[i][0]`, there are no repeated roads among
the queries, and no two queries cross as above.

## Approaches

Because no two roads cross, the shortest route is always one chain of
cities from 0 to `n - 1`: a road from a city on it takes every city
strictly between its ends off it for good, and a road from a city
already off it lies inside an earlier road and changes nothing. The
distance is the number of cities left on the chain, less one.

| file | mechanism |
|---|---|
| `roads.kara` ★ | each city keeps the next city on the route, -1 once it is off; a road walks that chain from its start to its end, marking each city it passes. Every city goes at most once. O(n + q) |
| `roads_set.kara` | the cities on the route in a `SortedSet`; a road from a city in the set removes the set's `range(u + 1, v)`. O((n + q) log n) |
| `roads_jump.kara` | a union-find in which a city taken off points at the city after it, so a find with path halving lands on the next city still on the route. O((n + q) α(n)) |
| `roads_segment.kara` | a segment tree of 1s over the cities; a road from a city whose leaf is still 1 clears `u + 1 .. v - 1`, descending only into nodes whose sum is not 0, and the root's sum less one is the distance. O((n + q) log n) |
| `roads_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `usize` next array with 0 marking a city gone and a running count; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's two examples and two more
(a road inside one already taken, and a road whose start has already
gone), one line each; 100000 cities, the constraints' most, with the
roads nested in power-of-two levels and shuffled (99989 roads), 49999
roads of length 2 end to start, and the long road first with those
after it, each folded to its last distance and a checksum; then 3000
random cases of 3 to 40 cities and up to 30 roads that do not cross,
folded into a checksum. `roads.py` mirrors the ★ arm, and its output is
byte-identical.

```
[3, 2, 1]
[1, 1]
[1, 1, 1]
[3, 3, 1]
99989 (10, 30039500) (50000, 758807173) (1, 855637968)
3000 random cases: last-distance sum 11170, checksum 909678312
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: after each query every route from city 0 to city `n -
1` over the roads so far is walked out in turn, and the answer is the
fewest roads on any of them. It draws 2000 random cases of 3 to 10
cities and 1 to 8 distinct roads of length 2 to 5, a road kept only
when it crosses none drawn before it, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | no answer longer than the one before it |
| P3 | every answer at most `n - 1`, and at least `n - 1` over the longest road so far, rounded up |
| P4 | the roads given in reverse order: the same last answer |
| P5 | the first answer is `n - 1` less what the first road skips |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, distance sum 12622: checksum
68318064, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a city taken off left pointing onward | P1 351, P3 211, P4 589, P6 351 |
| M2 | ★: a road skipping one city ignored | P1 1130, P4 167, P5 916, P6 1130 |
| M3 | set: the road's start taken off with the cities it skips | P1 2000, P3 1057, P4 396, P5 2000, P6 2000 |
| M4 | set: city 0 never on the route | P1 1662, P3 233, P5 1599, P6 1662 |
| M5 | jump: a city taken off pointing two cities on | P1 246, P4 444, P6 246 |
| M6 | jump: the last city before the road's end kept | P1 2000, P5 2000, P6 2000 |
| M7 | segment: the road's end cleared too | P1 2000, P3 1040, P4 242, P5 2000, P6 2000 |
| M8 | segment: a city at a midpoint looked for on the wrong side | P1 248, P4 430, P6 248 |
| M9 | solution: the last city before the road's end kept | P1 2000, P4 562, P5 2000, P6 2000 |
| M10 | solution: each road taking one city off, however many it skips | P1 1320, P4 845, P5 1084, P6 1320 |

Several obvious mutants were left out because they change no answer:
dropping the set arm's check that a road's start is still on the route,
or the union-find's path halving, or the segment tree's stop at an
empty node, and pointing a city taken off at the road's end in place of
-1 or 0. A road from a city off the route lies inside an earlier road,
so by that argument none of these can change an answer; they were
not run.

One mutant of the first draft was replaced because it did not answer:
pointing each city two cities on in the solution's starting chain let
a later road walk into a city already marked 0, and from there round
city 0 without end, until the city count overflowed `i32`.

## Benchmarks

The bench runs the ★ arm on 60 cases of 50000 cities, each with the
roads of a random nested split (the span cut at a random city and each
part cut again, each part of length 2 or more a road on a coin flip),
shuffled, about 1.5 million roads in all, all drawn before any is
answered, in all five languages. Every implementation prints `60 cases
of 50000 cities, 1499779 roads: last-distance sum 393, checksum
500930488`.

BENCHTAB

## Verification

All five arms print the same output as `roads.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: `(1..=n).collect()`
into a `Vec[i64]` for the next pointers and the union-find, a
`SortedSet[i64]` whose `range(u + 1, v)` was collected with `.map(|c|
*c)` before the removals, a recursive segment tree over a
`Vec.filled(4 * n, 0)`, and in the harness a `while let Some((lo, hi)) =
stack.pop()` over a `Vec[(i64, i64)]` in the bench and a
`queries.iter().all(..)` closure calling a free function to keep the
random roads from crossing.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 18 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<..>` became `Vec[..]`; `Vec::with_capacity` became
`Vec.with_capacity`; `&&` became `and`; and in the glue `&Vec<Vec<i64>>`
became `ref Vec[Vec[i64]]`, `|&v|` lost its `&` and `Solution::` became
`Solution.`. The `usize` cities, `let n = n as usize`,
`(1..=n).collect()` into a `Vec[usize]`, `n as i32 - 1` and the glue's
`.into_iter().map(|d| d as i64)` passed as written.
