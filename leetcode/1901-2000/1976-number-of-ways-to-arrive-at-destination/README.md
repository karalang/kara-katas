# 1976. Number of Ways to Arrive at Destination

You are in a city that consists of `n` intersections numbered from `0`
to `n - 1` with bi-directional roads between some intersections. The
inputs are generated such that you can reach any intersection from any
other intersection and that there is at most one road between any two
intersections. You are given an integer `n` and a 2D integer array
`roads` where `roads[i] = [u_i, v_i, time_i]` means that there is a road
between intersections `u_i` and `v_i` that takes `time_i` minutes to
travel. You want to know in how many ways you can travel from
intersection `0` to intersection `n - 1` in the shortest amount of time.
Return the number of ways you can arrive at your destination in the
shortest amount of time. Since the answer may be large, return it modulo
`10^9 + 7`.

```
n = 7, roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],
                [3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]]  ->  4
n = 2, roads = [[1,0,10]]                                  ->  1
```

**Constraints:** `1 <= n <= 200`; `n - 1 <= roads.length <= n * (n - 1)
/ 2`; `roads[i].length == 3`; `0 <= u_i, v_i <= n - 1`; `1 <= time_i <=
10^9`; `u_i != v_i`; there is at most one road connecting any two
intersections; you can reach any intersection from any other
intersection.

The arms are `fn count_paths(n: i64, roads: Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `count_paths.kara` ★ | Dijkstra from 0 over a smallest-first `PriorityQueue` of (time, node); each node's ways are the sum of the ways of the nodes it is reached from at its shortest time, which are settled before it, as every road takes a positive time. O(m log m) |
| `count_paths_dense.kara` | Dijkstra without a heap, as `n` is at most 200: the times in an `n` by `n` table, and each round the nearest node not yet settled picked by a scan. O(n^2) |
| `count_paths_order.kara` | the shortest times first, by Dijkstra; then the nodes sorted by their time with `sort_by_key`, and each node's ways summed from the roads into it that lie on a shortest path. O(m log m) |
| `count_paths_memo.kara` | the shortest times by Bellman-Ford, every road relaxed both ways until a round changes nothing; then the ways counted back from `n - 1` by a remembered recursion. O(nm) |
| `count_paths_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `BinaryHeap` of `Reverse((i64, usize))`, `vec![vec![]; n]`, `for &(v, t) in &graph[u]`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`4 1`); six
edges, one node and no road, a triangle whose two ways tie, the same
with the direct road one longer, a path of four, three diamonds in a
row, and a path of 200 nodes of the longest roads (`1 2 1 1 8 1`); the
constraints' most, 200 nodes, 66 diamonds and one more road for `2^66`
ways, every pair joined by a road as long as their numbers are apart, so
that every rising path is a shortest one, for `2^198` ways, and 3000
random roads of times from 1 to 3 (`the most: 329376018 124861268 10`);
and 3000 random cases of 1 to 8 nodes, up to 8 roads more than a tree
(`3000 random cases: checksum 941102579`). `count_paths.py` mirrors the
★ arm, and its output is byte-identical; Python's literal reading, every
walk that visits no intersection twice tried, agrees with it on 3000
random cases, and Python's `pow(2, 66, 10**9 + 7)` and `pow(2, 198,
10**9 + 7)` agree with the first two of the most. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 31 fixes by `karac fix`'s count, and
its diff is: the `use` lines dropped and `struct Solution {}` added;
`Vec<Vec<i32>>` to `Vec[Vec[i32]]`; `as usize` to `as i64`;
`vec![vec![]; n]`, `vec![i64::MAX; n]` and `vec![0i64; n]` to
`Vec.filled(n, Vec.new())`, `Vec.filled(n, i64.MAX)` and `Vec.filled(n,
0)`; `BinaryHeap::new()` to `PriorityQueue.new()`, with every
`Reverse(...)` taken off, as Kāra's queue is smallest first; `(0i64,
0usize)` to `(0, 0)`; `for road in &roads` to `for road in ref roads`
and `for &(v, t) in &graph[u]` to `for (v, t) in ref graph[u]`; and in
the adapter, `|&x|` to `|x|`, `Solution::` to `Solution.`, and an `as
i64` on the `i32` answer, which widens itself, dropped. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every walk from 0 that visits no intersection twice tried by
a depth-first search, the shortest time to `n - 1` among them and how
many take it, as a shortest walk never comes back to an intersection. It
runs 2000 random cases of 1 to 7 nodes, up to 8 roads more than a tree,
of times from 1 to 3. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the nodes between the first and the last renamed by a shuffle give the same count |
| P3 | every time doubled gives the same count |
| P4 | a road from 0 to `n - 1` of the shortest time, where there is none, adds one way |
| P5 | one more node past the last, joined to it alone, gives the same count |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 10639368,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Two first
edits were replaced, and the table holds the second edit tried in their
place: the order arm's ways summed only from lower-numbered nodes, which
is the same edit as leaving the nodes unsorted, M5, and fails the same
cases; and the memo arm's Bellman-Ford relaxing each road one way only,
which leaves a node unreached and so stops on an overflow, at `i64.MAX`
plus a time. Two edits that would have survived were set aside before
running: a settled node not skipped in the dense arm, as a road back to
it is never shorter with positive times, and the memo arm's remembering
dropped, which only makes it slower.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a node reached sooner given one way, not the ways of the node before it | P1 18, P2 1, P4 17, P5 196, P6 72 |
| M2 | ★: a tie adding one way, not the ways of the node before it | P1 13, P2 1, P4 18, P6 52 |
| M3 | dense: the farthest node not yet settled picked each round | P1 211, P4 447, P6 211 |
| M4 | dense: a node reached sooner keeping the ways it had | P1 105, P2 20, P4 41, P6 105 |
| M5 | order: the nodes left in their numbered order | P1 35, P2 63, P6 35 |
| M6 | order: the nodes sorted by half their time | P1 2, P2 16, P3 2, P6 2 |
| M7 | memo: each node's count remembered one too many | P1 21, P6 21 |
| M8 | memo: the ways summed from every nearer neighbour, not only those on a shortest path | P1 405, P6 405 |
| M9 | solution: a node queued at the time of the node before it | P1 900, P2 371, P4 447, P5 1228, P6 900 |
| M10 | solution: every road taken as one minute | P1 300, P4 447, P6 300 |

## Benchmarks

The bench draws ten road maps of 200 intersections and 4000 roads, of
times from 1 to 3, once, and makes 2000 calls of the ★ arm, each on the
map the checksum so far picks. Each call builds its lists of neighbours
and runs Dijkstra over its language's heap: Kāra's `PriorityQueue`,
Rust's `BinaryHeap` of `Reverse` pairs, Go's `container/heap`, Python's
`heapq`, and in C a binary heap written out, over neighbours laid out by
node in two flat arrays. Every implementation prints `2000 calls:
checksum 285958800`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.30 s against Rust's 0.37 s (0.35 s with
overflow checks on), C's 0.15 s and Go's 0.84 s; Python takes 3.0 s.
