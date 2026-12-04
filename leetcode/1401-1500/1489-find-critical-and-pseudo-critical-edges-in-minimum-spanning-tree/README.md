# 1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree

Given a weighted undirected connected graph with `n` vertices numbered from `0` to `n - 1`, and an array `edges` where `edges[i] = [ai, bi, weighti]` represents a bidirectional and weighted edge between nodes `ai` and `bi`. A minimum spanning tree (MST) is a subset of the graph's edges that connects all vertices without cycles and with the minimum possible total edge weight.

Find all the critical and pseudo-critical edges in the given graph's minimum spanning tree (MST). An MST edge whose deletion from the graph would cause the MST weight to increase is called a critical edge. On the other hand, a pseudo-critical edge is that which can appear in some MSTs but not all. Note that you can return the indices of the edges in any order.

```
n = 5, edges = [[0,1,1],[1,2,1],[2,3,2],[0,3,2],[0,4,3],[3,4,3],[1,4,6]]  ->  [[0,1],[2,3,4,5]]
n = 4, edges = [[0,1,1],[1,2,1],[2,3,1],[0,3,1]]                          ->  [[],[0,1,2,3]]
```

**Constraints:** `2 <= n <= 100`, `1 <= edges.length <= min(200, n * (n - 1) / 2)`, `edges[i].length == 3`, `0 <= ai < bi < n`, `1 <= weighti <= 1000`, and all pairs `(ai, bi)` are distinct.

The arms are `fn find_critical_and_pseudo_critical_edges(n: i32, edges: Vec[Vec[i32]]) -> Vec[Vec[i32]]`.

## Approaches

| file | mechanism |
|---|---|
| `find_critical_and_pseudo_critical_edges.kara` ★ | Kruskal's weight over the edges sorted once by weight, with a `struct Dsu`; then for each edge, Kruskal again without it (more weight, or no tree at all: critical) and again with it taken first (the same weight: in some tree, so pseudo-critical). O(E² α(n)) |
| `find_critical_and_pseudo_critical_edges_cycle.kara` | the cycle property, an edge at a time: an edge of weight w is in some lightest tree unless the edges lighter than w already join its ends, and in every one unless the other edges of weight w or less do. O(E² α(n)) |
| `find_critical_and_pseudo_critical_edges_bridges.kara` | the edges taken a weight at a time: the components the lighter edges made are the nodes of a multigraph whose edges are this weight's edges between two of them; a bridge there, found by Tarjan's low links in a `struct Bridges` that recurses through `mut ref self`, is critical, any other such edge pseudo-critical. O(E log E + E α(n)) |
| `find_critical_and_pseudo_critical_edges_prim.kara` | the ★ arm's two tests, each tree grown by Prim's algorithm over an adjacency matrix: an edge left out is taken off the matrix, and an edge taken first starts the tree with both its ends. O(E n²) |
| `find_critical_and_pseudo_critical_edges_solution.kara` | a Rust solution as LeetCode's Rust users write it (a nested `fn find(p: &mut Vec<usize>, x: usize)`, a closure `\|skip: Option<usize>, pick: Option<usize>\| -> i32`, `i32::MAX` for no tree), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Any order is right, so the harness sorts each list. Every arm prints the same 11 lines: LeetCode's two examples; six edges, one edge, a tree, a triangle of equal weights, a heavy edge closing a cycle, a light one closing it, and two routes of equal weight between two nodes (`[[0], []]`, `[[0, 1, 2], []]`, `[[], [0, 1, 2]]`, `[[0, 1], []]`, `[[2], [0, 1]]`, `[[], [0, 1, 2, 3]]`); the constraints' most, 100 nodes and 200 edges with weights from 1 to 1000, and again from 1 to 3 so the weights tie (`200 edges to 1000: 99 critical, 0 pseudo-critical, checksum 902808916`, `200 edges to 3: 70 critical, 57 pseudo-critical, checksum 714984138`); and 2000 random graphs of 2 to 8 nodes, weights from 1 to 4 (`2000 random graphs: 6873 critical, 2212 pseudo-critical, checksum 839566796`). `find_critical_and_pseudo_critical_edges.py` mirrors the ★ arm, and its output is byte-identical. The harness's `Set` of joined pairs is only looked up, never walked, so no output depends on its order. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, cycle and Prim arms check clean as first written. The bridges arm was first written with three `for &e in across.iter()`, and `karac fix` dropped each `&`. The Rust solution takes one round of 53 fixes by `karac fix`'s count, and its diff is: `struct Solution;` to `struct Solution {}`, the nested `fn find` lifted out to the top level as `fn find(p: mut ref Vec[i64], x: i64) -> i64` with its call `find(mut p, px)`, each `Vec<..>` to `Vec[..]` and each `usize` to `i64`, `|&i| edges[i][2]` to `|i| edges[i][2]`, the closure's `Option<usize>` parameters to `Option[i64]` and its `-> i32` deleted, since a closure does not declare its return type, each `find(&mut parent, a)` to `find(mut parent, a)`, `for &i in &idx` to `for i in ref idx`, `i32::MAX` to `i32.MAX`, `vec![]` to `Vec.new()`, `vec![critical, pseudo]` to `[critical, pseudo]` and `Solution::` to `Solution.`. The round also writes `let mut weight: i32 = 0;`. Before kara 0d3a4a330b, check refused `if count == n - 1 { weight } else { i32.MAX }` as a mismatch of `i64` and `i32` with no edit: with the return type gone, `let mut weight = 0; weight += edges[k][2]` keeps `weight` an `i64`, as design.md §8 Literals says, though the same `weight` passed to an `i32` parameter is offered `weight: i32` (B-2026-12-04-50). Now check names `weight` and offers that annotation, and `karac fix` writes it in the same round. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: every set of n - 1 edges that joins all the nodes is a spanning tree, the lightest are the minimum ones, an edge in all of them is critical, and one in some but not all pseudo-critical. LeetCode's examples, the edges, and 1992 random graphs of 2 to 6 nodes, weights from 1 to 3, so the weights tie. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | two lists, of edges in range, none twice and none in both |
| P3 | the edges listed in reverse order give the same edges, renumbered |
| P4 | every weight one more keeps the same answer |
| P5 | a new node hung off node 0 adds its edge to the critical ones and changes nothing else |
| P6 | the ★ arm's answer |

