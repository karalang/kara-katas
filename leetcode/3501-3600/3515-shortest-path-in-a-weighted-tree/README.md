# 3515. Shortest Path in a Weighted Tree

You are given an integer `n` and an
undirected, weighted tree rooted at node
`1` with `n` nodes numbered from `1` to
`n`, represented by a 2D array `edges` of
length `n - 1`, where
`edges[i] = [ui, vi, wi]` is an undirected
edge between `ui` and `vi` with weight
`wi`.

You are also given a 2D integer array
`queries` of length `q`, where each query
is either:

- `[1, u, v, w']` -- update the weight of
  the edge between `u` and `v` to `w'`,
  where `(u, v)` is guaranteed to be an
  edge in `edges`;
- `[2, x]` -- compute the shortest path
  distance from the root node `1` to `x`.

Return an array `answer` holding, for each
query of the second kind in order, the
distance from node `1` to `x` at that
point.

```
n = 2, edges = [[1,2,7]],
queries = [[2,2],[1,1,2,4],[2,2]]
  -> [7,4]
n = 3, edges = [[1,2,2],[1,3,4]],
queries = [[2,1],[2,3],[1,1,3,7],[2,2],
           [2,3]]
  -> [0,4,2,7]
n = 4, edges = [[1,2,2],[2,3,1],[3,4,5]],
queries = [[2,4],[2,3],[1,2,3,3],[2,2],
           [2,3]]
  -> [8,3,2,5]
```

**Constraints:** `1 <= n <= 10^5`;
`edges.length == n - 1`;
`edges[i] == [ui, vi, wi]`;
`1 <= ui, vi <= n`; `1 <= wi <= 10^4`; the
input is generated such that `edges`
represents a valid tree;
`1 <= queries.length == q <= 10^5`; each
query has length `2` or `4`, as above;
`1 <= u, v, x <= n`; `(u, v)` is always an
edge from `edges`; `1 <= w' <= 10^4`. A
root distance is at most
`(10^5 - 1) * 10^4`, under `10^9`, so
`i64` is ample. Each arm is
`fn tree_queries(n: i64, edges: ref
Vec[Vec[i64]], queries: ref Vec[Vec[i64]])
-> Vec[i64]` (the solution arm as
`Solution.tree_queries`; the brute arm as
`tree_queries_brute`), keeping LeetCode's
own method name (`treeQueries`) for the
question. The arms also handle the
out-of-constraint `n == 0`, returning an
empty answer.

## Approaches

In a tree there is one path between any
two nodes, so the "shortest" path from the
root to `x` is the root-to-`x` path, and
the only difficulty is that edge weights
change between queries. Root the tree at
`1`: an edge joins a parent to a child,
and changing its weight moves the root
distance of exactly the child's subtree,
all by the same delta. The star arm banks
on that subtree observation; the solution
arm instead decomposes root paths into
chain segments and sums current weights
along them; the brute arm uses neither
observation.

| file | mechanism |
|---|---|
| `tree_queries.kara` ★ | one iterative DFS records each node's initial root distance and Euler-tour interval `[tin, tout]` (a subtree is contiguous there); a Fenwick tree holds accumulated update deltas as range add over the child's interval / point query at `tin[x]`, answering `dist[x]` plus the point value; O((n + q) log n) time, O(n) space |
| `tree_queries_solution.kara` | the Solution template's arm: heavy-light decomposition stores each edge's current weight at its deeper endpoint's chain position in a Fenwick tree; an update is a point update there, a query walks `x` up chain by chain to the root summing each segment; no subtree intervals, no accumulated deltas; O((n + q) log^2 n) time, O(n) space |
| `tree_queries_brute.kara` | the statement literally: a mutable copy of the edge list, updates found by scanning it (either endpoint order), and each distance query recomputed from scratch by `n` rounds of relaxing every edge in both directions; no rooting, no parent pointers, no tour, no decomposition; O(q n^2) time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (root the tree with a plain stack, keep the current weight of the edge to each parent, answer by walking the node up to the root summing those weights -- no Euler tour, no Fenwick tree, no decomposition, no relaxation), thirteen more properties |

Idiomatic probing notes. Two natural
spellings were rejected, both in the
harness/oracle rather than the arms, and
both fixed exactly as the compiler
directed. First, binding an edge row out
of the edge list, `let e = edges[next_random(mut seed) % (n - 1)];`,
is rejected with
``error[E_INDEX_MOVE_NON_COPY]: cannot move
`edges[...]` out of an index: it evaluates
to a `ref Vec[i64]`, and `Vec[i64]` is not
`Copy` ``, with the suggested fix to borrow
it -- so the generator writes
`let e = ref edges[...];`. Second, the
Rust-style mutable pattern binding
`let (parent, mut edge_w, _depth) = rooted(n, edges);`
in the oracle is rejected with
``error[E0001]: `mut edge_w` inside a
pattern is Rust syntax -- in Kāra `mut`
goes before the whole pattern, `let mut
<pattern> = ..`, and makes every binding
mutable`` -- so the oracle writes
`let mut (parent, edge_w, _depth) = ...`.
Everything else probed worked exactly as
written: adjacency as
`Vec[Vec[(i64, i64)]]` built by
`Vec.filled(n + 1, Vec.new())` with
`adj[u].push((v, w))` mutating one inner
list only, the two-phase DFS stack
`Vec[(i64, i64, i64, bool)]` with
`stack.pop().unwrap()` destructured into
`(u, p, d, exit)` and tuple fields read as
`e.0` / `e.1`, the Fenwick lowbit spelled
`i & -i`, whole-`Vec` equality for the
differential answer comparisons, nested
assignment `current[i][2] = q[3]` into the
cloned edge list, tuple returns from the
case generator and the oracle's `rooted`
helper, and empty edge/query literals
(`tree_queries(1, [], [[2, 1]])`) inferred
from the parameter types. No silent
workaround is hidden anywhere.

