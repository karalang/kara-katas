# 3108. Minimum Cost Walk in Weighted Graph

There is an undirected weighted graph with `n` vertices labeled from 0
to `n - 1`, given as `edges[i] = [u_i, v_i, w_i]`: an edge between
`u_i` and `v_i` of weight `w_i`.

A walk is a sequence of vertices and edges that starts and ends at a
vertex, each edge joining the vertex before it to the vertex after it.
A walk may visit the same edge or vertex more than once. The cost of a
walk from `u` to `v` is the bitwise AND of the weights of its edges.

You are given a 2D array `query`, `query[i] = [s_i, t_i]`. For each
query, find the minimum cost of a walk from `s_i` to `t_i`; if there is
no such walk, the answer is -1. Return the array `answer`, `answer[i]`
the minimum cost for query `i`.

```
n = 5, edges = [[0,1,7],[1,3,7],[1,2,1]], query = [[0,3],[3,4]]          ->  [1,-1]
n = 3, edges = [[0,2,7],[0,1,15],[1,2,6],[1,2,1]], query = [[1,2]]       ->  [0]
```

**Constraints:** `2 <= n <= 10^5`; `0 <= edges.length <= 10^5`;
`0 <= u_i, v_i <= n - 1`; `u_i != v_i`; `0 <= w_i <= 10^5`; `1 <=
query.length <= 10^5`; `0 <= s_i, t_i <= n - 1`; `s_i != t_i`.

## Approaches

AND only clears bits, and a walk may go back over any edge, so the
cheapest walk between two vertices of one component takes in every
edge of that component: the answer is the AND of all of them, the
same for every pair in the component, and -1 across components.

| file | mechanism |
|---|---|
| `walk.kara` ★ | union-find with path halving; each root keeps the AND of its component's edges, ANDed together when two roots join. O((n + m + q) α(n)) |
| `walk_bfs.kara` | components by breadth-first search over adjacency lists with a `VecDeque`, every edge met while a component spreads ANDed into its cost. O(n + m + q) |
| `walk_dfs.kara` | the same by recursive depth-first search, each vertex marked with its component's number on the way down. O(n + m + q) |
| `walk_labels.kara` | label propagation: rounds over the edges give both ends the smaller label until a round changes nothing, then each component's AND kept in a `Map` from label to cost. O(D (n + m)), D the rounds |
| `walk_solution.kara` | a Rust solution as LeetCode's Rust users write it: a recursive `find` nested inside the method, the ANDs in `vec![-1i32; n]`, the queries answered by a `map` closure; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 20000
vertices with 15000 random edges of weights below 2^20 and 20000
queries; then 5000 random graphs of 2 to 12 vertices and 0 to 15 edges
of weights below 64, 5 queries each, the answers summed and a checksum.
The random edges are drawn with both ends independent, so some are
loops, outside the constraints; a walk may take a loop like any other
edge, and every arm and the mirror count its weight. `walk.py` mirrors
the ★ arm, and its output is byte-identical.

```
[1, -1] [0]
20000 nodes: answer sum -9483, checksum 219309677
5000 random graphs: answer sum 18748, checksum 515014006
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a walk is any sequence of edges, so every (vertex, AND
so far) state a walk from `s` can reach is searched breadth first,
starting from each edge out of `s`, and the cheapest AND standing at
`t` is kept; -1 when no state reaches `t`. It draws 2000 random graphs
of 2 to 7 vertices and 0 to 10 edges (no loops) with weights 0 to 15,
each with 4 queries of two different vertices and one spare edge, all
before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every query turned around: the same answers |
| P3 | the first edge given twice: the same answers |
| P4 | the spare edge added: no connected answer rises |
| P5 | an answer is -1 exactly when no path joins the two vertices |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 graphs, answer sum 2791: checksum
737893730, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same graphs, the same state
search over a `set`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 first ran the label rounds only once, so an
edge's end could keep a label no other node's map entry carries, and the
cost lookup stopped with 'key not found' under both backends; it was
replaced by the one listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the joined AND written to the old root | P1 870, P3 722, P4 52, P5 416, P6 870 |
| M2 | ★: the edge's own weight left out | P1 1619, P5 1619, P6 1619 |
| M3 | bfs: only the edges that reach a new node counted | P1 570, P4 43, P6 570 |
| M4 | bfs: every edge one way only | P1 776, P4 18, P5 758, P6 776 |
| M5 | dfs: the last weight kept, not the AND | P1 1343, P3 935, P4 504, P6 1343 |
| M6 | dfs: a node's later edges skipped once one neighbour is entered | P1 529, P4 4, P5 474, P6 529 |
| M7 | labels: each edge's weight written over the component's cost | P1 1347, P3 1383, P4 751, P6 1347 |
| M8 | labels: a component's AND started from 0, not all bits | P1 374, P6 374 |
| M9 | solution: the old root's AND lost | P1 275, P3 201, P4 87, P6 275 |
| M10 | solution: the roots joined the other way | P1 869, P3 724, P4 39, P5 422, P6 869 |

## Benchmarks

The bench runs the ★ arm on 10 graphs of 100000 vertices, each with
60000 random edges whose weights are all 30 low bits but one, and
200000 queries of two different vertices, all built first, in all five
languages, every answer folded into the checksum. Every implementation
prints `10 graphs of 100000 nodes, 60000 edges, 200000 queries:
checksum 580627363`.

BENCHTAB

## Verification

All five arms print the same output as `walk.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 54 fixes; a second run found nothing left. The nested
`fn find` was moved above `impl Solution` (E0001 names it: a nested
`fn` captures nothing, so it means the same at the top level), and
`struct Solution {}` was added. `&mut Vec<usize>` became `mut ref
Vec[i64]` and the `usize` casts became `i64`, `find(&mut p, ..)`
became `find(mut p, ..)`, `vec![-1i32; n]` became `Vec.filled(n,
-1i32)`, `for e in &edges` became `for e in ref edges`, and in the glue
`&Vec<..>` became `ref Vec[..]`, `|&x|` became `|x|` and `Solution::`
became `Solution.`.
