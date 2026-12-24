# 3530. Maximum Profit from Valid Topological Order in DAG

You are given a directed acyclic graph
with `n` nodes labeled from `0` to
`n - 1`, a 2D array `edges` where
`edges[i] = [u, v]` indicates a directed
edge from node `u` to node `v`, and an
array `score` where `score[i]` is the
score of node `i`.

A valid topological order is an ordering
of all nodes such that for every edge
`u -> v`, `u` comes before `v`. The
profit of an order is the sum over all
nodes of `score[i]` multiplied by its
1-based position in the order. Return
the maximum profit over all valid
topological orders.

```
n = 2, edges = [[0,1]],
  score = [2,3]             -> 8
n = 3, edges = [[0,1],[0,2]],
  score = [1,6,3]           -> 25
```

In the first example the only valid
order is `[0, 1]`, with profit
`2*1 + 3*2 = 8`. In the second, node
`0` must come first, and putting the
smaller score next gives `[0, 2, 1]`
with profit `1*1 + 3*2 + 6*3 = 25`.

**Constraints:** `1 <= n <= 22`;
`0 <= edges.length <= n * (n - 1) / 2`;
`edges[i].length == 2`;
`0 <= edges[i][0], edges[i][1] < n`;
`1 <= score[i] <= 10^5`; the graph is a
DAG. Each arm is `fn max_profit(n: i64,
edges: ref Vec[Vec[i64]], score: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.max_profit`; the brute arm as
`max_profit_brute`), keeping LeetCode's
own method name (`maxProfit`) for the
question. The arms also handle the
out-of-constraint `n = 0` (answer `0`)
and duplicate edges (a constraint stated
twice constrains no more).

## Approaches

Position multipliers grow along the
order, so all else equal a node wants to
be as late as its successors allow and
the small scores want the early slots;
the edges decide how much of that is
achievable. With `n <= 22` the subset
DP is the intended shape: `2^22` masks,
each recording the best profit for
placing exactly its nodes first. The
three arms explore the orders three
different ways; only the star arm scans
the subset table forward.

| file | mechanism |
|---|---|
| `max_profit.kara` ★ | forward bitmask DP over subsets: `dp[mask]` is the best profit placing exactly `mask`'s nodes in the first `popcount(mask)` positions, `pre[v]` is `v`'s predecessor mask, and `v` extends `mask` exactly when `v` is absent and `(pre[v] & mask) == pre[v]`, earning `score[v] * (popcount(mask) + 1)`; masks in increasing order are safe since setting a bit raises the value; unreachable masks keep sentinel `-1`; O(n * 2^n) time, O(2^n) space |
| `max_profit_solution.kara` | the Solution template's arm: memoized recursion choosing the *last* node -- `last_profit(mask)` tries every `v` in `mask` with no successor inside `mask` (`(succ[v] & mask) == 0`) for position `popcount(mask)`, on top of `last_profit(mask without v)`; no forward scan, no predecessor masks, only order ideals are ever visited; O(n * 2^n) time worst case, O(2^n) space |
| `max_profit_brute.kara` | the statement literally: backtracking builds a valid order one position at a time, trying every unused node whose predecessor list has all been placed, and keeps the best complete order's profit; no DP table, no memoization, no bitmask, so shared suffixes are re-explored; O(valid orders * n * edges) time |
| `differential.kara` | the three arms against an independent oracle (every permutation generated in full by iterative next-permutation, validity checked against a position array, profit computed from the definition -- no DP, no memoization, no prefix pruning), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written:
`mask.count_ones()` for the position of
the next (or last) node, `1 << v` and
`1 << n` on `i64` masks with
`pre[v] & mask == pre[v]` and
`succ[v] & mask == 0` as the readiness
tests, `Vec.filled(size, -1)` for the
sentinel-filled DP and memo tables,
recursion threading a `mut ref
Vec[i64]` memo (solution arm) and a
`mut ref Vec[bool]` used-set plus
`mut ref i64` best (brute arm), tuple
returns `(i64, Vec[Vec[i64]], Vec[i64])`
from the case generators with
destructuring at the call site, nested
`Vec[Vec[Vec[i64]]]` case literals,
`sorted.sort()` on a cloned score vector
in the differential, and folding answers
into a checksum. No diagnostic was hit,
no feature gap was hit and no silent
workaround is hidden anywhere.

