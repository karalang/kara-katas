# 1766. Tree of Coprimes

There is a tree (i.e., a connected, undirected graph that has no
cycles) consisting of `n` nodes numbered from `0` to `n - 1` and
exactly `n - 1` edges. Each node has a value associated with it,
and the root of the tree is node `0`.

To represent this tree, you are given an integer array `nums` and
a 2D array `edges` where each `edges[i] = [ui, vi]` represents an
edge between nodes `ui` and `vi`.

Two values `x` and `y` are **coprime** if `gcd(x, y) == 1` where
`gcd(x, y)` is the greatest common divisor of `x` and `y`.

An **ancestor** of a node `i` is any other node on the shortest
path from node `i` to the root. A node is not considered an
ancestor of itself.

Return an array `ans` of size `n`, where `ans[i]` is the closest
ancestor to node `i` such that `nums[i]` and `nums[ans[i]]` are
coprime, or `-1` if there is no such ancestor.

```
nums = [2,3,6,2], edges = [[0,1],[1,2],[1,3]]
    ->  [-1,0,-1,1]
nums = [5,6,10,2,3,6,15],
edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]
    ->  [-1,0,-1,0,0,0,-1]
```

**Constraints:** `1 <= nums.length <= 10^5`,
`1 <= nums[i] <= 50`, `edges.length == nums.length - 1`,
`0 <= ui, vi < nums.length`, `ui != vi`. The harness stays inside
the constraints; its big line is a 100000-node binary heap-shaped
tree (children `2i+1`, `2i+2`) with values drawn from 1 to 50.

Each arm is
`fn get_coprimes(nums: Vec[i64], edges: Vec[Vec[i64]]) -> Vec[i64]`
(the solution arm as `Solution.get_coprimes`, taking `own`
arrays; the brute arm as `get_coprimes_brute`).

## Approaches

| file | mechanism |
|---|---|
| `get_coprimes.kara` ★ | DFS with a per-value ancestor stack: `stacks: Vec[Vec[(i64, i64)]]` of size 51 holds the `(depth, node)` ancestors on the current root path for each value; a node's answer is the deepest stack top over the values coprime to its own, by a precomputed 51×51 gcd table, then the node is pushed for its subtree and popped on return. O(50 · n) |
| `get_coprimes_solution.kara` | the Solution template's arm: an explicit stack walk builds `parent`/`depth` arrays and a preorder, then each node scans its whole ancestor chain via the parent pointers, keeping the coprime ancestor of greatest depth. O(n · depth) |
| `get_coprimes_brute.kara` | recursive DFS records each node's parent, then every node climbs its parent pointers one step at a time, computing the gcd fresh at each ancestor and stopping at the first coprime one. O(n · depth) worst case |
| `differential.kara` | the three arms against the literal ancestor definition, seven more properties |

The ★ arm is written the idiomatic way and needs no workaround:
`Vec.filled(51, Vec.new())` builds the 51 independent stacks,
tuple stack tops read back through `stacks[u].last()` matched as
`Some(top)`/`None`, and `stacks[v].push((depth, node))` /
`stacks[v].pop()` bracket the subtree. One API gap: there is no
standard-library gcd — `6.gcd(10)` is rejected with
`error[E0236]: no method 'gcd' on type 'i64'` — so each arm
carries the three-line recursive Euclid helper, as elsewhere in
the corpus. Ledger row B-2026-12-04-24 cites this
gap.

The ★ and solution arms print the same 3 lines: LeetCode's two
examples plus a single node and an all-ones tree
(`[-1,0,-1,1] | [-1,0,-1,0,0,0,-1] | [-1] | [-1,0,1,1]`); a
100000-node binary heap tree (`100000 nodes: checksum
576254844`); and 2000 random trees of 1 to 30 nodes (parent of
node `i` drawn from `0..i`, values 1 to 50) (`2000 random cases:
checksum 186547787`). The brute arm prints the same first and
third lines, but its big line runs the same draws on their first
1000 nodes only (`first 1000 of 100000 nodes: checksum
248087915`). `get_coprimes.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal definition: parent/depth from an explicit stack walk,
then for each node the coprime strict ancestor of greatest
depth, gcd computed directly — no per-value stacks, no early
exit. 1500 random trees of 1 to 25 nodes, values 1 to 50. Every
case is drawn before any arm answers.

| | property |
|---|---|
| P1 | every arm's answer = the literal definition's |
| P2 | one answer per node |
| P3 | the root's answer is -1 |
| P4 | every answer is -1 or a strict ancestor of its node |
| P5 | every answer is coprime to its node, and -1 only when no ancestor is |
| P6 | no coprime ancestor sits strictly between the answer and its node |
| P7 | the same tree with every value 1 answers each node's parent |
| P8 | a node whose value is 1 answers its parent |

All 15,000 checks pass: `1500 cases: checksum 550408940,
15000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 rounds of a 100000-node binary
heap-shaped tree (values drawn from 1 to 50): DFS with per-value
ancestor stacks, children implicit in the heap shape, coprime
value lists precomputed once from the gcd in every language.
Every implementation prints `10 rounds of 100000 nodes: checksum
374914807`. C keeps its stacks in fixed arrays (depth < 17); the
others use a vector/list/slice of `(depth, node)` pairs per
value.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
