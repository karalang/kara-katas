# 3553. Minimum Weighted Subgraph With the Required Paths II

You are given an undirected weighted
tree of `n` nodes with edges
`edges[i] = [u, v, w]`, and queries
`queries[i] = [src1, src2, dest]`.
For each query, return the minimum
total weight of a subgraph that
contains a path from `src1` to
`dest` and a path from `src2` to
`dest` -- in a tree, the union of
those two paths, which is also the
smallest subtree connecting all
three terminals.

```
edges = [[0,1,2],[1,2,3],[1,3,5],
         [1,4,4],[2,5,6]]
queries = [[2,3,4],[0,2,5]] -> [12, 11]
edges = [[1,0,8],[0,2,7]]
queries = [[0,1,2]] -> [15]
```

In the first example, query
`[2,3,4]` needs the paths `2-1-3`
(weight 8) and `4-1-3` (weight 9);
their union is the edges `2-1`,
`1-3`, `1-4` with total
`3 + 5 + 4 = 12`, the shared edge
`1-3` counted once. Query `[0,2,5]`
needs `0-1-2` and `5-2`, total
`2 + 3 + 6 = 11`. In the second
example both paths share the edge
`0-2`, so the answer is the whole
tree, `8 + 7 = 15`.

**Constraints:** `n, queries <=
10^5`, `1 <= w <= 10^5`. Each arm is
`fn minimum_weight(edges: ref
Vec[Vec[i64]], queries: ref
Vec[Vec[i64]]) -> Vec[i64]` (the
solution arm as
`Solution.minimum_weight`; the brute
arm as `minimum_weight_brute`),
keeping LeetCode's own method name
(`minimumWeight`) for the question.
The node count is `edges.len() + 1`,
so no separate `n` is passed.
Answers reach `(n-1) * 10^5`, past
`i32`, so everything is `i64`. The
arms also handle the degenerate lone
node (no edges, answer 0 per query)
as a generality.

## Approaches

The required subtree is the union of
the three pairwise terminal paths,
and each of its edges lies on
exactly two of them: removing such
an edge separates one terminal from
the other two, so the edge is on the
two paths starting at that terminal
and not on the third. Hence the
answer is `(d(a,b) + d(b,c) +
d(a,c)) / 2` for tree distances `d`,
which the star arm evaluates with
binary-lifting LCA. The differential
validates this against an
edge-removal component test (an edge
is in the subtree exactly when
removing it splits the terminals),
on 1000 random small trees and an
exhaustive sweep of every ordered
terminal triple on three fixed trees
(P14).

| file | mechanism |
|---|---|
| `minimum_weight.kara` ★ | one stack walk from node 0 records depth and root distance; a binary-lifting table `up[k][v]` (17 levels cover `n <= 10^5`) answers each LCA in O(log n), `d(x,y) = dist[x] + dist[y] - 2*dist[lca]`, answer half the sum of the three pairwise distances; O((n+q) log n) time, O(n log n) space |
| `minimum_weight_solution.kara` | the Solution template's arm: parent/depth/edge-weight from one stack walk, then per query climb from `src1` and from `src2` toward `dest` (always climbing the deeper of the two ends, which meets exactly at their LCA), marking path edges on the child node; the answer is the marked union's weight, shared stretch counted once; no distance formula, O(n) per query |
| `minimum_weight_brute.kara` | the statement literally: per query a fresh stack walk from `dest` records each node's parent toward `dest`, both sources are walked up those parents collecting the touched edge set, and the answer is that set's total weight; no shared rooting, no LCA, O(q*n) |
| `differential.kara` | the three arms against an independent oracle (edge-removal component test: sum the edges whose removal splits the three terminals), thirteen more properties, and an exhaustive sweep of all ordered terminal triples on three fixed trees |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found:
`Vec.filled(levels, Vec.filled(n, 0))`
builds the lifting table and nested
assignment `up[k][v] = up[k-1][up[k-1][v]]`
writes through both indexings;
adjacency as `Vec[Vec[(i64, i64)]]`
with `adj[e[0]].push((e[1], e[2]))`
and tuple destructuring of popped
stack frames work as in sibling tree
katas; a `Vec` of `(edges, queries)`
tuple pairs carries the harness
cases; and indexing a call result,
`a0_minimum_weight(edges, [[b, c, a]])[0]`,
reads a single-query answer inline.
One ownership diagnostic was hit and
fixed in the differential, not
worked around silently: moving
`queries[i]` (a `Vec[i64]`) out of
the collection into a one-query
literal is rejected with
`error[E0515]: cannot move a
non-Copy value out of a collection
element`, so the single-query calls
rebuild the triple as `[[a, b, c]]`
from the already-read terminals.

