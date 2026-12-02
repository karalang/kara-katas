# 2662. Minimum Cost of a Path With Special Roads

You are given an array `start` where `start = [startX, startY]` is your
initial position `(startX, startY)` in a 2D space, and an array `target`
where `target = [targetX, targetY]` is your target position. The cost of
going from a position `(x1, y1)` to any other position `(x2, y2)` is
`|x2 - x1| + |y2 - y1|`. There are also some special roads, given in a 2D
array `specialRoads` where `specialRoads[i] = [x1i, y1i, x2i, y2i,
costi]` means the i-th special road goes in one direction from
`(x1i, y1i)` to `(x2i, y2i)` with a cost of `costi`. A road can be used
any number of times. Return the minimum cost required to go from
`(startX, startY)` to `(targetX, targetY)`.

```
start = [1,1], target = [4,5], specialRoads = [[1,2,3,3,2],[3,4,4,5,1]]                         ->  5
start = [3,2], target = [5,7], specialRoads = [[5,7,3,2,1],[3,2,3,4,4],[3,3,5,5,5],[3,4,5,6,6]]  ->  7
start = [1,1], target = [10,4], specialRoads = [[4,2,1,1,3],[1,2,7,4,4],[10,3,6,1,2],[6,1,1,2,3]] ->  8
```

**Constraints:** `start.length == target.length == 2`;
`1 <= startX <= targetX <= 10^5`; `1 <= startY <= targetY <= 10^5`;
`1 <= specialRoads.length <= 200`; `specialRoads[i].length == 5`;
`startX <= x1i, x2i <= targetX`; `startY <= y1i, y2i <= targetY`;
`1 <= costi <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `roads.kara` ★ | only the road ends matter: a best path walks straight from point to point and takes roads in between. Dijkstra over the road ends, every end reaching every other, the nearest unsettled one picked by a scan; the end of road j is reached from the end of road i by the walk to j's start plus j's cost, and the answer is the plain walk or the best end plus the walk on. O(k^2) |
| `roads_heap.kara` | Dijkstra over the start, the target and the road ends with a smallest-first `PriorityQueue` of (cost, node), a node popped dearer than its best skipped, and the target returned when it is popped. O(k^2 log k) |
| `roads_naive.kara` | Bellman and Ford: the cost of standing at each road's end starts at the walk from the start plus the road, and every round tries every road after every other, until a round improves nothing. O(k^3) |
| `roads_rec.kara` | recursion: Dijkstra's rounds as a recursion, each call finding the nearest unsettled end by a recursion over the roads, settling it, offering every other road the way through it, and recursing on the rest with the best cost to the target so far. Depth: k |
| `roads_iter.kara` | iterators: Bellman and Ford as k rounds of `fold`, each `map`ping every road to the `min` over every road's end of the way through it; the answer the `min` of the walks on, `chain`ed with the plain walk. O(k^3) |
| `roads_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `Vec<Vec<i32>>` in, `i32` out, a `HashMap<(i32, i32), i32>` of the best cost at each point, a `BinaryHeap` of `Reverse((cost, x, y))`, `*dist.get(&key).unwrap_or(&i32::MAX)`, `for r in &special_roads` and `unreachable!()` after the loop; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (the start the target, a road dearer than the walk, two roads in a
chain, and roads taken back across the rectangle), then 2000 random
cases of 1 to 8 roads in a rectangle up to 20 across, each road costing
1 to 30, and 3 of 80 roads in one up to 100000 across, each costing 1 to
100000, as a total of the answers and a checksum. The big cases have 80
roads, not 200, because the iter arm makes all k rounds of k by k, and
under `karac __mir-run` 200 roads took it 49 s. `roads.py` mirrors the ★
arm and its output is byte-identical. The mirror was checked against
Floyd and Warshall over every point named, the walk between every pair
and each road an edge, on 5000 random cases of 1 to 7 roads in a
rectangle up to 15 across, and the two agreed on all of them.

## Check and fix

The heap and rec arms were first written with `let r = roads[j];`.
`check` reports it (E_INDEX_MOVE_NON_COPY: a `Vec[i64]` cannot be moved
out of an index) and `karac fix` borrows it, `let r = ref roads[j];`, in
one call. The rec arm was later rewritten, as the depth-first relaxation
it first held does exponential work in the worst case and took 143 s on
the 200-road cases under `karac __mir-run`; the rewrite has no such
line. `check` flagged none of the other three Kāra arms, and `karac fix`
finds nothing on any of the five.

