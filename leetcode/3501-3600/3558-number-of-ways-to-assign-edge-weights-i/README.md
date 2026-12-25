# 3558. Number of Ways to Assign Edge Weights I

You are given an undirected tree with
`n` nodes labelled `1..n`, rooted at
node `1`, as a list of edges `edges`
where `edges[i] = [u, v]` says nodes
`u` and `v` are connected. Pick a node
`x` at the maximum depth from the root
(if several, any one). Assign each
edge on the path from the root to `x`
a weight of `1` or `2`, and count the
assignments whose weights sum to an
odd number. Return the count modulo
`1000000007`. Edges off that path are
not assigned.

```
edges = [[1, 2]] -> 1
edges = [[1, 2], [1, 3], [3, 4], [3, 5]] -> 2
```

In the first example the deepest node
is `2` at depth `1`, and only weight
`1` gives an odd sum. In the second,
nodes `4` and `5` are deepest at depth
`2`, and of the four assignments on a
two-edge path, `(1, 2)` and `(2, 1)`
sum to `3`, so the answer is `2`.

**Constraints:** `2 <= n <= 100000`,
`edges.length == n - 1`, and the edges
form a tree. Each arm is `fn
assign_edge_weights(edges: ref
Vec[Vec[i64]]) -> i64` (the solution
arm as `Solution.assign_edge_weights`;
the brute arm as
`assign_edge_weights_brute`), keeping
LeetCode's own method name
(`assignEdgeWeights`) for the
question.

## Approaches

Only the depth `d` of a deepest node
matters. There are `2^d` assignments
of weights `1`/`2` to the `d` path
edges, and flipping the first edge's
weight between `1` and `2` toggles the
parity of the sum, pairing odd-sum
assignments with even-sum ones; so for
`d >= 1` exactly half, `2^(d-1)`, have
odd sum. The whole problem is
therefore finding `d` from the root
and computing that power modulo
`1000000007` -- the arms differ in how
they walk the tree (breadth-first
levels, a depth-first stack, a parent-
recording queue) and how they count
(binary exponentiation, repeated
doubling, literal mask enumeration),
so the differential can check them
against a parity-DP oracle that shares
none of those mechanisms. The traps
are rooting at `1` rather than at an
endpoint of the first edge, counting
depth in edges rather than nodes (a
single edge already gives `2^0 = 1`),
and the brute arm's exponential cost,
which caps the harness depth at `16`
even though the other arms handle the
full `n <= 100000` (a chain there has
depth `99999`, and the differential
checks that case on the two fast arms
alone).

| file | mechanism |
|---|---|
| `assign_edge_weights.kara` ★ | adjacency list via `Vec.filled(n + 1, [])` with `adj[e[0]].push(e[1])` both ways, breadth-first walk level by level (frontier vectors swapped each level) from the root, deepest level `d`, answer `2^(d-1)` by binary exponentiation |
| `assign_edge_weights_solution.kara` | the Solution template's arm: adjacency built by pushing one empty neighbour list per node, iterative depth-first walk on parallel node/parent/depth stacks tracking the maximum depth, answer built by repeated doubling |
| `assign_edge_weights_brute.kara` | the statement literally: a queue walk records parents and depths, a deepest node is picked and its root path reconstructed through the parents, then all `2^d` weight assignments are enumerated by mask and those with odd sum counted; deliberately exponential, so the harness keeps `d <= 16` |
| `differential.kara` | the three arms against an independent oracle (single-stack parent/depth walk, then an even/odd parity DP over the `d` path edges), fifteen more properties, an exhaustive sweep of every parent sequence for `n <= 7`, and deep-chain checks on the two fast arms |

Idiomatic probing notes. Probed and
working as written: nested
`Vec[Vec[i64]]` adjacency with
`adj[e[0]].push(e[1])` where `e` is an
iterated `ref Vec[i64]`; `Vec.filled(n
+ 1, [])` giving independent inner
vectors (pushing into `adj[1]` leaves
`adj[2]` empty); nested literals such
as `[[1, 2], [1, 3]]` and a
`Vec[Vec[Vec[i64]]]` case list;
`Vec.swap(i, j)` on both `Vec[i64]`
and `Vec[Vec[i64]]` (used to shuffle
labels and edge order);
`stack.pop().unwrap_or(0)`; tuple
returns such as `(d, deepest, count)`
with `.0`/`.1`/`.2` access in the
oracle; and mask bit tests `(mask >>
i) & 1`. One gap was found exactly as
probed: swapping nested edges by hand
through a temporary, `let tmp =
edges[0];`, fails with
`error[E_INDEX_MOVE_NON_COPY]: cannot
move \`edges[0]\` out of an index: it
evaluates to a \`ref Vec[i64]\`, and
\`Vec[i64]\` is not \`Copy\``, and the
diagnostic itself suggests the `swap`
method the harness uses instead. No
workaround was needed anywhere else.

