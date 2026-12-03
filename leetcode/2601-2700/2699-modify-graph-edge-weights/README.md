# 2699. Modify Graph Edge Weights

You are given an undirected weighted connected graph of `n` nodes,
labelled `0` to `n - 1`, and an array `edges` where `edges[i] = [a, b,
w]` is an edge between `a` and `b` of weight `w`. Some edges have weight
`-1`, and the rest are positive. Give every `-1` edge a positive integer
weight in `[1, 2 * 10^9]` so that the shortest distance from `source` to
`destination` becomes exactly `target`. Return the edges, in any valid
modification, in their original order with the new weights, or an empty
array if it cannot be done. Edges whose weight was positive must not be
changed.

```
n = 5, edges = [[4,1,-1],[2,0,-1],[0,3,-1],[4,3,-1]], source = 0, destination = 1, target = 5
  ->  [[4,1,1],[2,0,1],[0,3,3],[4,3,1]]
n = 3, edges = [[0,1,-1],[0,2,5]], source = 0, destination = 2, target = 6  ->  []
n = 4, edges = [[1,0,4],[1,2,3],[2,3,5],[0,3,-1]], source = 0, destination = 2, target = 6
  ->  [[1,0,4],[1,2,3],[2,3,5],[0,3,1]]
```

**Constraints:** `1 <= n <= 100`, `1 <= edges.length <= n * (n - 1) / 2`,
`0 <= a, b < n`, `w == -1` or `1 <= w <= 10^7`, `a != b`,
`0 <= source, destination < n`, `source != destination`,
`1 <= target <= 10^9`; the graph is connected, with no self-loops and
no repeated edges.

## Approaches

| file | mechanism |
|---|---|
| `weights.kara` ★ | with every -1 edge at 2 * 10^9 the shortest path must not be under the target; then the -1 edges are set to 1 one at a time, and the first that brings the path to the target or below is raised by the difference, the rest staying at 2 * 10^9. Each path by Dijkstra over a `PriorityQueue`. O(k e log n), k the -1 edges |
| `weights_twice.kara` | the editorial's two passes: the first, with every -1 edge at 1, gives each node's least distance and the slack the target leaves; the second sets each -1 edge it meets from a settled u to v so that v costs the first pass's distance plus the slack, or 1 when that is less. The nearest node found by a scan. O(n^2 + e) |
| `weights_naive.kara` | the ★ arm's tries, each shortest path by Bellman-Ford: every edge relaxed both ways, n - 1 rounds. O(k n e) |
| `weights_rec.kara` | recursion twice: a depth-first walk that goes on from a node only when it reached it by a shorter way than before, and a recursion over the edge list for the tries. Depth: n for the walk, e for the tries |
| `weights_iter.kara` | iterators: the -1 edges' indices `filter`ed and the first that reaches the target found with `find`, each path a scan taking the nearest unsettled node with `min_by_key` and relaxing the edges `filter`ed to touch it |
| `weights_solution.kara` | LeetCode's Rust template: `i32`s and `Vec<Vec<i32>>` in and out, the editorial's two passes over a `BinaryHeap<Reverse<(i64, usize)>>`, adjacency of `(usize, usize)` neighbour and edge index, `as usize` casts and `i64::MAX / 4` as infinity; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (one edge to set, one edge that cannot change, and a -1 edge that
must stay out of the way), each as possible or impossible and, when
possible, whether the answer is valid; then 2000 random connected graphs
of 2 to 7 nodes and 3 of 40, as the count of possible graphs, of invalid
answers, and a checksum. The harness checks every answer with its own
shortest path, a scan sharing no code with the arms. `weights.py`
mirrors the ★ arm and its output is byte-identical. The mirror's
possible-or-not was checked against every way to weight the -1 edges
from 1 to the target or 2 * 10^9 on 2892 small graphs, and the two
agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template reports 18 errors, and `karac fix` carries the arm in one
call, reporting 55 edits. The two `use` lines go, as Kāra's
`PriorityQueue` is in scope and already pops the least, so every
`Reverse(..)` is taken off; `mut edges: Vec<Vec<i32>>` becomes `edges:
own Vec[Vec[i32]]` with `let mut edges = edges;` as the body's first
line; `as usize` casts are dropped where they index and become `as i64`
where they convert a value; `vec![x; n]` becomes `Vec.filled(n, x)` and
`vec![]` `Vec.new()`; `for &(v, i) in &adj[u]` becomes `for (v, i) in
ref adj[u]`; `i64::MAX` becomes `i64.MAX`, `0i64` a plain `0`, and the
`<>` generics, `::` paths and `struct Solution;` take Kāra's
spelling. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way to give the -1 edges a weight is tried, each from 1
to the target or 2 * 10^9, since any weight above the target serves as
well as that one, and the graph can be made when one way makes the
shortest path, by Bellman-Ford, exactly the target. An answer must be
valid: the same edges in the same order, the positive weights kept, the
-1 ones from 1 to 2 * 10^9, and a shortest path of exactly the target.
It checks 400 random connected graphs of 2 to 5 nodes with at most three
-1 edges and a target from 1 to 8, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally, and a valid one |
| P2 | with the source and destination swapped, it is possible exactly as before |
| P3 | with the edges listed backwards, it is possible exactly as before |
| P4 | with the positive weights and the target doubled, it is possible when it was |
| P5 | with a new node joined to the destination by an edge of weight 1, it is possible exactly as before |
| P6 | each arm agrees with at least three of the other five on whether it is possible |

