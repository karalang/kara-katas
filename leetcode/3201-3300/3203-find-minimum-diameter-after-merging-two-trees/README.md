# 3203. Find Minimum Diameter After Merging Two Trees

There exist two **undirected** trees with `n` and `m` nodes, numbered
from `0` to `n - 1` and from `0` to `m - 1`, respectively. You are given
two 2D integer arrays `edges1` and `edges2` of lengths `n - 1` and `m -
1`, respectively, where `edges1[i] = [ai, bi]` indicates that there is
an edge between nodes `ai` and `bi` in the first tree and `edges2[i] =
[ui, vi]` indicates that there is an edge between nodes `ui` and `vi`
in the second tree. You must connect one node from the first tree with
another node from the second tree with an edge. Return the **minimum**
possible **diameter** of the resulting tree. The **diameter** of a tree
is the length of the *longest* path between any two nodes in the tree.

```
edges1 = [[0, 1], [0, 2], [0, 3]],  edges2 = [[0, 1]]  ->  3
edges1 = edges2 = [[0, 1], [0, 2], [0, 3], [2, 4], [2, 5], [3, 6], [2, 7]]  ->  5
```

**Constraints:** `1 <= n, m <= 10^5`, `edges1.length == n - 1`,
`edges2.length == m - 1`, both inputs represent valid trees.

## Approaches

Joining the two trees at their centres is best: the longest path
through the new edge is then `ceil(d1 / 2) + 1 + ceil(d2 / 2)`, and the
answer is that or the larger old diameter. The arms differ in how they
find each tree's diameter and radius.

| file | mechanism |
|---|---|
| `diameter.kara` ★ | two breadth-first sweeps over a `Vec[Vec[i64]]` adjacency, the queue a `Vec` read from a moving head: the node farthest from node 0 is one end of a diameter, and the farthest from it gives its length. O(n + m) |
| `diameter_heights.kara` | each tree rooted at node 0 by one breadth-first pass recording parents and the visiting order; read back to front, each node hands its height to its parent, which keeps its two tallest children, and the longest path through a node is the two summed. O(n + m) |
| `diameter_peel.kara` | the leaves peeled off layer by layer by degree until one or two centre nodes are left: `L` layers give a diameter of `2L`, or `2L + 1` with two centres, and the radius directly. O(n + m) |
| `diameter_stack.kara` | the ★ arm's two sweeps made depth first, an explicit stack of `(node, parent, distance)` over a `Map` adjacency popped with `while let`, the parent alone keeping a walk from turning back. O(n + m) |
| `diameter_solution.kara` | a Rust solution as LeetCode's Rust users write it: `Self::diameter(&edges)` with a `bfs` closure over a `VecDeque` and `usize` nodes, run twice; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and two
more (two single nodes, and a single node against a path of three);
pairs of trees of 100000 nodes, the constraints' largest (a path
against a star, two random trees, and two trees each node of which
joins one at most 3 before it); then 1000 random pairs of trees of 1 to
40 nodes, folded into a checksum. `diameter.py` mirrors the ★ arm, and
its output is byte-identical.

```
[3, 5, 1, 2]
[99999, 54, 50083]
1000 random pairs: diameter sum 13104, checksum 768067925
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every node of the first tree is joined to every node
of the second in turn, the merged tree's diameter is found by a
breadth-first sweep from every node, and the least over all joinings is
the answer. It draws 2000 random pairs of trees of 1 to 7 nodes, each
node joined to a random earlier one, all before any arm answers.

| | property |
|---|---|
| P1 | the diameter is the literal reading's |
| P2 | the trees swapped: the same diameter |
| P3 | the first tree's nodes numbered backwards: the same diameter |
| P4 | a leaf added to the first tree: no smaller, and at most one more |
| P5 | at least 1 and at most one less than all the nodes |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, diameter sum 7879: checksum
39141178, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same pairs, every joining tried
and every node swept, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one sweep, from node 0 only | P1 1118, P3 638, P6 1118 |
| M2 | ★: each step counted twice | P1 1838, P4 428, P5 600, P6 1838 |
| M3 | heights: a taller child dropping the old tallest | P1 476, P3 241, P4 7, P6 476 |
| M4 | heights: only the tallest child through a node | P1 1118, P3 638, P6 1118 |
| M5 | peel: two centres giving the smaller radius | P1 969, P6 969 |
| M6 | peel: peeling past two centres | P1 268, P4 126, P6 268 |
| M7 | stack: a step costing nothing | P1 1968, P6 1968 |
| M8 | stack: one sweep, from node 0 only | P1 1118, P3 638, P6 1118 |
| M9 | solution: the nearest node kept, not the farthest | P1 1968, P6 1968 |
| M10 | solution: the radii rounded down | P1 969, P6 969 |

## Benchmarks

The bench runs the ★ arm on 4 pairs of trees of 100000 nodes, the
constraints' largest, each node joined to a random earlier one within
10, 100, 1000 or any, all drawn before any is answered, each answered 5
rounds over, in all five languages. Every implementation prints `4
pairs of trees of 100000 nodes, 5 rounds: diameter sum 104360, checksum
391983005`.

BENCHTAB

## Verification

All five arms print the same output as `diameter.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: the `(i64, i64)`
pairs returned and read with `.1`, the `while let Some((node, from,
distance)) = stack.pop()` destructuring, `entry(a).or_insert(Vec.new())
.push(b)` on a `Map`, and an `if`/`else` of tuples as a function's tail.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 41 fixes; a second run found nothing left. `struct Solution {}`
was added; each `Vec<..>` became `Vec[..]`; `Self::diameter(&edges1)`
became `Solution.diameter(edges1)`; `vec![vec![]; n]` became
`Vec.filled(n, Vec.new())` and `vec![-1; n]` became `Vec.filled(n, -1)`;
`std::collections::VecDeque::new()` became `VecDeque.new()`; the `bfs`
closure's `-> (usize, i32)` was refused (a closure does not declare its
return type) and removed; `for &v in &g[u]` became `for v in ref g[u]`;
and in the glue the converting closure's `-> Vec<Vec<i32>>` moved onto
its binding as `Fn(ref Vec[(i64, i64)]) -> Vec[Vec[i32]]`, `vec![a as
i32, b as i32]` became an array literal, `|&(a, b)|` lost its `&`,
`Solution::` became `Solution.` and the `as i64` on the result was
dropped. The `usize` closure parameter, the `e[0] as usize` casts and
the `as i32` casts were kept as written.
