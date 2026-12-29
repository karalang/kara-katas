# 3620. Network Recovery Pathways

You are given a directed acyclic graph
of `n` nodes numbered from 0 to `n - 1`,
represented by a 2D array `edges` where
`edges[i] = [u_i, v_i, cost_i]`
indicates a one-way communication from
node `u_i` to node `v_i` with a recovery
cost of `cost_i`. Some nodes may be
offline: `online[i] = true` means node
`i` is online, and nodes 0 and `n - 1`
are always online. A path from 0 to `n -
1` is valid if all intermediate nodes on
the path are online and the total
recovery cost of all edges on the path
does not exceed `k`. For each valid
path, define its score as the minimum
edge-cost along that path. Return the
maximum path score among all valid
paths, or -1 if no valid path exists.

```
([[0,1,5],[1,3,10],[0,2,3],[2,3,4]],
 [true,true,true,true], 10) = 3
([[0,1,7],[1,4,5],[0,2,6],[2,3,6],
  [3,4,2],[2,4,6]],
 [true,true,true,false,true], 12) = 6
```

In the first example the route `0 -> 1
-> 3` totals 15, over the budget `k =
10`, while `0 -> 2 -> 3` totals 7 with
cheapest edge `min(3, 4) = 3`, the only
valid route. In the second, node 3 is
offline, ruling out `0 -> 2 -> 3 -> 4`;
`0 -> 1 -> 4` totals 12 with cheapest
edge 5 and `0 -> 2 -> 4` totals 12 with
cheapest edge 6, so the answer is 6.

**Constraints:** `n == online.length`,
`2 <= n <= 5 * 10^4`, `0 <= m ==
edges.length <= min(10^5, n * (n - 1) /
2)`, `edges[i] = [u_i, v_i, cost_i]`, `0
<= u_i, v_i < n`, `u_i != v_i`, `0 <=
cost_i <= 10^9`, `0 <= k <= 5 * 10^13`,
`online[0]` and `online[n - 1]` are both
`true`, and the graph is a directed
acyclic graph. Each arm is `fn
network_recovery(edges: ref
Vec[Vec[i64]], online: ref Vec[bool], k:
i64) -> i64` (LeetCode's template names
it `findMaxPathScore`; the solution arm
as `Solution.network_recovery`, the
brute arm as `network_recovery_brute`).
Degenerate inputs outside the
constraints -- fewer than 2 nodes, an
offline endpoint, `k < 0`, an edge row
that is not `[u, v, cost]` with `u != v`
in range and `cost >= 0`, or a directed
cycle -- answer -1 in every arm.

## Approaches

The score of a path is its cheapest
edge, so the answer is always some
edge's cost, and the whole problem is
the tension between the two quantities:
a route with a high cheapest edge tends
to cost more in total. The star arm
separates them. For a threshold `x`,
keep only edges with `cost >= x`;
feasibility -- whether the cheapest 0 to
`n - 1` total through online
intermediates is at most `k` -- is
monotone in `x`, since a larger `x` only
removes edges. So the distinct costs are
sorted and binary-searched for the
largest feasible `x`. The graph is a
DAG, so each feasibility check is a
single relaxation pass in topological
order, no heap: the topological order of
the usable graph (edges touching an
offline intermediate dropped) is
computed once by Kahn's algorithm and
reused for every threshold, and
distances are capped at `k` because a
partial total already over budget can
never come back. The Solution arm
carries both quantities at once instead:
a label at a node is a `(bottleneck,
total)` pair of some path from 0, labels
are popped from a hand-rolled binary
heap by bottleneck descending (then
total ascending), and each node keeps
its Pareto frontier of nondominated
labels -- a label dominated at its node
(another label with bottleneck at least
as large and total at most as large) is
dropped, since every extension of it is
matched or beaten. Expanding a label can
only lower its bottleneck and raise its
total, so pops have nonincreasing
bottleneck and the first label popped at
`n - 1` is the answer. The brute arm is
the literal definition: depth-first
enumeration of every simple path out of
0, carrying the running total and
running minimum edge, recording the
minimum at `n - 1`, pruning only
prefixes already over budget. The
differential checks all three against an
independent oracle that keeps a Pareto
frontier at every node and relaxes all
edges round after round, Bellman-Ford
style -- no threshold search, no heap,
no enumeration.

