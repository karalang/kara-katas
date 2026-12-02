# 2608. Shortest Cycle in a Graph

There is a bi-directional graph with `n` vertices, labelled from `0` to
`n - 1`. The edges are given by a 2D integer array `edges`, where
`edges[i] = [ui, vi]` is an edge between `ui` and `vi`. Every pair of
vertices is joined by at most one edge, and no vertex has an edge to
itself. Return the length of the shortest cycle in the graph, or `-1` if
there is none. A cycle is a path that starts and ends at the same vertex
and uses each edge in it only once.

```
n = 7, edges = [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]]  ->  3
n = 4, edges = [[0,1],[0,2]]                                ->  -1
```

**Constraints:** `2 <= n <= 1000`; `1 <= edges.length <= 1000`;
`0 <= ui, vi < n`; `ui != vi`; no repeated edges.

## Approaches

| file | mechanism |
|---|---|
| `cycle.kara` ★ | a breadth-first search from every vertex: an edge from u to a vertex v already reached, other than the one u was reached from, closes a cycle of at most `dist[u] + dist[v] + 1` through the start, and from a vertex on the shortest cycle that bound is exact. O(n (n + m)) |
| `cycle_edges.kara` | one edge left out at a time: the shortest cycle through an edge (a, b) is the edge and the shortest path from a to b without it, so a breadth-first search from a, with that edge left out, stops when it reaches b. O(m (n + m)) |
| `cycle_naive.kara` | the edge-left-out reading with no adjacency lists and no queue: the distances from a are found by relaxing every other edge both ways, round after round, until a round changes nothing. O(m^2 d) for a diameter d |
| `cycle_rec.kara` | recursion: the search from each start is a recursion over the levels, each call taking one level's vertices with the vertex each came from, returning the shortest cycle closed there, or recursing on the next level. Depth: the number of levels |
| `cycle_iter.kara` | iterators: the edge-left-out reading again, each level grown with `flat_map` and `filter` over the edges that remain, and the best over all edges kept by `filter_map` and `min` |
| `cycle_solution.kara` | LeetCode's Rust template: `i32` and `Vec<Vec<i32>>` in, `use std::collections::VecDeque`, `usize` vertices with `usize::MAX` for no parent, `vec![vec![]; n]`, `for &v in &adj[u]` and `i32::MAX` for no cycle yet; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and four more
(a triangle, a square, a square with a diagonal, and a path with no
cycle), a ring of 200 vertices, then 2000 random graphs of 2 to 8
vertices with 1 to 2n distinct edges and 3 of 1000 vertices and 1000
edges, as a total of the answers and a checksum. `cycle.py` mirrors the
★ arm and its output is byte-identical. The mirror was checked against a
brute force that walks every simple cycle from its least vertex by a
depth-first search and keeps the shortest, on 4000 random graphs of 2 to
8 vertices with any number of edges, and the two agreed on all of them.

The ring was first 1000 vertices. There the naive arm needs about 500
rounds of relaxing for each edge it leaves out, since the distances
travel one edge a round against the order the edges are listed in, and
under `karac __mir-run` it ran past the MIR interpreter's budget of 40
billion steps (`step limit exceeded`, exit 3, after ten minutes; the
compiled lanes took 2.3 s). At 200 vertices it takes 24 s there.

## Check and fix

The ★ arm was first written with `Deque[i64]` and `Deque.new()` for the
queue. `check` reports both (E0100 and E0104: undefined name 'Deque', did
you mean 'VecDeque'?) and `karac fix` writes `VecDeque` in both places in
one call. `check` flagged none of the other four Kāra arms, and `karac
fix` finds nothing on them.

