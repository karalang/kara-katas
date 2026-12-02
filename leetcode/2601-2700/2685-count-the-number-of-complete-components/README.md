# 2685. Count the Number of Complete Components

You are given an integer `n`, the number of vertices of an undirected
graph numbered from `0` to `n - 1`, and a 2D integer array `edges` where
`edges[i] = [a, b]` means there is an undirected edge between `a` and
`b`. Return the number of complete connected components of the graph. A
connected component is a subgraph in which there is a path between any
two of its vertices and no vertex of it shares an edge with a vertex
outside it; it is complete if there is an edge between every pair of
its vertices.

```
n = 6, edges = [[0,1],[0,2],[1,2],[3,4]]        ->  3
n = 6, edges = [[0,1],[0,2],[1,2],[3,4],[3,5]]  ->  1
```

**Constraints:** `1 <= n <= 50`; `0 <= edges.length <= n * (n - 1) / 2`;
`edges[i].length == 2`; `0 <= a, b <= n - 1`; `a != b`; there are no
repeated edges.

## Approaches

| file | mechanism |
|---|---|
| `components.kara` ★ | union-find joins the ends of every edge; each root counts its component's vertices and edges, and a component of k vertices is complete when it holds all k (k - 1) / 2 edges, as no edge repeats. O((n + e) a(n)) |
| `components_bfs.kara` | breadth-first search over adjacency lists gathers each component; it is complete when every vertex in it has degree one less than its size. O(n + e) |
| `components_naive.kara` | every vertex labelled with itself and every edge's ends given the smaller label, over and over until nothing changes; then each label's vertices checked pair by pair against an adjacency matrix. O(n e + n^2) |
| `components_rec.kara` | recursion: a depth-first search returns the vertices it reaches and the sum of their degrees, the component complete when that sum is k (k - 1). Depth: n |
| `components_iter.kara` | iterators: each vertex's closed neighbourhood, itself and its neighbours, `sort`ed; a complete component is one whose members all have the same one, counted at its smallest vertex when `all` of that vertex's neighbourhood share it, `filter`ed and `count`ed |
| `components_solution.kara` | LeetCode's Rust template: `i32` and `Vec<Vec<i32>>` in, `i32` out, adjacency lists from `vec![vec![]; n]` with `as usize` casts, a `vec![s]` stack per component, and the component complete when its edge ends sum to k (k - 1); carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (a path, a whole graph of four, one edge among five vertices, and
two triangles joined by an edge), then 2000 random graphs of 1 to 8
vertices and 3 of 60, as the total of the answers and a checksum. The
vertices are put in up to n / 2 + 1 groups, a pair in one group linked
eight times in ten and a pair across groups once in 4n, so that both
complete and incomplete components turn up. `components.py` mirrors the
★ arm and its output is byte-identical. The mirror was checked against
components found by closure and checked pair by pair, on 4000 random
graphs of 1 to 7 vertices, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote three `Vec<..>` types, three `vec!` macros, `as usize`
three times, `for e in &edges`, `let (mut nodes, mut ends) = (0, 0)`,
`for &u in &adj[v]`, `!seen[u]`, `struct Solution;`, a `|&x|` closure
and a `Solution::` call. `check` reports 12 errors and `karac fix`
carries the arm in one call, reporting 28 edits. `vec![vec![]; n]`
becomes `Vec.filled(n, Vec.new())`, `vec![false; n]` becomes
`Vec.filled(n, false)` and `vec![s]` the list `[s]`; `usize` becomes
`i64`, in the casts and the adjacency lists' type; the `&` borrows
become `ref`, and the `&u` pattern loses its `&`; `mut` moves before
the whole tuple pattern, `let mut (nodes, ends)`; `!` becomes `not`; the
generic brackets, the struct, the closure's `&` and the `::` path take
Kāra's spelling; and the adapter's `as i64` goes, as the `i32` result
widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of vertices is tried, and one is a complete
connected component when it is not empty, every pair in it shares an
edge, and no edge leaves it. It checks 400 random graphs of 1 to 6
vertices drawn as in the harness, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the vertices numbered backwards: the same answer |
| P3 | the edges listed backwards, each with its ends swapped: the same answer |
| P4 | a vertex with no edge added: the answer plus 1 |
| P5 | two copies of the graph side by side: twice the answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 graphs, total 500: checksum 213394005,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
same reading applied in Python. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: a lone vertex not a component | P1 211, P4 400, P6 211 |
| M5 | ★: too few edges enough | P1 156, P6 156 |
| M6 | ★: vertex 0 never counted | P1 271, P2 26, P5 271, P6 271 |
| M7 | bfs: edges kept at their first end only | P1 171, P2 309, P3 310, P6 171 |
| M10 | bfs: one full vertex enough | P1 120, P6 120 |
| M11 | bfs: the last vertex never a start | P1 125, P2 62, P4 275, P5 125, P6 125 |
| M12 | naive: one pass of the labels | P1 8, P2 101, P3 91, P6 8 |
| M14 | naive: each vertex needing an edge to itself | P1 304, P4 400, P6 304 |
| M15 | naive: the vertices not labels counted | P1 330, P4 400, P6 330 |
| M19 | rec: the degrees halved | P1 184, P6 184 |
| M20 | rec: only larger neighbours visited | P1 2, P2 5, P6 2 |
| M21 | rec: edges kept at their first end only | P1 177, P2 309, P3 310, P6 177 |
| M23 | iter: one member alike enough | P1 156, P2 80, P6 156 |
| M25 | iter: edges kept at their first end only | P1 156, P3 80, P6 156 |
| M26 | iter: sizes compared, not members | P1 5, P2 7, P6 5 |
| M28 | solution: each vertex counted as an end of its own | P1 318, P4 400, P6 318 |
| M31 | solution: vertex 0 never a start | P1 127, P2 62, P5 127, P6 127 |

