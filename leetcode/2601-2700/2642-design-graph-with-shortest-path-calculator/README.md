# 2642. Design Graph With Shortest Path Calculator

There is a directed weighted graph of `n` nodes numbered `0` to `n - 1`.
The edges are given as `edges[i] = [from, to, edgeCost]`. Implement the
`Graph` class: `Graph(int n, int[][] edges)` opens it with those edges,
`addEdge(int[] edge)` adds an edge (no edge between the two nodes exists
yet), and `shortestPath(int node1, int node2)` returns the minimum cost
of a path from `node1` to `node2`, or `-1` if there is none.

```
Graph(4, [[0,2,5],[0,1,2],[1,2,1],[3,0,3]])
shortestPath(3, 2)  ->  6
shortestPath(0, 3)  ->  -1
addEdge([1, 3, 4])
shortestPath(0, 3)  ->  6
```

**Constraints:** `1 <= n <= 100`; `0 <= edges.length <= n * (n - 1)`;
no self loops or repeated edges; `1 <= edgeCost <= 10^6`; at most 100
calls each to `addEdge` and `shortestPath`.

## Approaches

| file | mechanism |
|---|---|
| `graph.kara` ★ | lists of outgoing edges; an added edge goes on its list, and a question is answered by Dijkstra's search with a smallest-first `PriorityQueue`, stopping when the target is settled. O(1) an edge, O((n + m) log m) a question |
| `graph_floyd.kara` | every distance kept: Floyd-Warshall fills the table once, and an added edge (u, v) lets each pair i, j take i to u, the edge, and v to j when that is cheaper; a question reads the table. O(n^3) to open, O(n^2) an edge, O(1) a question |
| `graph_naive.kara` | the edges kept as one list, and a question answered by Bellman-Ford: every edge relaxed, round after round, until a round changes nothing. O(nm) a question |
| `graph_rec.kara` | recursion: Dijkstra's search over an array, each call settling the nearest node not yet settled, relaxing its edges, and recursing. Depth: up to n |
| `graph_iter.kara` | iterators: Dijkstra's search over an array, each round's nearest unsettled node found by `filter` and `min_by_key`, its edges relaxed with `for_each`. O(n^2 + m) a question |
| `graph_solution.kara` | LeetCode's Rust template: `struct Graph` with `adj: Vec<Vec<(usize, i32)>>`, `&mut self` and `&self` receivers, Dijkstra with `BinaryHeap<Reverse<(i32, usize)>>`, `vec![i32::MAX; n]` and a stale-entry `continue`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Each arm is a `Graph` type with the three operations, and the harness
drives it through `open_graph`, `add` and `ask`. Every arm prints the
same 5 lines: LeetCode's example and two more (one node asked for
itself, and a path a later, cheaper edge shortens), then 1000 random
graphs of 1 to 8 nodes with up to 12 starting edges and 20 steps, costs
to 9, and 3 of 100 nodes with 1000 starting edges and 200 steps, costs
to 1000000, each step an edge not yet in the graph half the time while
one is left and a question otherwise, as a total of the answers and a
checksum. `graph.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against Floyd-Warshall run
afresh for every question, on 3000 random graphs of 1 to 7 nodes with
15 steps each, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote two `use` lines, `Vec<..>` types, `&mut self` and
`&self`, `vec![vec![]; n as usize]` and `vec![i32::MAX; n]`,
`BinaryHeap::new()`, `Reverse(..)` around every heap entry, `for &(v, w)
in &self.adj[u]`, `Graph::new` and `|&x|` closures in the adapter.
`check` reports 15 errors and `karac fix` carries the arm in one call,
reporting 31 edits. The `use` lines go; `BinaryHeap::new()` becomes the
smallest-first `PriorityQueue.new()` and every `Reverse` goes, as the
items were wrapped to pop the smallest; `&mut self` becomes `mut ref
self` and `&self` a bare `self`; the `vec!`s become `Vec.filled`; the
generic brackets and `::` paths take Kāra's spelling; `&self.adj[u]`
becomes `ref self.adj[u]` and the `&` leaves the patterns; the
adapter's `as i64` goes, as the `i32` result widens. The `usize` in the
tuple type and its casts stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each question answered by trying every path from the one
node that visits no node twice, over the edges given so far, and taking
the cheapest, or -1. It checks 300 random graphs of 1 to 6 nodes with
up to 8 edges to start and 12 steps, a third of them added edges while
any pair is free and the rest questions, costs to 9, all drawn before
any arm answers. An arm's answers are its answers to the questions, in
order.

| | property |
|---|---|
| P1 | the answers are the statement read literally |
| P2 | every cost doubled: every answer doubled, and -1 stays |
| P3 | the nodes numbered from the other end: the same answers |
| P4 | every added edge there from the start: no answer larger, and none newly -1 |
| P5 | every question asked twice: each answer twice |
| P6 | each arm agrees with at least three of the other five |

The differential prints `300 graphs, total 6769: checksum 265577514,
10800 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Floyd-Warshall in Python. On a failure it prints the first ten and then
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
| M1 | ★: an added edge turned around | P1 239, P6 239 |
| M2 | ★: the first starting edge skipped | P1 146, P4 10, P6 146 |
| M4 | ★: the largest first | P1 111, P3 34, P4 49, P6 111 |
| M7 | floyd: the table never closed | P1 77, P4 75, P6 77 |
| M8 | floyd: an added edge only for its own pair | P1 80, P6 80 |
| M9 | floyd: the middle node innermost | P1 7, P3 10, P4 4, P6 7 |
| M12 | naive: one round only | P1 79, P6 79 |
| M13 | naive: a cheaper path not taken | P1 66, P4 3, P6 66 |
| M14 | naive: an added edge turned around | P1 157, P4 98, P6 157 |
| M17 | rec: the farthest settled first | P1 54, P4 8, P6 54 |
| M19 | rec: each cost counted twice | P1 233, P3 1, P4 6, P6 233 |
| M21 | rec: each added edge a loop | P1 233, P6 233 |
| M23 | iter: the starting edges turned around | P1 216, P4 99, P6 216 |
| M24 | iter: a cheaper path not taken | P1 47, P4 4, P6 47 |
| M26 | iter: each edge costing 1 | P1 230, P2 233, P6 230 |
| M29 | solution: no path answered 0 | P1 130, P4 90, P6 130 |
| M31 | solution: each step one dearer | P1 233, P2 233, P6 233 |