The template wrote `use std::collections::VecDeque;`, `Vec<Vec<i32>>`
and `Vec<Vec<usize>>`, `for e in &edges`, `i32::MAX`, `usize::MAX`,
`VecDeque::new()`, `for &v in &adj[u]`, `struct Solution;`, a
`Solution::` call, a `|&(u, v)|` closure and `vec![u as i32, v as i32]`.
`check` reports 13 errors and `karac fix` carries the arm in one call,
reporting 28 edits. The `use` goes, as `VecDeque` is in Kāra's prelude;
the generic brackets take Kāra's spelling; `n as usize` becomes `n as
i64` and the `usize`s with it, so `usize::MAX` becomes `i64.MAX`; the
`vec!`s become `Vec.filled(n, Vec.new())`, `Vec.filled(n, -1i32)` and an
array literal; `&edges` and `&adj[u]` become `ref` borrows; the `&`
leaves the patterns; the struct gets its braces and the `::` paths
become `.`. The `as i32` casts in the adapter stand. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: from every vertex, every walk that uses no edge twice, and
the shortest that comes back to where it began. It checks 400 random
graphs of 2 to 6 vertices with 1 to n + 3 distinct edges, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the vertices numbered from the other end: the same answer |
| P3 | the edges listed backwards, each with its ends swapped: the same answer |
| P4 | a second copy of the graph beside it: the same answer |
| P5 | every edge split by a new vertex: twice the answer |
| P6 | each arm agrees with at least three of the other five |

Building the copy and the split graphs, the harness first wrote
`edges.iter().chain(edges.iter().map(...))` and a `flat_map` whose
closure returns a two-element array. `check` reports both: the chain's
two halves yield `ref (i64, i64)` and `(i64, i64)`, and an array is a
collection, not an `Iterator` (Kāra's `flat_map` takes a closure that
returns an iterator). `karac fix` inserts `.cloned()` before the
`chain` and `.into_iter()` after the array in one call.

The differential prints `400 graphs, total 258: checksum 116202869,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python brute force. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: each cycle counted one longer | P1 161, P4 28, P5 133, P6 161 |
| M3 | ★: the search from vertex 0 only | P1 22, P2 38, P4 6, P5 3, P6 22 |
| M5 | ★: a cycle through every vertex dropped | P1 28, P4 28, P6 28 |
| M8 | edges: the cycle one short | P1 153, P3 10, P5 161, P6 153 |
| M10 | edges: the first edge only | P1 25, P3 35, P6 25 |
| M11 | edges: the search starting at distance 1 | P1 161, P5 161, P6 161 |
| M12 | naive: each edge relaxed one way | P1 16, P5 145, P6 16 |
| M13 | naive: one round of relaxing | P1 14, P5 82, P6 14 |
| M16 | naive: unreached taken as n - 1 | P1 267, P4 267, P5 137, P6 267 |
| M17 | rec: the edge back to the parent closing a cycle | P1 400, P5 400, P6 400 |
| M18 | rec: the search never stopping at a closed level | P1 161, P6 161 |
| M20 | rec: the longest closed in a level kept | P1 8, P5 8, P6 8 |
| M23 | iter: the last edge's cycle kept | P1 6, P3 12, P6 6 |
| M24 | iter: the longest cycle kept | P1 18, P6 18 |
| M26 | iter: the search stopped after two levels | P1 13, P5 148, P6 13 |
| M27 | solution: the start reached again | P1 94, P5 400, P6 94 |
| M31 | solution: no cycle answered 0 | P1 239, P6 239 |

P1 and P6 kill all seventeen, P5 ten, P4 four, P3 three and P2 one.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
The fourth ★ edit, each step counted as two (M6), fails in a way of its
own but would leave the ★ arm with four. Eleven fail with the same
counts as a kept edit, because the same slip fails alike in every arm:
a tree edge closing a cycle, the edge never left out, or the distances
measured from the far end of it, answers 1 or 2
everywhere (M1, M7, M14, M15, M22, as M17); a cycle counted one longer
or one short, every distance counted from 1, or the levels counted two
at a time, is off on every graph with a cycle (M19, M21, M25, M28, M29,
as M11); and the longest cycle kept in the edges arm fails as in the
iter arm (M9, as M24). The last two, each edge walked one way in the ★
and template arms (M4, M30), fail alike on the one graph where it
matters, so neither is kept.

Six edits were replaced before the final run. Five survived the first
one because they change nothing: the ★ arm's queue taken from the back
(it also agreed with the mirror on 3000 more graphs of up to 12
vertices in Python), the first edge never left out in the naive and
iter arms (every cycle has three edges or more, so the shortest one
also runs through another), and the last vertex or vertex 0 never a
start in the rec and template arms (a search from any vertex of the
shortest cycle finds it). The sixth, the iter arm's steps counted from
1, failed as M11. Their places went to M6, M16, M21, M23, M26 and M29.

## Verification

Every arm prints the same output as `cycle.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.37 to 1.1 s under the compiled lanes and AddressSanitizer, except the
iter and naive arms, which take 2.7 and 3.4 s under AddressSanitizer;
under `karac __mir-run` the ★, edges, rec and template arms take 0.8 to
4.3 s, the iter arm 11 s and the naive arm 24 s. The differential takes
0.56 to 0.94 s, and 1.8 s under `karac __mir-run`.

## Benchmarks

The bench builds a graph of 1000 vertices and 1000 distinct edges once
from its own generator, then makes 20 passes, each replacing 5 edges the
generator picks with new ones and asking for the shortest cycle, and
folds every answer plus the pass into the checksum. It uses the ★ arm's
search from every vertex in all five languages: `VecDeque` in Kāra and
Rust and `deque` in Python, a queue in an array in C (with the edges in
compressed adjacency arrays) and a reused slice in Go. Every
implementation prints `20 passes over 1000 vertices and 1000 edges:
checksum 396199331`, under both a `KARAC_AUTO_PAR=0` build and a default
one.

BENCHTAB