The differential prints `400 graphs, 156 possible: checksum 163050032,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against the
same reading in Python. On a failure it prints the first ten and then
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
| M1 | ★: an exact fit refused | P1 25, P6 25 |
| M4 | ★: each edge one way only | P1 92, P2 136, P6 91 |
| M5 | ★: the source popped at 1 | P1 156, P6 156 |
| M7 | twice: every set edge at least 2 | P1 28, P2 2, P6 28 |
| M8 | twice: the slack one too large | P1 131, P6 131 |
| M10 | twice: a path under the target kept | P1 153, P6 153 |
| M12 | naive: one round short | P1 50, P2 24, P3 24, P5 50, P6 50 |
| M13 | naive: each edge one weight heavier one way | P1 108, P2 77, P4 16, P6 42 |
| M15 | naive: an exact fit at the start missed | P1 38, P4 21, P6 35 |
| M17 | rec: each step one heavier | P1 193, P4 34, P6 92 |
| M18 | rec: the last edge never tried | P1 65, P3 53, P5 65, P6 65 |
| M19 | rec: the positive edges tried | P1 201, P6 181 |
| M22 | iter: the farthest node settled first | P1 60, P6 59 |
| M24 | iter: a try meeting the target passed over | P1 22, P6 22 |
| M26 | iter: the first edge never tried | P1 72, P3 53, P6 72 |
| M27 | solution: a set edge allowed 0 | P1 6 |
| M31 | solution: the first pass with -1 at 0 | P1 10, P2 4, P6 10 |

P1 kills all seventeen, P6 sixteen, P2 five, and P3, P4 and P5 two or
three each. Most slips make a wrong answer that still agrees on whether
the graph can be made, which only the literal check with its validity
test sees; a slip that changes the answer's possibility shows in the
symmetries too, when it depends on the direction the edges are read in
or listed (P2, P3), on the scale of the weights (P4), or on where the
destination sits (P5). The template's set edge allowed 0 (M27) gives a
valid-looking path through a weight the statement forbids, and only P1's
range check catches it.

Twenty-nine of the thirty-one edits were killed, and none crashed or
failed differently under the two backends. Twelve killed ones are not
kept. Nine fail with the same counts as another edit: the raised edge
one too heavy, set to the difference, or one short (M2, M20, M25, all P1
131 alone); each try at 2 and the twice arm's first pass at 2 (M6, M9);
the naive arm's -1 edges first at 1 and the template's lost slack (M14,
M30); the ★ arm's try meeting the target passed over, as M24 (M3); and
the iter arm's edges relaxed from their first end only, as M4 (M23). Three more are distinct but
their arm had its three, or two, already: every edge tried in the naive
arm (M16), a path one short refused late in the rec arm (M21) and a
first pass at the target refused in the template (M28).

Two survive, and both are equivalent. The twice arm and the template
end by setting every -1 edge the second pass never reached to 2 * 10^9
(M11, M29 set it to 1). The graph is connected, so the second pass
reaches every edge and sets each -1 edge itself; the clean-up never
finds one, and changing what it writes changes nothing.

No edit was replaced.

## Verification

Every arm prints the same output as `weights.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.38 to 0.95 s under every lane (compile included where there is one),
the slowest the iter arm under `karac __mir-run`; the differential takes
0.78 to 2.0 s, the slowest under `karac __mir-run`.

## Benchmarks

The bench builds one graph of 150 nodes from 600 random pairs, 587 once
repeats and loops are dropped, one edge in six -1 and the rest weighing
1 to 1000; then makes 1000 passes, each asking with a random source, a
different destination and a target from 1 to 800, low enough that most
asks try many -1 edges before one reaches it. Every answer's edge count
and weights (0 for an empty answer) and the pass are folded into the
checksum. It uses the ★ arm's tries with Dijkstra in all five
languages; C builds its adjacency as one array per pass and its heap by
hand, Go uses `container/heap`, Rust `BinaryHeap` and Python `heapq`.
Every implementation prints `1000 passes over 587 edges: checksum
439924401`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