All three arms print the same 3 lines: the
three examples above plus a single node
queried at the root; a reversed edge
updated in reversed order; a five-node
chain with two updates; a star with an
off-centre update; no-op and
endpoint-flipped updates on a three-node
chain; an update off the queried path;
updates only, then a query; a
maximum-weight edge dropped to `1`; and a
balanced seven-node tree with an update
near the root, in order, answers flattened
(`7 4 0 4 2 7 8 3 2 5 0 5 9 0 10 17 3 100
116 3 1 4 1 40 3 11 11 6 5 6 6 100 20 0
10000 1 4 5 7 8 13 14 7`); a big case,
`n = 120`, `q = 200`, a random recursive
tree and queries with weights in
`1..=10000` from the LCG (seed 1234567),
which answers `big case: checksum
654502592`; and 1000 random cases from the
LCG (seed 3515: `n` in `1..=12` drawn
first, then `q` in `1..=20`, then the tree
and queries with weights in `1..=20`)
(`1000 random cases: checksum 220428151`).
The random generation is identical in
every arm, the mirror and the differential:
node `i` attaches to a uniform earlier
node, and each query is drawn half as an
update of a uniform edge (endpoints flipped
on a coin draw) and half as a distance
query for a uniform node, with `n == 1`
always querying the root. Small `n` in
both lines keeps the brute arm's per-query
relaxation feasible on the identical
generation. The checksums fold in each
answer element in order as
`check = (check * 131 + got % 1000000007)
% 1000000007`. `tree_queries.py` mirrors
the ★ arm (Euler tour plus Fenwick range
add / point query) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms (renamed `a0_tree_queries`,
`Solution1.tree_queries` and
`a2_tree_queries`) and an independent
oracle: root the tree with a plain stack,
keep the current weight of the edge to
each node's parent, and answer a distance
query by walking the node up to the root
summing those weights -- no Euler tour, no
Fenwick tree, no heavy-light decomposition
and no relaxation. 1000 random cases from
the LCG (seed 3515, the same generation as
the harness: `n` in `1..=12`, `q` in
`1..=20`, weights in `1..=20`).

| | property |
|---|---|
| P1 | the three arms equal the parent-walk oracle |
| P2 | shape: one answer per type-2 query, each in `0..=(n - 1) * 20` |
| P3 | swapping the endpoints of every edge and every update leaves the answers unchanged |
| P4 | reversing the edge list leaves the answers unchanged |
| P5 | tripling every weight (edges and updates) triples every answer |
| P6 | adding 5 to every weight adds `5 * depth[x]` to the answer for `x` |
| P7 | appending a root query appends `0` |
| P8 | prepending a root query prepends `0` |
| P9 | an update-then-restore pair at the front (first edge to 999 and back, endpoints flipped) leaves the answers unchanged; with no edge, a root query prepends `0` |
| P10 | appending a distance query for every node still matches the oracle, tail included |
| P11 | known by hand: one node answers `[0]`; example 1 answers `[7, 4]` |
| P12 | the same distance query twice at the end answers the same value twice, after the original answers |
| P13 | sequential processing: the answers for a prefix of the queries are a prefix of the answers |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases:
checksum 220428151, 19000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer element as in the
harness.

## Benchmarks

The bench runs the ★ arm on 30 random
cases of `n = 10000`, `q = 10000` from the
LCG (seed 3515): a random recursive tree
with weights in `1..=10000`, then queries
drawn half as updates of a uniform edge
(endpoints flipped on a coin draw) and
half as distance queries, folding every
answer into the checksum. Every
implementation prints `30 random cases:
checksum 171854588`; that sink was verified
identical across the Kara, Rust, C and
Python mirrors, and `bench.sh` checks the
compiled Kara sink against the mirrors
before timing. Generation is inside the
timed region for every implementation; per
case it draws about 40000 values (two per
edge, two to four per query) against the
tour over 10000 nodes and roughly 10000
Fenwick operations of about 14 steps each,
so generation and the arm are comparable
shares. The Go mirror is written but
untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 84 ms, Rust 89 ms (91 ms overflow-checks), C 35 ms, Python 1.92 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
