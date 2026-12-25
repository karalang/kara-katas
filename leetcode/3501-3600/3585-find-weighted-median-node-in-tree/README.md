# 3585. Find Weighted Median Node in Tree

You are given a weighted tree with `n` nodes
labelled `0..n-1`, `edges[i] = [u, v, w]`, and
queries `queries[i] = [u, v]`. For each query,
walk the unique path from `u` to `v` and return
the first node `x` on that path whose distance
from `u` is at least half the total path
length: `2 * dist(u, x) >= dist(u, v)`.

```
n = 2, edges = [[0,1,7]],
  queries = [[1,0],[0,1]] -> [0,1]
n = 3, edges = [[0,1,2],[2,0,4]],
  queries = [[0,1],[2,0],[1,2]] -> [1,0,2]
n = 5, edges = [[0,1,2],[0,2,5],[1,3,1],
  [2,4,3]], queries = [[3,4],[1,2]] -> [2,2]
```

In the first example the single edge has length
`7`, so from either end the start node is at
distance `0 < 7/2` and the far end is the first
node reaching half. In the second, `0 -> 1` has
length `2` and `1` is at distance `2`; `2 -> 0`
has length `4` and `0` is at distance `4`; and
`1 -> 2` goes `1 - 0 - 2` with lengths `2 + 4`,
so `0` at distance `2` is still short of half
(`3`) and the answer is `2` itself. In the
third, `3 -> 4` goes `3 - 1 - 0 - 2 - 4` with
lengths `1 + 2 + 5 + 3 = 11`; the distances from
`3` are `0, 1, 3, 8, 11`, and `2` at distance
`8` is the first at least `11/2`. And `1 -> 2`
goes `1 - 0 - 2` with lengths `2 + 5 = 7`, so
`0` at distance `2` is short of `7/2` and `2`
answers again.

**Constraints:** `1 <= n <= 10^5`, at most
`10^5` queries, and `1 <= w <= 10^9`, so a path
can be `10^14` long and distances need `i64`
(even doubled, `2 * 10^14` is far inside `i64`).
Each arm is `fn weighted_median(n: i64, edges:
ref Vec[Vec[i64]], queries: ref Vec[Vec[i64]])
-> Vec[i64]` (the solution arm as
`Solution.weighted_median`; the brute arm as
`weighted_median_brute`). A self-query `u == v`
has total `0`, and the first node `u` already
satisfies `dist(u, u) = 0 >= 0`, so every arm
answers `u`; the star arm returns it at once,
the Solution arm's search starts at `t = 0`, and
the brute arm's one-node path qualifies
immediately.

## Approaches

Root the tree at `0`. For a query `(u, v)` with
lowest common ancestor `w`, the path climbs
from `u` to `w` and then descends to `v`, and
the answer is the first node at distance at
least `need = (total + 1) / 2` from `u` (the
integer form of `2 * dist >= total`). The star
arm preprocesses binary lifting and jumps
greedily by distance: if `need` is reached on
the climb, it lifts from `u` while the landing
node is still strictly short of `need` and
answers that node's parent, the step that first
reaches or crosses halfway; otherwise it lifts
from `v` while the landing node still reaches
`need`, stopping at the highest such node on
the descent. The Solution arm instead gets its
LCA from an Euler tour plus a sparse-table RMQ
and binary-searches the number of edges walked
from `u`, recomputing each candidate's distance
from `u` through an LCA -- the halfway node is
located by the search, not by greedy climbing.
The brute arm reconstructs each query's path
literally and walks it.

| file | mechanism |
|---|---|
| `weighted_median.kara` ★ | binary lifting (17 levels cover depth `10^5`): depth, root distance, and `up[v][k]` ancestors from one iterative DFS; per query, greedy distance lifting -- from `u` while still short of `need`, answer the next parent, or from `v` while still reaching `need` on the descent; `O((n + q) log n)` time |
| `weighted_median_solution.kara` | the Solution template's arm: Euler tour (explicit frames, since a chain nests `10^5` deep) plus sparse-table RMQ for LCA, then binary search over edges walked from `u`, each candidate node found by ancestor jumps and its distance from `u` recomputed through an LCA; no greedy distance lifting; `O((n + q) log n)` time |
| `weighted_median_brute.kara` | the statement literally: per query, DFS from `u` recording parents and incoming weights, reconstruct the path back from `v`, walk it from `u` accumulating distance until a node first reaches half the total; no rooting, no LCA; `O(n)` per query, small inputs only |
| `differential.kara` | the three arms against an independent oracle (distances from `u` and from `v` by plain search; `x` is on the path exactly when `dist(u,x) + dist(x,v) == dist(u,v)`, and the oracle takes the closest such `x` to `u` reaching half the total; no rooting, no LCA, no path reconstruction), eighteen properties in all, and an exhaustive sweep of every parent-choice tree on 5 nodes plus the structured harness cases |