All three arms print the same 3
lines: the two examples above plus a
lone node at itself (0), one edge of
weight 7 with queries `[0,1,0]`,
`[1,1,1]`, `[0,0,1]` (7, 0, 7), a
chain `0-1-2-3-4` with weights
1,2,3,4 queried `[0,4,2]` (10),
`[1,3,2]` (5), `[0,1,4]` (10),
`[2,2,2]` (0), a star centered at 0
with leaf weights 5,6,7,8 queried
`[1,2,3]` (18), `[1,1,2]` (11),
`[0,3,4]` (15), a chain of two
100000 edges queried `[0,2,1]`
(200000), and the first example's
tree with terminals permuted
`[4,3,2]` (12), in order:
`12 11 15 0 7 0 7 10 5 10 0 18 11 15
200000 12`; a big case folding every
triple `a < b < c` (4495 queries) on
the 31-node binary tree where node
`i` hangs off `i/2` with weight
`i+1` (`big case: checksum
465924147`); and 1000 random cases
from the LCG (seed `3553`: `n` in
1..12 drawn first, then a recursive
tree -- node `i` attaches to a drawn
earlier node, weight 1..20 -- then
1..8 queries of three drawn
terminals) (`1000 random cases:
checksum 372642904`). Every answer
folds as `check = (check * 131 + got
+ 1) % 1000000007`.
`minimum_weight.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: for each edge, a stack walk
from one endpoint that never crosses
that edge finds one side of the cut,
and the edge's weight is summed
exactly when the three terminals
split across the two sides. No LCA
or distance formula (the star arm),
no parent climbing (the Solution
arm), no path tracing from `dest`
(the brute arm). A Floyd-Warshall
matrix supplies pairwise distances
for P8/P9 only. 1000 random cases
from the LCG (seed `3553`, the same
generation as the harness), plus
every ordered terminal triple, with
repetitions, on the first example's
tree, a 5-chain and a 5-star, each
checked against the oracle on all
three arms.

| | property |
|---|---|
| P1 | the three arms equal the edge-removal oracle |
| P2 | the answer lies between 0 and the total tree weight |
| P3 | rotating the terminals changes nothing |
| P4 | a duplicated terminal collapses to the pair path: `[a,a,c]` and `[a,c,c]` agree |
| P5 | tripling every weight triples the answer |
| P6 | the two examples, on every arm |
| P7 | bumping the first edge's weight by 5 raises the answer by 0 or by 5 |
| P8 | twice the answer is the sum of the three pairwise Floyd distances |
| P9 | the answer is at least each pairwise distance |
| P10 | a query at one node three times answers 0 |
| P11 | the generated case is in the constraint domain: `n` in 1..12, `n-1` edges, weights 1..20, terminals in range, 1..8 queries |
| P12 | the arms agree with each other |
| P13 | flipping every edge's endpoints changes nothing |
| P14 | every ordered terminal triple on three fixed trees, all arms against the oracle |

All 64,189 checks pass: `1000 cases:
checksum 372642904, 64189 checks
over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 40
recursive trees of `n = 10000` nodes
with 10000 queries each, generated
in the loop from the LCG (seed
`3553`): node `i` attaches to a
drawn earlier node with a drawn
weight (`1 + draw % 100000`), then
each query draws three terminals;
generation is inside the timed
region for every implementation.
Every implementation prints `40
cases: checksum 755582042`; that
sink was verified on the Kara bench
program run under the MIR
interpreter and compiled
(`karac build --release`,
`KARAC_AUTO_PAR=0`), the Rust mirror
(plain and overflow-checks), the C
mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. The Go mirror
is untested here, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.9-4.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 693 ms, Rust 798 ms (888 ms overflow-checks), C 993 ms, Python 13168 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