P1 and P6 kill all seventeen, P2 nine, P4 five, P3 four and P5 three.
Numbering the vertices backwards catches the slips that favour one end
of the numbering or one end of an edge; listing the edges backwards
with their ends swapped catches those that read an edge one way only;
a lone vertex catches the slips about components of one; and two copies
side by side catch the ones that miss a single vertex of the whole
graph, which a copy does not repeat.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
every one failing with the same counts as another edit. Nine miss every
complete component of two vertices or more and fail on the 171 graphs
that hold one (M3, M9, M13, M16, M17, M18, M22, M24, M29); three take
every component as complete (M8, M30, as M5); and three more fail as a
kept edit does: the ★ arm never joining (M1, as M25), each edge counted
twice (M2, as M19), and each vertex counted twice in the template (M27,
as M14).

## Verification

Every arm prints the same output as `components.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 0.46 s under every lane (compile included where there is one);
the differential takes 0.60 to 0.82 s.

## Benchmarks

The bench cuts 100000 vertices into groups of 1 to 5, every pair inside
a group a possible edge, nine in ten of them present, once from its own
generator; then it makes 60 passes, each flipping 2000 possible edges
the generator picks, listing the present ones as the edge list and
counting the complete components, and folds every answer plus the pass
into the checksum. It uses the ★ arm's union-find in all five
languages; the Rust and Go versions build the edge list as a list of
two-element lists, as the Kāra one does, and the C one as a flat array
of pairs. Every implementation prints `60 passes over 100000 vertices in
133094 possible edges: checksum 690276575`, under both a
`KARAC_AUTO_PAR=0` build and a default one. Measured by hand while a
compiler test run held the other cores, the default build took about
0.9 s, with 1.8 s of user time, against 0.3 s for the `KARAC_AUTO_PAR=0`
build, three runs each; whether the busy cores account for it was not
looked into.

BENCHTAB
