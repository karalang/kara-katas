# 3559. Number of Ways to Assign
Edge Weights II

You are given an undirected tree
with `n` nodes numbered from 1 to
`n`, rooted at node 1, as a list of
edges, and a list of queries
`[u, v]`. For each query, consider
the path from `u` to `v` and count
the assignments of weights 1 and 2
to its edges whose total weight is
odd, modulo `10^9 + 7`. Return the
counts in query order.

```
edges = [[1, 2]], queries = [[1, 1], [1, 2]] -> [0, 1]
edges = [[1, 2], [1, 3], [3, 4], [3, 5]],
queries = [[1, 4], [3, 4], [2, 5]] -> [2, 1, 4]
```

In the first example the path from
1 to 1 has no edges, so the only
assignment sums to 0 and the count
is 0; the path from 1 to 2 has one
edge, and only weight 1 makes the
total odd. In the second, the paths
have lengths 2, 1 and 3, giving
2, 1 and 4.

**Constraints:** `2 <= n <= 10^5`
(the arms also accept the lone-node
tree with no edges), `edges.length
== n - 1`, `1 <= queries.length <=
10^5`, nodes numbered `1..n`. Each
arm is `fn assign_edge_weights(edges:
ref Vec[Vec[i64]], queries: ref
Vec[Vec[i64]]) -> Vec[i64]` (the
solution arm as
`Solution.assign_edge_weights`; the
brute arm as
`assign_edge_weights_brute`),
keeping LeetCode's own method name
(`assignEdgeWeights`) for the
question.

## Approaches

On a path of `d >= 1` edges there
are `2^d` assignments, and flipping
the first edge's weight (1 to 2 or
2 to 1) toggles the parity of the
total, pairing odd assignments with
even ones; so exactly half, `2^(d -
1)`, have odd sum, and the answer
for a query is determined by the
distance `d` alone (with `d = 0`
giving the single empty assignment,
sum 0, count 0). The arms differ in
how the distance -- or the count
itself -- is obtained: binary
lifting with a precomputed power
table, climbing parents with binary
exponentiation per query, and
breadth-first path reconstruction
with literal enumeration of every
assignment, so the differential can
check them against a parity-DP
oracle that shares none of those
mechanisms. The one real trap is
scale: the brute arm enumerates
`2^d` assignments, so the harness
keeps every query distance at most
14 even though the other arms handle
`n = 10^5` easily.

| file | mechanism |
|---|---|
| `assign_edge_weights.kara` ★ | one stack walk from node 1 records depth and binary-lifting ancestors `up[k][v]` (17 levels cover `n <= 10^5`); each query's LCA gives the distance `depth[u] + depth[v] - 2 * depth[lca]`, and the answer is read from a precomputed table of powers of two (`0` at distance 0) |
| `assign_edge_weights_solution.kara` | the Solution template's arm: parent and depth from one stack walk, then each query climbs by hand -- deeper node up to the other's depth, then both together to the LCA -- counting edges walked, and `2^(d - 1) mod 1000000007` is computed per query by binary exponentiation; `O(depth)` per query, quadratic on a chain |
| `assign_edge_weights_brute.kara` | the statement literally: per query, BFS from `u` records parents, the path to `v` is reconstructed by walking parents back, and every one of the `2^d` assignments is enumerated by mask (bit set = weight 2, clear = weight 1) and counted when the weights sum odd; no parity shortcut, deliberately the slowest |
| `differential.kara` | the three arms against an independent oracle (BFS from each query source, then a parity DP walked along the parent chain from `v` to `u`: `(even, odd)` maps to `(even + odd, even + odd)` per edge, never using the `2^(d - 1)` shortcut), fourteen more properties, and an exhaustive sweep of every labeled tree on at most 6 nodes via Pruefer sequences |

Idiomatic probing notes. Probed and
working as written:
`Vec.filled(n + 1, Vec.new())` for
adjacency lists indexed by the
1-based node numbers (index 0
unused); a `Vec[i64]` used as a
stack with `pop().unwrap()`;
`VecDeque[i64]` with `VecDeque.new()`,
`push_back`, `pop_front().unwrap()`
and `len` for the brute arm's and
oracle's BFS queues; bit tests
`(mask >> i) % 2` and `1 << dist`
for the brute enumeration; tuple
returns `(Vec[i64], Vec[i64])` and
`(i64, i64, i64)` from the oracle
helpers; and `x.pow(10)` exists on
`i64` (unused: it neither reduces
modulo `1000000007` nor is needed
given the power table). One gap was
found exactly as probed: a `Vec` has
no `pop_front`, so using it as a
queue that way fails with
`error[E0236]: no method 'pop_front'
on type 'Vec': 'pop_front' is a
'VecDeque' method; on a 'Vec' write
'remove(0)' (which returns the
element, not an 'Option'), which
moves every element, or use a
'VecDeque'` -- the brute arm and
oracle use `VecDeque` as the
diagnostic suggests.