All three arms print the same 3 lines:
the two examples above plus `n = 1`,
`score = [5]`; no edges with
`score = [3, 1, 2]` (ascending order
wins); the chain `0 -> 1 -> 2 -> 3` with
descending scores; the reverse-labelled
chain `2 -> 1 -> 0`; a diamond
`0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3` with
`score = [1, 10, 2, 100]`; equal scores
under one edge; a large score forced
first by its outgoing edges; `1 -> 0`
with `score = [100, 1]`; `n = 0` (out of
constraint); five edgeless descending
scores; two disjoint edges
`0 -> 1, 2 -> 3` with
`score = [1, 100, 2, 3]`; a duplicated
edge (out of constraint); and two
maximum scores with no edges, in order:
`8 25 5 14 20 33 435 42 108 201 0 55
414 8 300000`; a big case, `n = 16`,
scores in `1..=100000` and an edge
`i -> j` for `i < j` whenever the LCG
draw (seed `1234567`) is `0 mod 3`,
dense enough for the brute arm's
enumeration on the same input (`big
case: checksum 1795758`, the answer
folded from `0`); and 1000 random cases
from the LCG (seed `3530`: `n` in
`1..=8` drawn first, then scores in
`1..=20`, then one draw per pair
`i < j`, an edge `i -> j` when the draw
is `0 mod 3` -- edges only ever go from
a smaller to a larger label, so the
graph is a DAG by construction and the
small `n` keeps the brute arm feasible)
(`1000 random cases: checksum
88543577`). The checksum folds in each
answer as `check = (check * 131 + got %
1000000007) % 1000000007`.
`max_profit.py` mirrors the ★ arm
(forward subset DP over a list table)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
every permutation of the nodes is
generated in full in lexicographic order
by iterative next-permutation, checked
for validity against a position array
built from scratch, and scored directly
from the definition, keeping the
largest profit among the valid orders.
No DP table (the star arm), no memoized
recursion (the solution arm), no pruning
of invalid prefixes (the brute arm).
1000 random cases from the LCG (seed
`3530`, the same generation as the
harness: `n` in `1..=8`, scores in
`1..=20`, an edge `i -> j` for `i < j`
when the draw is `0 mod 3`, so the
identity order is always valid).

| | property |
|---|---|
| P1 | the three arms equal the permutation oracle |
| P2 | the answer is at least the identity order's profit and at most the unconstrained sorted-ascending optimum |
| P3 | reversing the node labels (scores and edges carried along) changes nothing |
| P4 | listing the edges in reverse order changes nothing |
| P5 | duplicating every edge changes nothing |
| P6 | with no edges the answer is the sorted-ascending optimum |
| P7 | with only the chain edges the answer is the identity order's profit |
| P8 | tripling every score triples the answer |
| P9 | adding 7 to every score adds `7 * n * (n + 1) / 2` |
| P10 | appending a score-11 node forced last adds `11 * (n + 1)` |
| P11 | appending a score-11 node forced first adds `11` plus the sum of the old scores |
| P12 | adding the edge `0 -> n - 1` cannot raise the answer, nor drop it below the identity profit |
| P13 | the empty graph answers `0` on every arm; a single node answers its score |
| P14 | the arms agree |

All 22,000 checks pass: `1000 cases:
checksum 88543577, 22000 checks over 3
arms: 0 failures`. The checksum folds
in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of
`n = 20` nodes, scores in `1..=100000`
and an edge `i -> j` for `i < j`
whenever the LCG draw (seed `3530`) is
`0 mod 16` -- about a dozen edges per
case, leaving between a few thousand
and about 194 thousand reachable order
ideals in each `2^20`-entry table, which
the arm scans whole. That is about 21
million masks scanned and transitions
tried from about 1.1 million reachable
masks per run. Every implementation
prints `20 cases: checksum 914041372`;
that sink was verified on the Kara arm
under `__mir-run` and on the Rust
(`rustc -O`), C (`clang -O3`) and Python
mirrors, and `bench.sh` checks the
compiled Kara sink against the Rust, C
and Go mirrors before timing.
Generation is inside the timed region
for every implementation; it draws the
same scores and edge coin-flips the arm
then consumes, and is small next to the
table scan. The C mirror keeps the DP
table in one static array refilled with
the sentinel each case, and the Python
mirror keeps only the reachable masks,
one popcount layer at a time in a dict,
instead of scanning the whole table;
the transitions are the star arm's in
every mirror.
BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 185 ms, Rust 169 ms (205 ms overflow-checks), C 198 ms, Python 4.76 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
