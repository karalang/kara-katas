# 3004. Maximum Subtree of the Same Color

You are given a 2D integer array `edges` representing a tree with `n`
nodes, numbered from `0` to `n - 1`, rooted at node `0`, where
`edges[i] = [ui, vi]` means there is an edge between the nodes `vi` and
`ui`.

You are also given a **0-indexed** integer array `colors` of size `n`,
where `colors[i]` is the color assigned to node `i`.

We want to find a node `v` such that every node in the subtree of `v`
has the **same** color.

Return *the size of such subtree with the **maximum** number of nodes
possible.*

```
edges = [[0,1],[0,2],[0,3]],        colors = [1,1,2,3]    ->  1
edges = [[0,1],[0,2],[0,3]],        colors = [1,1,1,1]    ->  4
edges = [[0,1],[0,2],[2,3],[2,4]],  colors = [1,2,3,3,3]  ->  3
```

**Constraints:** `n == edges.length + 1`; `1 <= n <= 5 * 10^4`;
`edges[i] == [ui, vi]`; `0 <= ui, vi < n`; `colors.length == n`;
`1 <= colors[i] <= 10^5`; the input is generated such that the graph
represented by `edges` is a tree.

## Approaches

| file | mechanism |
|---|---|
| `subtree.kara` ★ | from the root, an explicit stack gives every node before its children; walked back, every node comes after them, so each node's size and whether its whole subtree is one color are ready from its children's. A subtree is one color when every child's is and every child has the node's color. O(n) |
| `subtree_recursive.kara` | a recursive walk from the root returning each subtree's size, or -1 when it holds two colors, and keeping the largest one-color size seen. O(n), recursion as deep as the tree |
| `subtree_layers.kara` | a breadth-first walk from the root with a `VecDeque` gives every node's depth and parent; the nodes sorted deepest first by `sort_by_key`, each passes its size and whether it is mixed up to its parent. O(n log n) |
| `subtree_tour.kara` | an Euler tour: each node's entry time in a preorder and its subtree's size make the subtree one window of entry times. A `Map` from each color to the sorted entry times of its nodes, and two `partition_point`s count the node's color inside its window; the subtree is one color when that count is its size. O(n log n) |
| `subtree_solution.kara` | a Rust solution as LeetCode's Rust users write it: an adjacency list of `usize` and a `dfs` nested inside the method returning each subtree's size or -1, the best kept through `&mut i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a path of
5 * 10^4 nodes, LeetCode's most, all one color and then with its far
end another, and a star of 5 * 10^4 with its center alone in its color;
then the sizes' sum and a checksum over 2000 random trees of 1 to 100
nodes colored from 1, 2, 3 or 10 colors, their edges shuffled with ends
sometimes swapped. The path takes the recursive arms 5 * 10^4 calls
deep. `subtree.py` mirrors the ★ arm and its output is byte-identical.

```
1 4 3
50000 1 1
2000 random trees: sizes 27644, checksum 769660542
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every node's parent found from the root by passing over
the edges until nothing new is reached, every node's subtree as the
nodes whose climb to the root passes through it, and the largest
subtree whose nodes all have one color. It draws 2000 random trees of 1
to 10 nodes colored from 1, 2 or 3 colors, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the nodes other than the root numbered backwards and each edge's ends swapped: the same size |
| P3 | every color c made 7c + 3: the same size |
| P4 | every node one color: the whole tree |
| P5 | 1 <= the answer <= the nodes |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, sizes 5752: checksum 940681546,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same trees gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a child's two-colored subtree not passed up | P1 311, P6 311 |
| M2 | ★: the order walked forward, parents before children | P1 1136, P4 1795, P6 1136 |
| M3 | recursive: a two-colored child's -1 added as a size | P1 25, P6 25 |
| M4 | recursive: a node not counting itself | P1 2000, P4 2000, P5 2000, P6 2000 |
| M5 | layers: the shallowest nodes first | P1 1136, P4 1795, P6 1136 |
| M6 | layers: a child's color never compared | P1 1099, P6 1099 |
| M7 | tour: the window one entry past the subtree | P1 230, P2 349, P6 230 |
| M8 | tour: a child counted as one node | P1 788, P2 169, P4 1440, P6 788 |
| M9 | solution: a child's color never compared | P1 1099, P6 1099 |
| M10 | solution: a child's subtree counted as one node | P1 554, P4 1440, P6 554 |

## Benchmarks

The bench draws 20 random trees of 5 * 10^4 nodes, LeetCode's most,
colored from 1, 2 or 3 colors, all first, then answers each 10 times by
the ★ arm in all five languages, every size folded into the checksum.
The C twin keeps its adjacency as compressed rows, the neighbours in
the same order. Every implementation prints `20 trees of 50000 nodes,
10 rounds: checksum 510300742`.

BENCHTAB

## Verification

All five arms print the same output as `subtree.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `Vec.filled(n,
Vec.new())` for the adjacency, `while let Some(v) = stack.pop()` and
`queue.pop_front()`, `sort_by_key(|v| -depth[v])`,
`times.entry(colors[v]).or_insert(Vec.new()).push(..)` on a
`Map[i64, Vec[i64]]`, and `partition_point(|t| t < entry[v])`. The
recursive arm's 5 * 10^4-deep walk ran under every lane.

LeetCode's Rust template took 42 `karac fix` edits in one run, the
wrapper included. Kāra has no nested items (E0001), so the `dfs`
declared inside the method was moved above the `impl` as a top-level
function, and `struct Solution {}` came for the `impl`. Besides that:
`Vec<..>` became `Vec[..]` and `vec![vec![]; n]` became
`Vec.filled(n, Vec.new())`; the `&Vec` and `&mut i32` parameters
became `ref` and `mut ref`, and their arguments `g`, `colors` and `mut
ans`; `||` became `or`; `usize::MAX` became `usize.MAX`; `for &v` and
the `|&y|` and `|&x|`s lost their `&`; `Solution::` took `.`, and the
final `as i64` went. `let mut size = 1`, returned as the `i32`, took
`: i32`. The `usize` nodes, `e[0] as usize` and `-1` as the `i32`
marker passed as written.