Idiomatic probing notes. Adjacency as
`Vec[Vec[(i64, i64)]]` with
`Vec.filled(n, [])` works, and the filled rows
do not alias (pushing into row `0` left the
other rows empty); likewise the lifting table
`Vec.filled(n, Vec.filled(17, -1))` has
independent rows (writing `up[0][0]` left the
other rows at `-1`). The DFS stack pops
idiomatically with `while let Some(cur) =
stack.pop()`, tuples destructure in iteration
(`for (nb, w) in adj[0].iter()` prints the
pair), `1 << 17` is `131072`, and a harness
case list of `(i64, Vec[Vec[i64]],
Vec[Vec[i64]])` tuples works as written. One
natural spelling does not: binding a row of the
`ref` edge list with `let e = edges[i];` fails
with `error[E_INDEX_MOVE_NON_COPY]: cannot move
'edges[i]' out of an index: it evaluates to a
'ref Vec[i64]', and 'Vec[i64]' is not 'Copy'.
Borrow it ('ref edges[i]'), take an independent
copy ('edges[i].clone()'), or exchange two
elements with 'swap'` -- the suggested
`let e = ref edges[i];` is what the arms use.
That is the ownership rule working as designed,
with an exact, actionable diagnostic, not a
gap; no silent workarounds were needed and
there is no ledger candidate from this kata.

All three arms print the same 3 lines. The first
line is the answers of the three examples above
(`0 1`, `1 0 2`, `2 2`) plus extras, flattened
across cases, in order: a single node queried
against itself; a unit chain of four in both
directions, a length-2 query, and a self-query;
two edges of `5` meeting exactly at the halfway
node; a star whose long arm crosses the halfway
point in one step; two edges at the `10^9`
weight ceiling; a long first edge that swallows
the halfway point from one side and not the
other; two edges of `3` meeting exactly in the
middle; the third example's tree with ancestor,
descendant and self queries; an odd total whose
halfway point falls inside an edge; and a
balanced tree where the answer is the root from
one side and off-root from the other: `0 1 1 0
2 2 2 0 2 1 1 1 1 1 0 0 1 1 1 1 0 1 1 2 0 1 3
3 2 1 2 0 0`; a big case folding every ordered
pair query on a chain of 90 nodes with weights
cycling `1..7` (8100 answers) (`big case:
checksum 324502794`); and 1000 random cases from
the LCG (seed `3585`: `n` uniform in `1..12`,
each node attached to a uniform earlier node
with weight uniform in `1..9`, `1..8` queries
with uniform endpoints, self-queries included)
(`1000 random cases: checksum 94831013`). Every
checksum folds each answer as `check = (check *
131 + (got + 1) % 1000000007) % 1000000007`.
`weighted_median.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it computes
distances from `u` and from `v` by plain search
and uses the characterisation that `x` lies on
the `u`-`v` path exactly when `dist(u, x) +
dist(x, v) == dist(u, v)`, choosing among those
nodes the one closest to `u` that reaches half
the total -- no rooting, no LCA, no path
reconstruction, no binary search. Cases are
1000 random cases from the LCG (seed `3585`, the
same generation as the harness), plus an
exhaustive sweep of every parent-choice tree on
5 nodes, the structured harness cases,
closed-form chains and stars, and ceiling cases,
each checked on all three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answers agree with the oracle |
| P2 | the Solution arm's answers agree with the oracle |
| P3 | the brute arm's answers agree with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `[0,1]`, `[1,0,2]` and `[2,2]`, on the star arm |
| P6 | bounds and membership: every answer is a node in `0..n` lying on the query path (`dist(u,a) + dist(a,v) == dist(u,v)`) |
| P7 | reach and minimality: `2 * dist(u,a) >= total`, and the previous path node (if any) is still short of half |
| P8 | self-queries answer the node itself, since total `0` is already reached at `u` |
| P9 | scaling every weight by `3` preserves every answer |
| P10 | reversing the edge list and swapping every endpoint preserves every answer |
| P11 | relabelling `x` to `n - 1 - x` maps answers the same way |
| P12 | closed forms: a unit chain of `n` nodes answers `n / 2` from the left end and its mirror from the right; a star with one long arm answers the centre between the short leaves, and the long leaf from a short leaf once the arm outweighs the short edge |
| P13 | no arm mutates the caller's `edges` or `queries` |
| P14 | each generated case is in the valid domain: `n` in `1..12`, `n - 1` edges of weight `1..9`, `1..8` queries with endpoints in range |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every parent-choice tree on 5 nodes (24 trees, fixed weights `1, 3, 2, 5` by node) with every ordered query pair, plus the structured cases, all arms against the oracle |
| P17 | one node answers itself, and two nodes answer the far end in each direction and themselves on self-queries |
| P18 | at the `10^9` weight ceiling, two edges answer the middle node both ways and three edges answer the second node from the left and its mirror from the right; an exact halfway node is answered, not skipped |

All 19,445 checks pass: `1000 cases: checksum
94831013, 19445 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 5 cases of `n =
20000` nodes with `20000` queries each,
generated in the loop from the LCG (seed `3585`,
continuing across cases): node `i > 0` attaches
to a uniform earlier node with weight uniform in
`1..1000000` (a random recursive tree, expected
depth `O(log n)`), and query endpoints are
uniform. Generation is inside the timed region
for every implementation. The sink folds every
answer as `check = (check * 131 + (got + 1) %
1000000007) % 1000000007`. Every implementation
prints `5 cases: checksum 518129270`; that sink
was verified on the compiled Kara bench binary
(`karac build --release`, `KARAC_AUTO_PAR=0`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 4.1-4.7, sibling work on the same VM, so
medians are soft), one warmup then medians of 5
whole-process runs (Python 3): Kara 73 ms, Rust
51 ms (51 ms overflow-checks), C 34 ms, Python
1108 ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