The template wrote `use std::cmp::Reverse;` and `use
std::collections::{BinaryHeap, HashMap};`, `Vec<..>` five times,
`HashMap<..>` with `HashMap::new()`, `BinaryHeap::new()`, three
`Reverse(..)` wrappers, five `&` arguments to `get` and `unwrap_or`,
three `i32::MAX`, `&&`, `for r in &special_roads`, `unreachable!()`,
`struct Solution;`, three `|&x|` closures and a `Solution::` call.
`check` reports 21 errors and `karac fix` carries the arm in one call,
reporting 45 edits. The `use` lines go; `BinaryHeap::new()` becomes
`PriorityQueue.new()`, Kāra's smallest-first queue, and with it the
`Reverse` wrappers leave the pushes and the `while let` pattern;
`HashMap` becomes `Map`; the `&`s leave the arguments, which Kāra borrows
with no sigil, and `&special_roads` in the loop becomes `ref
special_roads`; `i32::MAX` becomes `i32.MAX`, `&&` becomes `and` and
`unreachable!()` the function `unreachable()`. The generic brackets, the
struct, the closures' `&` and the `::` path take Kāra's spelling, and the
adapter's `as i64` goes, as the `i32` result widens. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every cell of the rectangle from the start to the target is a
position, a step to a side neighbour costs 1 and each special road costs
its own, and the cheapest cost of every position is relaxed over every
move until a sweep changes nothing. It checks 400 random cases of 1 to 5
roads in a rectangle up to 8 cells a side, all drawn before any arm
answers.

The roads are drawn so that they matter: half start where the road
before ended, or at the start, three in four head towards the target,
and each costs from 1 to one more than half its length. Drawn evenly
over the rectangle with costs of 1 to 12, roads beat the plain walk in
76 cases of the 400 and a chain of two roads beat every single road in
none, and five edits that broke only the way from one road to the next,
such as one round of Bellman and Ford, survived.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | x and y swapped everywhere: the same answer |
| P3 | the roads in reverse order: the same answer |
| P4 | every coordinate and every road's cost doubled: the answer doubled |
| P5 | a road added from the last road's end to the first road's start, costing one more than the walk between them: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 1982: checksum 88890706, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against Dijkstra
over the cells in Python. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the walk measured as the longer side | P1 231, P6 231 |
| M3 | ★: the plain walk never considered | P1 43, P6 43 |
| M6 | ★: the target walked to from a road's start | P1 274, P5 1, P6 274 |
| M7 | heap: the dearest popped first | P1 274, P6 274 |
| M8 | heap: a road's start read y first | P1 149, P6 149 |
| M9 | heap: the roads free | P1 357, P5 31, P6 357 |
| M12 | naive: one round only | P3 1 |
| M14 | naive: a road followed only by an earlier one | P1 38, P3 41, P6 38 |
| M16 | naive: the dearest finish kept | P1 370, P5 305, P6 370 |
| M17 | rec: the farthest end settled first | P1 41, P6 41 |
| M18 | rec: the walk to a road read y first | P1 39, P6 39 |
| M21 | rec: the first road's cost left out | P1 357, P5 12, P6 357 |
| M22 | iter: one round only | P1 1, P6 1 |
| M23 | iter: each round forgetting the road's last cost | P1 274, P5 34, P6 274 |
| M26 | iter: a road's cost left out after the first round | P1 143, P5 30, P6 143 |
| M27 | solution: done on reaching the target column | P1 131, P2 280, P5 1, P6 131 |
| M28 | solution: the walk to the target read across | P1 201, P2 186, P6 201 |

P1 and P6 kill sixteen, P5 seven, P2 and P3 two each, and P4 none:
doubling every coordinate and cost doubles every path alike, so no slip
here breaks it. M12, the naive arm's one round of Bellman and Ford, is
killed by P3 alone. The roads that chain are drawn in the order they
chain, so one round through them in order finds every chain; with the
roads reversed it finds one only a round at a time, and a single round
falls short. The iter arm's one round (M22) sweeps the roads in the
same order but builds each round from the last one whole, so it misses
a chain even in order, on one case of the 400.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Ten fail with the same counts as a kept edit, because the same slip
fails alike in every arm: the first road's cost left out (M2, as M21);
the dearest end settled first, or each road's cost counted twice after
the first (M4, M20, as M17); a road's end taken as its start, its node
placed at its start, the target walked to from the start, or the way on
taken from a road's start (M5, M10, M11, M19, as M7); the target walked
to from a road's start (M13, M25, as M6); and the plain walk dropped
(M24, as M3). Four fail in ways of their own but were left over once
their arm had its share: the naive arm's roads' starts reached for free
(M15), and the template's best kept at a road's start, each road one
cheaper, and the first road never taken (M29, M30, M31).

Before the merged run, the rec arm was rewritten (see Check and fix)
and its five edits written again for the new arm, and the ★ arm's walk
to the next road's end rather than its start, which failed as M17, gave
its place to M6.

## Verification

Every arm prints the same output as `roads.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.28 to 0.7 s under every lane (compile included where there is one),
except the iter arm under `karac __mir-llvm-asan`, 1.4 s, and under
`karac __mir-run`, 4.3 s; the differential takes 0.88 to 2.0 s.

## Benchmarks

The bench builds 1000 roads in a square 100000 across, each costing 1 to
100000, once from its own generator, the start at one corner and the
target at the other, then makes 100 passes, each drawing 20 roads the
generator picks again and asking for the answer, and folds every answer
plus the pass into the checksum. It uses the ★ arm's Dijkstra with a
scan in all five languages. Every implementation prints `100 passes over
1000 roads: checksum 789463583`, under both a `KARAC_AUTO_PAR=0` build
and a default one.

BENCHTAB
