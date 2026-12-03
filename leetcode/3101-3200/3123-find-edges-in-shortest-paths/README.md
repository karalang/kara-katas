# 3123. Find Edges in Shortest Paths

You are given an undirected weighted graph of `n` nodes numbered from 0
to `n - 1`, given as `edges` where `edges[i] = [a_i, b_i, w_i]` is an
edge between `a_i` and `b_i` of weight `w_i`. Consider all the
shortest paths from node 0 to node `n - 1`. Return a boolean array
`answer` of length `m` where `answer[i]` is `true` if edge `i` is
part of at least one shortest path, and `false` otherwise. If node
`n - 1` cannot be reached, every entry is `false`.

```
n = 6, edges = [[0,1,4],[0,2,1],[1,3,2],[1,4,3],[1,5,1],[2,3,1],[3,5,3],[4,5,2]]
  ->  [true,true,true,false,true,true,true,false]
n = 4, edges = [[2,0,1],[0,1,1],[0,3,4],[3,2,2]]
  ->  [true,false,false,true]
```

**Constraints:** `2 <= n <= 5 * 10^4`; `1 <= m <= min(5 * 10^4, n
(n - 1) / 2)`; `0 <= a_i, b_i < n`, `a_i != b_i`; `1 <= w_i <= 10^5`.

## Approaches

An edge `(a, b, w)` is on a shortest path exactly when the distance
from 0 to one end, `w`, and the distance from the other end to `n - 1`
add up to the shortest distance.

| file | mechanism |
|---|---|
| `edges.kara` ★ | Dijkstra from node 0 and from node `n - 1`, each with a smallest-first `PriorityQueue` of (distance, node), then the test above in both directions in a closure. O(m log m) |
| `edges_back.kara` | one Dijkstra, from node 0 only, then a walk back from `n - 1` over a `Vec` stack: an edge whose far end's distance plus its weight is the near end's distance is marked, and the walk goes on from the far end. O(m log m) |
| `edges_dense.kara` | Dijkstra without a queue: each round scans every node for the nearest one not yet settled, from both ends. O(n^2 + m) |
| `edges_set.kara` | Dijkstra with a `SortedSet` of (distance, node) as the queue, an entry taken out and put back when its distance falls; the edge test takes the end nearer 0 first. O(m log n) |
| `edges_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `fn dijkstra` over a `BinaryHeap<Reverse<(i64, usize)>>`, run from both ends; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples, as `T` and
`F` marks; a graph of 3000 nodes and 15000 edges of weight 1 or 2, the
edges on a shortest path counted and a checksum over their places; then
3000 random graphs of 2 to 8 nodes and 1 to 12 edges of weight 1 to 4,
the marked edges summed and a checksum. The random graphs may repeat an
edge between the same two nodes, which the constraints' bound on `m`
rules out. `edges.py` mirrors the ★ arm, and its output is
byte-identical.

```
TTTFTTTF TFFT
12 edges on a shortest path, checksum 145907846
3000 random graphs: edge sum 4421, checksum 52802109
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every simple path from node 0 to node `n - 1` is walked,
edge by edge, the lightest weight among them found, and an edge is
marked when some path of that weight uses it. It draws 2000 random
graphs of 2 to 6 nodes and 1 to 8 edges of weight 1 to 3, all before
any arm answers.

| | property |
|---|---|
| P1 | the marks are the literal reading's |
| P2 | every weight doubled: the same marks |
| P3 | the edges listed in reverse order: the marks reversed |
| P4 | nodes 0 and `n - 1` swapped: the same marks |
| P5 | an edge is marked exactly when node `n - 1` can be reached, and then one at node 0 and one at node `n - 1` are |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 graphs, marked edge sum 2711: checksum
20297166, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same graphs, every simple
path by depth-first search, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each edge put in one end's list only | P1 834, P4 1170, P5 618, P6 834 |
| M2 | ★: an edge tested in its listed direction only | P1 979, P4 1518, P5 709, P6 979 |
| M3 | back: an edge one heavier than tight taken too | P1 723, P2 723, P4 77, P6 723 |
| M4 | back: the walk stops after the edges into n - 1 | P1 403, P4 403, P5 356, P6 403 |
| M5 | dense: the farthest open node settled first | P1 4, P4 10, P5 3, P6 4 |
| M6 | dense: an edge never tested from its second end | P1 979, P4 1518, P5 709, P6 979 |
| M7 | set: the far end always taken as the second | P1 979, P4 1518, P5 709, P6 979 |
| M8 | set: the near end taken as the farther from 0 | P1 1518, P5 1518, P6 1518 |
| M9 | solution: the second direction never tested | P1 979, P4 1518, P5 709, P6 979 |
| M10 | solution: both runs from node 0 | P1 1518, P4 398, P5 1518, P6 1518 |

## Benchmarks

The bench runs the ★ arm on 6 graphs of 30000 nodes and 150000 edges of
weight 1 to 4, built first, in all five languages, every marked edge's
place folded into the checksum. Each language uses its own heap
(`PriorityQueue` in Kāra, `BinaryHeap` with `Reverse` in Rust,
`container/heap` in Go, `heapq` in Python, a hand-written binary heap
over a flat adjacency in C). Every implementation prints `6 graphs of
30000 nodes and 150000 edges: checksum 28307867`.

BENCHTAB

## Verification

All five arms print the same output as `edges.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm first asked for `PriorityQueue.min_first()`; `karac check`
refuses it with E0236 and says `PriorityQueue.new()` already pops the
smallest first, and `karac fix` made it `new()`. The harness first
counted the marks with `filter(|x| **x)`; `karac check` refuses the
second `*` on a copied `bool` with E0209, and `karac fix` dropped it.
The back, dense and set arms checked clean as written. The
differential's path walk first took its goal as `ref i64`; that checked
clean, and was made a plain `i64` by hand before it ran.

The bench's graphs were first drawn over 50000 nodes; the harness's
`next_random` returns values below 32768, so nodes above that had no
edges, node `n - 1` was never reached and every implementation printed
checksum 0. They are drawn over 30000 nodes.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 58 fixes; a second run found nothing left. The nested
`fn dijkstra` was moved above `impl Solution` and `struct Solution {}`
added; the two `use` lines were dropped and `BinaryHeap::new()` with
`Reverse(..)` pushes and pops became `PriorityQueue.new()` with plain
tuples; `usize` became `i64`; `vec![..; n]` became `Vec.filled(n,
..)` (and `vec![vec![]; n]` `Vec.filled(n, Vec.new())`); `i64::MAX`
became `i64.MAX`; `for &(v, w) in &g[u]` became `for (v, w) in ref
g[u]` and `&g` arguments plain `g`; `&&` became `and`; and in the
glue `&Vec<..>` became `ref Vec[..]`, `|&x|` became `|x|` and
`Solution::` became `Solution.`.
