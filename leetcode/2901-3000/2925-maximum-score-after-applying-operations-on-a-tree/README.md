# 2925. Maximum Score After Applying Operations on a Tree

There is an undirected tree with `n` nodes labeled from `0` to `n - 1`,
and rooted at node `0`. You are given a 2D integer array `edges` of
length `n - 1`, where `edges[i] = [ai, bi]` indicates that there is an
edge between nodes `ai` and `bi` in the tree.

You are also given a **0-indexed** integer array `values` of length
`n`, where `values[i]` is the value associated with the `i`th node.

You start with a score of `0`. In one operation, you can:

- Pick any node `i`.
- Add `values[i]` to your score.
- Set `values[i]` to `0`.

A tree is **healthy** if the sum of values on the path from the root to
any leaf node is different than zero.

Return *the **maximum score** you can obtain after performing these
operations on the tree any number of times so that it remains
**healthy**.*

```
edges = [[0,1],[0,2],[0,3],[2,4],[4,5]],       values = [5,2,5,2,1,1]     ->  11
edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], values = [20,10,9,7,4,3,5] ->  40
```

**Constraints:** `2 <= n <= 2 * 10^4`; `edges.length == n - 1`;
`edges[i].length == 2`; `0 <= ai, bi < n`; `values.length == n`; `1 <=
values[i] <= 10^9`; the input is generated such that `edges` represents
a valid tree.

## Approaches

Every value is positive, so a path is healthy exactly when it keeps at
least one of its nodes. Taking everything and paying back the cheapest
set of kept nodes that meets every root-to-leaf path is the same as
taking the most.

| file | mechanism |
|---|---|
| `score.kara` ★ | `keep[v]`, the cheapest price to keep the subtree of `v` healthy: a leaf keeps itself, any other node keeps itself or leaves the price to its children's subtrees. The tree in breadth-first order, walked from the back; the answer is the sum less `keep[0]`. O(n) |
| `score_dfs.kara` | the same price returned by a recursive depth-first walk. O(n), one frame per level, 20000 deep on a path |
| `score_gain.kara` | the score itself as the state: leave `v` and the whole subtree below may be taken, take `v` and each child must yield its own best; a leaf yields 0. An explicit post-order on a stack of `(node, parent, done)` tuples. O(n) |
| `score_parents.kara` | bottom up with no walk order: the parents found with a stack, each node's children counted, the leaves fed into a `VecDeque`, and a node settled once its last child is, its price passed up into its parent's running sum, as in Kahn's topological sort. O(n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: a recursive `fn dfs` nested inside the method over a `Vec<Vec<usize>>` adjacency, the root's parent passed as `usize::MAX`, `i32` values widened to `i64`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; a path of
20000 nodes of 10^9, LeetCode's most; then a checksum of 2003 random
trees, 2000 of 2 to 200 nodes and 3 of 20000, each a path, a deep tree
or a random one, with values up to a bound of 10, 1000 or 10^9.
`score.py` mirrors the ★ arm and its output is byte-identical.

```
11 40
19999000000000
2003 random trees: checksum 894090768
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of nodes to take tried, kept when every path
from the root to a leaf (a node other than the root with one
neighbour), walked up through the parents, holds a node not taken, and
the largest sum of taken values kept. It draws 1800 random trees of 2
to 11 nodes with values up to 20, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every node but the root relabelled `n - i`: the same answer |
| P3 | the edges listed backwards, each one turned round: the same answer |
| P4 | every value doubled: the answer doubles |
| P5 | the answer is at least the sum less the root's value and at most the sum less the smallest value |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 trees: checksum 649524410, 54000 checks
over 5 arms: 0 failures` under every lane in Verification, and a Python
search over the same trees gives the same checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a leaf may be taken | P1 1800, P5 1800, P6 1800 |
| M2 | ★: the dearest child's price, not their sum | P1 491, P6 491 |
| M3 | dfs: the dearer of the two kept | P1 1787, P5 1613, P6 1787 |
| M4 | dfs: the walk rooted at node 1 | P1 1245, P2 1167, P5 568, P6 1245 |
| M5 | gain: a leaf yields its own value | P1 1800, P5 1800, P6 1800 |
| M6 | gain: a taken node's children yield their whole sums | P1 1800, P5 1800, P6 1800 |
| M7 | parents: a root with one child counted a leaf | P1 316, P6 316 |
| M8 | parents: a parent settled with a child still out | P1 219, P2 7, P6 219 |
| M9 | solution: every inner node taken | P1 1605, P5 1550, P6 1605 |
| M10 | solution: a leaf may be taken | P1 1800, P5 1800, P6 1800 |

## Benchmarks

The bench draws 90 trees of 20000 nodes, LeetCode's most, a third
paths, a third deep and a third random, values up to 10^9, all first,
then answers each 3 times by the ★ arm in all five languages; the C
mirror keeps its adjacency in compressed rows. Every implementation
prints `90 trees of 20000, 3 rounds: checksum 688519426`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written.

LeetCode's Rust template took 37 `karac fix` edits in one run, the
wrapper included. The `fn dfs` nested in the method was moved out to
the top level, above `struct Solution {}`, and the call kept its bare
name. As in kata 2920's template the `usize`s stayed: the parameters,
the `as usize` on the edge ends and `usize::MAX` (now `usize.MAX`).
`&Vec<..>` parameters became `ref Vec[..]`, `for e in &edges` and `for
&v in &g[u]` became `for .. in ref ..`, and the call's `&g, &values`
lost their `&`. Of the two `values[u] as i64`, the one returned from
the leaf branch was dropped as a lossless widening and the one passed
to `min` stayed; `0i64` lost its suffix. `vec![Vec::new(); n]` became
`Vec.filled(n, Vec.new())`, `Solution::` took `.`, and `|&x|` lost its
`&`.