P1 and P6 kill all seventeen, P4 eleven, P3 three and P2 two. P5 kills
none, as no edit makes a question change the graph, so asking it again
gives the same answer however wrong; it stays as the one property that
would catch a question with a side effect.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Ten fail with the same counts as a kept edit, because the same slip
fails alike in every arm: each edge costing 1 (M3, as M26); no path
answered 0 (M5, M16, M25, as M29); a cheaper path not taken (M18, M27,
as M24); the farthest or largest settled first (M22, M28, as M17); and
the starting edges turned around (M30, as M23). Three more fail alike
with each other and no kept edit: the search started at distance 1, or
each answer one more (M6, M15, M20). The last two, far taken as reached
and an added edge free in the Floyd arm (M10, M11), each fail in a way
of their own but would leave that arm with four.

## Verification

Every arm prints the same output as `graph.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing
on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.32 to 1.0 s under the compiled lanes and AddressSanitizer and 1.0 to
2.8 s under `karac __mir-run`; the differential takes 1.1 to 1.4 s, and
2.6 s under `karac __mir-run`.

## Benchmarks

The bench builds a graph of 100 nodes and 1000 distinct edges with
costs to 1000000 once from its own generator, then asks 60000 questions
between nodes it picks, adding an edge not yet in the graph before
every 100th, and folds every answer plus the question's number into the
checksum. It uses the ★ arm's Dijkstra search in all five languages: a
`PriorityQueue` in Kāra, a `BinaryHeap` of `Reverse` entries in Rust,
`heapq` in Python, and a hand-written binary heap in C and Go. Every
implementation prints `60000 questions over 100 nodes: checksum
797203177`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