All 60,000 checks pass on every arm: `2000 cases: checksum 20992333, 60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, trying every set of n - 1 edges with `itertools.combinations`, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: every edge not critical counted pseudo-critical | P1 758, P6 3032 |
| M2 | ★: the forest's part count never falls, so no tree spans | P1 1973, P5 2000, P6 7892 |
| M3 | cycle: an edge as light as this one counted as lighter | P1 666, P6 666 |
| M4 | cycle: edges one heavier counted as just as light | P1 859, P6 859 |
| M5 | bridges: an edge on a cycle through its upper end counted a bridge | P1 666, P3 666, P6 666 |
| M6 | bridges: the edge walked in by not skipped, so none is a bridge | P1 1966, P5 2000, P6 1966 |
| M7 | prim: a node's distance taken from the newest node only | P1 1338, P5 2000, P6 1338 |
| M8 | prim: an edge taken first adds no weight | P1 666, P6 666 |
| M9 | solution: the edge taken first skipped, not the one left out | P1 1966, P5 2000, P6 1966 |
| M10 | solution: a forest that spans nothing still counts as a tree | P1 1363, P5 2000, P6 1363 |

## Benchmarks

The bench draws one graph of 100 nodes and 200 edges, a random tree and then edges between pairs not yet joined, weights from 1 to 50; then makes 2000 passes, each giving one edge a new weight and answering with the ★ arm, the edge and its weight chosen from the checksum so far. Kāra and Rust sort the edge order with their library sorts, Go with `sort.SliceStable` and C with `qsort`, ties broken by index; the harness's set of joined pairs is a `Set` in Kāra, a `HashSet` in Rust, a map in Go and a bit matrix in C, and is only used to draw the graph. Every implementation prints `2000 passes over 200 edges: checksum 935323405`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 1.01 s against Rust's 1.07 s (1.15 s with overflow checks on), C's 0.85 s and Go's 2.00 s; Python takes 58.4 s.