All three arms print the same 3
lines: the two examples above plus a
lone node queried at itself (0), a
chain 1-2-3-4-5 queried at `[1, 5]`
(distance 4, 8), `[1, 3]` (2),
`[5, 2]` (distance 3, 4) and
`[3, 3]` (0), a star centered at 1
with leaves 2..5 queried at
`[2, 3]`, `[2, 5]` (2 each) and
`[1, 4]` (1), a chain of 15 nodes
queried at `[1, 15]` (distance 14,
8192), `[1, 8]` (distance 7, 64) and
`[15, 1]` (8192), and the second
example's tree with every query
reversed (2, 1, 4 again), in order:
`0 1 2 1 4 0 8 2 4 0 2 2 1 8192 64
8192 2 1 4`; a big case of the
binary tree on 31 nodes queried at
every pair `a <= b`, the chain of 15
nodes queried at every pair
`a <= b`, and the star centered at 1
with leaves 2..51 queried at every
leaf pair, folding every answer
(`big case: checksum 866287341`); and
1000 random cases from the LCG (seed
`3559`: `n` in 1..12, a recursive
tree, 1..8 queries) (`1000 random
cases: checksum 190493270`). Every
checksum folds as `check = (check *
131 + got + 1) % 1000000007`.
`assign_edge_weights.py` mirrors the
★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a breadth-first search from
the query source `u`, then a parity
DP walked along the parent chain
from `v` back to `u`, carrying
`(even, odd)` assignment counts
where each new edge maps the pair to
`(even + odd, even + odd)` modulo
`1000000007` (weight 1 flips parity,
weight 2 keeps it); the odd count is
the answer. No binary lifting or
power table (the star arm), no
parent climbing or binary
exponentiation (the Solution arm),
no enumeration of assignments (the
brute arm), and the DP never uses
the `2^(d - 1)` shortcut. 1000
random cases from the LCG (seed
`3559`, the same generation as the
harness), plus an exhaustive sweep
of every labeled tree on at most 6
nodes (1442 trees via Pruefer
sequences) queried at every ordered
pair, and the structured harness
cases, each checked against the
oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the parity-DP oracle |
| P2 | the answer is in `[0, 1000000007)` |
| P3 | the answer is 0 exactly when `u == v` |
| P4 | the answer is 1 exactly when `u` and `v` are adjacent (distances here are at most 11, far from the order of 2 modulo `1000000007`) |
| P5 | symmetry: reversed queries give the same answers |
| P6 | every self query `[v, v]` answers 0 |
| P7 | every edge query answers 1 |
| P8 | doubling along the path: shortening a path of length at least 2 by one edge halves the count |
| P9 | the oracle distance is symmetric |
| P10 | triangle relation via the root: `dist(u, v) <= depth[u] + depth[v]` with matching parity |
| P11 | bipartition parity: odd distance exactly when the depths differ in parity |
| P12 | the oracle distance is 0 exactly when `u == v` |
| P13 | the two examples, on every arm |
| P14 | the arms agree with each other |
| P15 | every labeled tree on at most 6 nodes at every ordered pair, plus the structured cases, all arms against the oracle |

All 213,626 checks pass: `1000
cases: checksum 190493270, 213626
checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 10
recursive trees of `n = 20000` nodes
with 20000 queries each, generated
in the loop from the LCG (seed
`3559`): node `i` attaches to a
drawn earlier node, then each query
draws two nodes. Generation is
inside the timed region for every
implementation: 400000 draws per
run. Every implementation prints
`10 cases: checksum 896893462`; that
sink was verified on the Kara bench
program run under the MIR
interpreter, the Rust mirror
(`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror,
and `bench.sh` checks the compiled
Kara sink against the Rust, C and Go
mirrors before timing. The Go mirror
is untested here, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.7-2.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 103 ms, Rust 75 ms (108 ms overflow-checks), C 110 ms, Python 1175 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