| file | mechanism |
|---|---|
| `network_recovery.kara` ★ | binary search the sorted distinct edge costs for the largest threshold whose cheapest valid total is at most `k`; each feasibility check is one relaxation pass in a once-computed topological order of the usable graph, distances capped at `k`; `O((n + m) log m)` time, `O(n + m)` space |
| `network_recovery_solution.kara` | the Solution template's arm: label-setting search over `(bottleneck, total)` labels in a hand-rolled binary heap (bottleneck descending, total ascending), each node keeping its Pareto frontier of nondominated labels; first label popped at `n - 1` is the answer; frontier size is the worst-case cost |
| `network_recovery_brute.kara` | the literal definition: depth-first enumeration of every simple path from 0, carrying running total and running minimum edge, pruning only over-budget prefixes; exponential worst case |
| `differential.kara` | the three arms against an independent oracle (Pareto frontiers at every node, all edges relaxed round after round until stable -- no threshold search, no heap, no enumeration), twenty-two properties in all, plus the structured harness cases, the 100 constructed big DAGs, an exhaustive 4-node sweep, a 2000-node chain, and a dense 60-node DAG (star, Solution and oracle only) |

Idiomatic probing notes. `Vec[Vec[i64]]`
edge rows with `e[0]`/`e[1]`/`e[2]`,
`Vec[bool]` online flags, `Vec[Vec[(i64,
i64)]]` adjacency built by pushing empty
`Vec`s, `Vec.filled(n, 0)`,
`costs.sort()` then `costs.dedup()`,
`i64` `.min`/`.max`,
`stack.pop().unwrap()`, a `Vec[(i64,
i64, i64)]` heap with manual sift-
up/sift-down and tuple field access,
`front[node] = kept` frontier
reassignment, recursion threading `mut
ref Vec[bool]` and `mut ref i64`,
`edges[i].clone()` and `edges.clone()`,
and `(Vec[Vec[i64]], Vec[bool], i64)`
harness tuples iterated by reference
were all probed with `karac check` and
runs and work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the two
examples above (3, 6) plus extras, in
order: a direct edge exactly at budget
and one over, no edges, a zero-cost
direct edge at `k = 0`, a zero-cost
first edge dragging the score to 0, an
offline intermediate with no bypass and
with a direct bypass, the
bottleneck/budget tradeoff (a score-100
route costing 200 against a score-1
route costing 2) at `k = 150` and `k =
200`, an equal-cost diamond, the
bottleneck on the second edge, an
unreachable target, parallel edges at `k
= 9` and `k = 6`, costs at the `10^9`
ceiling with `k` exactly their sum and
at the `5 * 10^13` ceiling, a decreasing
chain, a skip edge that wins at `k = 8`
and loses at `k = 7`, the degenerate
inputs (one node, an offline endpoint, a
short edge row, an out-of-range
endpoint, a self-loop, a negative cost,
a negative `k`, no nodes at all), edges
listed out of order, and a direct edge
losing to a dearer two-hop route: `3 6 7
-1 -1 0 0 -1 4 1 100 5 3 -1 9 6
1000000000 1000000000 3 8 2 -1 -1 -1 -1
-1 -1 -1 -1 5 10`; a big case folding
the answers of 100 constructed DAGs (`t`
in 0..100: `n = 3 + t % 10`,
intermediate `i` offline when `(i * 7 +
t) % 5 == 0`, edge `u -> v` present when
`(u * 13 + v * 29 + t * 7) % 3 == 0`
with cost `(u * 31 + v * 17 + t * 11) %
20`, `k = (t * 13) % 40`) (`big case:
checksum 123129124`); and 1000 random
cases from the LCG (seed `3620`: `n`
uniform in 2..8, each intermediate
offline with probability 1/4, each
forward pair an edge with probability
1/2 of cost uniform in 0..11, `k`
uniform in 0..24) (`1000 random cases:
checksum 571657865`). Every checksum
folds an answer as `check = (check * 131
+ ans) % 1000000007`, with the modulus
added back so a -1 answer folds to a
nonnegative residue.
`network_recovery.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it keeps a Pareto frontier of
`(bottleneck, total)` labels at every
node and relaxes all edges round after
round (at most `n` rounds, stopping when
a round changes nothing), dropping a
label only when another at the same node
has bottleneck at least as large and
total at most as large; the answer is
the largest bottleneck among the
target's labels, or -1 when it has none
-- no threshold binary search, no heap,
no path enumeration. Cases are 1000
random cases from the LCG (seed `3620`,
the same generation as the harness), the
100 constructed big DAGs, the structured
harness cases, an exhaustive sweep of
every 4-node DAG whose six forward pairs
are absent or cost 1 or 4 (729 graphs)
at every online pattern for the two
intermediates and `k` in `{0, 2, 5, 9}`,
a 2000-node chain at and just under its
exact total (all arms run it, the brute
arm recursing 2000 deep), and a dense
60-node DAG with every forward pair an
edge (star, Solution and oracle only,
since the brute arm would enumerate
exponentially many paths).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 3 and 6, on the star arm |
| P6 | the answer is -1 or between 0 and the largest edge cost |
| P7 | a larger budget (`k + 10`) never lowers the answer |
| P8 | bringing every node online never lowers the answer |
| P9 | scaling every cost and the budget by 3 scales the answer by 3 (or keeps -1) |
| P10 | reversing the edge order changes nothing |
| P11 | duplicating every edge changes nothing |
| P12 | adding a direct edge of cost 3 lifts the answer to at least 3 when it fits the budget, and changes nothing when it does not |
| P13 | an effectively unbounded budget (`k = 10^12`) never lowers the answer and stays within the cost bounds |
| P14 | each generated case is in the valid domain: `n` in 2..8, endpoints online, forward edges with costs in 0..11, `k` in 0..24 |
| P15 | the star arm is deterministic |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 100 constructed big DAGs, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every 4-node DAG with forward pairs absent or costing 1 or 4, every intermediate online pattern, every `k` in `{0, 2, 5, 9}`, all three arms against the oracle |
| P19 | a 2000-node chain: at `k` exactly its total the answer is its cheapest edge, one under it is -1, all arms against the oracle |
| P20 | a dense 60-node DAG at `k = 500`: star, Solution and oracle agree, answer between 1 and 50 |
| P21 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P22 | -1, 0 and positive answers all actually occur among the random cases |

All 49,404 checks pass: `1000 cases:
checksum 571657865, 49404 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 queries,
each a DAG of `n = 50000` nodes and `m =
100000` edges (both constraint ceilings)
generated in the loop from the LCG
seeded `3620` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across
queries. A draw is only 15 bits, so node
indices and costs use a wide draw, `draw
* 32768 + draw`. Per query: each
intermediate node is offline when `draw
% 10 == 0`; the chain edges `i -> i + 1`
for `i` in `0..n-2` with cost `wide %
10^9`; then random forward edges `u ->
v` (`u = wide % (n - 1)`, `v = u + 1 +
wide % (n - 1 - u)`, cost `wide % 10^9`)
until there are 100000 edges. The budget
is fixed at `k = 10^12`. Generation is
inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans) %
1000000007`, modulus added back for a -1
answer. Every implementation prints `20
cases: checksum 943736318`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`cc
-O2` and `clang -O3`) and the Python
mirror. The Kara bench binary was built
and measured by the coordinator; the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.6-1.8, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`) | 365 ms |
| Rust (`rustc -O`) | 305 ms |
| Rust overflow-checks | 308 ms |
| C (`clang -O3`) | 503 ms |
| Go | untested (no Go toolchain) |
| Python | 10.14 s |
