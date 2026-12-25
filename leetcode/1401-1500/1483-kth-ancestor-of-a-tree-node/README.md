# 1483. Kth Ancestor of a Tree Node

You are given a tree with `n` nodes numbered from 0 to `n - 1` in the
form of a parent array `parent` where `parent[i]` is the parent of the
`i`th node. The root of the tree is node 0. Find the `k`th ancestor of
a given node.

The `k`th ancestor of a tree node is the `k`th node in the path from
that node to the root node.

Implement the `TreeAncestor` class:

- `TreeAncestor(int n, int[] parent)` Initializes the object with the
  number of nodes in the tree and the parent array.
- `int getKthAncestor(int node, int k)` Return the `k`th ancestor of
  the given node `node`. If there is no such ancestor, return `-1`.

```
n = 7, parent = [-1, 0, 0, 1, 1, 2, 2]
getKthAncestor(3, 1)  ->  1
getKthAncestor(5, 2)  ->  0
getKthAncestor(6, 3)  ->  -1
```

**Constraints:** `1 <= k <= n <= 5 * 10^4`, `parent.length == n`,
`parent[0] == -1`, `0 <= parent[i] < n` for all `0 < i < n`,
`0 <= node < n`, and there will be at most `5 * 10^4` queries.

Each arm is a `TreeAncestor` struct with `TreeAncestor.new(n: i32,
parent: own Vec[i32]) -> TreeAncestor` and `get_kth_ancestor(self,
node: i32, k: i32) -> i32`. The harness and bench go past the
constraints' `5 * 10^4` nodes and queries, and the differential also
asks `k = 0` (the node itself), which the statement's `k >= 1` does
not.

## Approaches

| file | mechanism |
|---|---|
| `tree_ancestor.kara` ★ | binary lifting: `up[j][i]` is the `2^j`-th ancestor of `i` (or -1), built level by level from the parent array; a query walks the bits of `k`, jumping `2^j` steps for each set bit. O((n + q) log n) |
| `tree_ancestor_solution.kara` | sqrt decomposition: `jump[i]` is the ancestor 350 steps above `i` (or -1), precomputed by climbing; a query takes whole 350-step jumps, then climbs the remainder parent by parent. Preprocess O(n · 350) worst case, query O(k / 350 + 350) |
| `tree_ancestor_brute.kara` | the parent array stored as given, and each query climbs `k` parents one step at a time. O(k) per query |
| `differential.kara` | the three arms against the literal parent-climb, six properties |

Ledger rows B-2026-12-04-23 and B-2026-12-04-49 cite
this kata.

The ★ and solution arms print the same 3 lines: LeetCode's example
tree (`n = 7`, `parent = [-1, 0, 0, 1, 1, 2, 2]`) asked six ways — the
three example queries, then `(6, 2)`, the root's parent `(0, 1)`, and
`(4, 2)` (`1 0 -1 0 -1 0`); a skewed 100000-node tree (each parent
within 3 of its child) under 100000 random queries (`100000 nodes,
100000 queries: checksum 595283166`); and 500 random trees of 1 to 30
nodes, 20 queries each (`500 random trees, 10000 queries: total
-5361, checksum 166108601`). The brute arm's big-tree line differs:
climbing up to 100000 parents a query is the cost the other arms
exist to avoid, so it answers only the first 200 of the same 100000
queries (`100000 nodes, first 200 of 100000 queries: checksum
596867258`); its other two lines are the same. `tree_ancestor.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: climb `k` parents from the node, stopping at -1. 500
random trees of 1 to 30 nodes, each node's parent drawn below its own
index, 20 queries each with `k` up to 34, so queries run past the
root as well as landing inside the tree.

| | property |
|---|---|
| P1 | each arm equals the literal parent-climb |
| P2 | `k = 0` returns the node itself |
| P3 | splitting `k = a + b` composes: the `b`-th ancestor of the `a`-th is the `k`-th |
| P4 | `k` beyond `n` always gives -1 |
| P5 | the arms agree with each other |
| P6 | the root's ancestors are all -1 for `k >= 1` |

All 60,000 checks pass on every arm: `10000 cases: checksum
166108601, 60000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench builds one skewed tree of 200000 nodes (each parent within
3 of its child, so the tree is deep and queries climb far), then asks
1000000 random queries with node and `k` both drawn below 200000,
folding every answer into a checksum. The work is the ★ arm's binary
lifting table — 18 levels of 200000 ancestors — built once, and a
bit-walk of `k` per query. Every implementation prints `200000 nodes,
1000000 queries: checksum 566921301`.

BENCHTAB

Numbers pending a hyperfine run of `bench/bench.sh`.
