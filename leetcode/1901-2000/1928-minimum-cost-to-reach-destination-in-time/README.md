# 1928. Minimum Cost to Reach Destination in Time

There is a country of `n` cities numbered from `0` to `n - 1` where all
the cities are connected by bi-directional roads. The roads are
represented as a 2D integer array `edges` where `edges[i] = [xi, yi,
timei]` denotes a road between cities `xi` and `yi` that takes `timei`
minutes to travel. There may be multiple roads of differing travel times
connecting the same two cities, but no road connects a city to itself.
Each time you pass through a city, you must pay a passing fee. This is
represented as a 0-indexed integer array `passingFees` of length `n`
where `passingFees[j]` is the amount of dollars you must pay when you
pass through city `j`. In the beginning, you are at city `0` and want to
reach city `n - 1` in `maxTime` minutes or less. The cost of your
journey is the summation of passing fees for each city that you passed
through at some moment of your journey (including the source and
destination cities). Given `maxTime`, `edges`, and `passingFees`, return
the minimum cost to complete your journey, or `-1` if you cannot
complete it within `maxTime` minutes.

```
maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]], passingFees = [5,1,2,20,20,3]  ->  11
maxTime = 29, the same roads and fees                                                                        ->  48
maxTime = 25, the same roads and fees                                                                        ->  -1
```

**Constraints:** `1 <= maxTime <= 1000`, `n == passingFees.length`, `2
<= n <= 1000`, `n - 1 <= edges.length <= 1000`, `0 <= xi, yi <= n - 1`,
`1 <= timei <= 1000`, `1 <= passingFees[j] <= 1000`, the graph may
contain multiple edges between two nodes, the graph does not contain
self loops.

The arms are `fn min_cost(max_time: i64, edges: Vec[Vec[i64]],
passing_fees: Vec[i64]) -> i64`. A journey that comes back to a city it
passed through is never the cheapest, as the loop costs time and fees
and can be cut out, so paying a city's fee on each visit and paying it
once give the same least cost.

## Approaches

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | the least fee paid to stand in each city at exactly each minute, built a minute at a time: every road into a city extends a journey that stood at its other end the road's minutes before. The least over the minutes in the last city is the answer. O(maxTime · E) |
| `min_cost_dijkstra.kara` | journeys popped cheapest first from a `PriorityQueue` of `(fee, minutes, city)`, the first to pop in the last city the answer; a city popped again is gone on from only when it is reached sooner than every cheaper journey reached it. O(maxTime · E · log) |
| `min_cost_memo.kara` | top down: the least fee still to pay from each city with the minutes left in hand, by recursion over its roads, remembered in an `n` by `maxTime + 1` table. O(maxTime · E) |
| `min_cost_flat.kara` | the ★ table as one flat list, each city at each minute pulling its least fee from its neighbours' rows over adjacency lists. O(maxTime · E) |
| `min_cost_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ table over `i32`s, `i32::MAX / 2` for unreached), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`11 48
-1`); five edges, one road just in time, the same road a minute too
slow, two roads between the same two cities of which one is too slow,
and a cheap slow way against a dear fast one with time for the cheap one
and without it (`2 -1 2 3 102`); the constraints' most, 1000 cities,
1000 roads and 1000 minutes: a line of one-minute roads with a direct
road of 1000 minutes, a random map of roads of up to 10 minutes, and a
ladder of two rows of 500 cities, each step a minute or two (`the most:
1833 3032 250040`); and 3000 random maps of 2 to 7 cities, a tree and up
to 4 more roads, each road 1 to 6 minutes, 1 to 20 minutes in all and
fees of 1 to 20 (`3000 random cases: 574 with no way in time, checksum
440790152`). `min_cost.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, below, agrees with it on 3000
more random maps. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 28 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]` and
`Vec<i32>` to `Vec[i32]`; `i32::MAX` to `i32.MAX`; `vec![vec![inf; n];
mt + 1]` to `Vec.filled(mt + 1, Vec.filled(n, inf))`; `for e in &edges`
to `for e in ref edges`; the four casts `as usize` to `as i64`, as each
meets an `i64` here; and in the harness, `Vec<..>` to `Vec[..]` four
times, `|&x|` to `|x|` twice, `Solution::` to `Solution.` and the
answer's `as i64` dropped. The solution takes and answers `i32`s, so its
harness narrows the lists. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every journey from city 0 tried, road by road while the
minutes last, each journey's cost the fees of the cities it has passed
through, each city once, and the least cost of a journey standing in the
last city kept. It runs 2000 random maps of 2 to 6 cities, a tree and up
to 2 more roads, each road 2 to 6 minutes, 1 to 14 minutes in all, so
that the journeys stay few enough to try. Each arm meets six properties
on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the cities between the first and the last renamed at random, their fees with them |
| P3 | a minute more never costs more |
| P4 | every road and the time allowed twice as long |
| P5 | the roads listed backwards with their ends swapped; and no way, or between the two end cities' fees and every city's |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 78098599, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. M6 and M9 are the same edit to two arms, each road one
way only, and fail alike; so do M4, M7 and M10, three ways to lose a
journey that arrives on the last minute.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the first city's fee not paid | P1 1296, P5 1059, P6 5184 |
| M2 | ★: a road never taken when it uses every minute so far | P1 1296, P6 5184 |
| M3 | dijkstra: no time spent on a road | P1 282, P6 282 |
| M4 | dijkstra: a journey arriving on the last minute dropped | P1 162, P6 162 |
| M5 | memo: the cheapest rest kept, not the cheapest city and rest | P1 16, P3 2, P5 22, P6 16 |
| M6 | memo: each road one way only | P1 1042, P5 1107, P6 1042 |
| M7 | flat: the last minute never filled | P1 162, P6 162 |
| M8 | flat: the fee of the city left, not the city entered | P1 1211, P5 682, P6 1211 |
| M9 | solution: each road one way only | P1 1042, P5 1107, P6 1042 |
| M10 | solution: the last minute never read | P1 162, P6 162 |

## Benchmarks

The bench builds 20 maps once, each 1000 cities joined by a random tree
and one more road, each road 1 to 10 minutes, with fees of 1 to 1000,
and makes 100 calls of the ★ arm, each call's map and its time allowed,
500 to 1000 minutes, drawn from the checksum so far. Each call is handed
the map itself, not a copy, and builds its own table: a list of lists in
Kāra, Rust and Go, and one `malloc`ed block in C. It checks clean as
first written. Every implementation prints `100 calls: checksum
94059813`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.51 s against Rust's 0.69 s (0.62 s with
overflow checks on), C's 0.35 s and Go's 1.1 s; Python takes 22.4 s.