All three arms print the same 3 lines:
the two examples above plus a root
with two leaves (`1`), chains of 3, 4
and 5 nodes (`2 4 8`), a 5-node star
centred at the root (`1`) and at node
2 (`2`), complete binary trees of 7
and 15 nodes (`2 4`), a 17-node chain
(depth 16, `32768`), 17-node stars
centred at 1 and at 2 (`1 2`), and
complete binary trees of 31 and 63
nodes (`8 16`), in order: `1 2 1 2 4 8
1 2 2 4 32768 1 2 8 16`; a big case of
chains, root-centred and
node-2-centred stars and complete
binary trees at every size 2..17,
caterpillars with spines of 2..9
nodes, two chains hanging from the
root with lengths 1..8 in each
combination, and chains with the edge
order reversed and endpoints flipped,
folding every answer (`big case:
checksum 725965581`); and 1000 random
trees from the LCG (seed `3558`: `n`
uniform in 2..60, each node attached
to a uniform earlier node, labels 2..n
shuffled so the root keeps label 1,
endpoints flipped on a coin toss, edge
order shuffled; the deepest tree this
seed produces has depth 12, so the
brute arm enumerates at most 4096
assignments per random case) (`1000
random cases: checksum 656215419`).
Every checksum folds as `check =
(check * 131 + got + 1) % 1000000007`.
`assign_edge_weights.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a single-stack walk records
parents and depths, the greatest depth
`d` is taken, and assignments are
counted by an even/odd parity DP over
the `d` path edges (weight `1` flips
the parity, weight `2` keeps it). No
breadth-first levels or binary
exponentiation (the star arm), no
depth-first parallel stacks or
repeated doubling (the Solution arm),
no mask enumeration (the brute arm).
1000 random trees from the LCG (seed
`3558`, the same generation as the
harness), plus an exhaustive sweep of
every parent sequence for `n <= 7`
(873 trees) and the structured harness
cases, each checked against the oracle
on all three arms, and two deep chains
checked on the star and Solution arms
alone.

| | property |
|---|---|
| P1 | the three arms equal the parity-DP oracle |
| P2 | the answer is a residue modulo 1000000007 |
| P3 | the closed form: the answer is 2^(d-1) modulo 1000000007 |
| P4 | the depth is between 1 and n - 1, at most 16 (brute feasibility), with at least one deepest node |
| P5 | the parity DP's even and odd counts are equal and sum to 2^d modulo 1000000007 |
| P6 | the two examples, on every arm |
| P7 | reversing the edge order changes nothing |
| P8 | flipping every edge's endpoints changes nothing |
| P9 | relabelling the non-root nodes (swapping labels 2 and n) changes nothing |
| P10 | adding a leaf child to the root changes nothing |
| P11 | adding a leaf below a deepest node doubles the answer modulo 1000000007 |
| P12 | the answer is odd exactly at depth 1 |
| P13 | each generated case is in the constraint domain: labels in 1..n, no self-loops, every node reachable from the root |
| P14 | the arms agree with each other |
| P15 | every parent sequence for n <= 7, plus the structured cases, all arms against the oracle |
| P16 | deep chains on the star and Solution arms: 32 nodes (2^30 mod 1000000007 = 73741817) and 100000 nodes (2^99998 mod 1000000007 = 151930880) |

All 25,668 checks pass: `1000 cases:
checksum 656215419, 25668 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness, and matches the harness
random checksum.

## Benchmarks

The bench runs the ★ arm on 20 trees
of 20000 nodes generated in the loop
from the LCG (seed `3558`), each node
`i > 1` attached to a uniform earlier
node, so generation (399980 edges) and
the adjacency/BFS walk are both inside
the timed region for every
implementation. Every implementation
prints `20 cases: checksum 94993963`;
that sink was verified on the Kara arm
(`__mir-run`), the Rust mirror (`rustc
-O`), the C mirror (`clang -O3`) and
the Python mirror, and `bench.sh`
checks the compiled Kara sink against
the Rust, C and Go mirrors before
timing.

BENCHTAB

Measured by hand under the build lock (load about 1.7-2.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 56 ms, Rust 58 ms (59 ms overflow-checks), C 27 ms, Python 437 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
