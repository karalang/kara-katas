# 3249. Count the Number of Good Nodes

There is an **undirected** tree with `n` nodes labeled from `0` to `n -
1`, and rooted at node `0`. You are given a 2D integer array `edges` of
length `n - 1`, where `edges[i] = [a_i, b_i]` indicates that there is
an edge between nodes `a_i` and `b_i` in the tree. A node is **good**
if all the subtrees rooted at its children have the same size. Return
the number of **good** nodes in the given tree. A **subtree** of
`treeName` is a tree consisting of a node in `treeName` and all of its
descendants.

```
edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]                            ->  7
edges = [[0,1],[1,2],[2,3],[3,4],[0,5],[1,6],[2,7],[3,8]]                ->  6
edges = [[0,1],[1,2],[1,3],[1,4],[0,5],[5,6],[6,7],[7,8],[0,9],[9,10],[9,12],[10,11]]  ->  12
```

**Constraints:** `2 <= n <= 10^5`, `edges.length == n - 1`,
`edges[i].length == 2`, `0 <= a_i, b_i < n`, the input is generated
such that `edges` represents a valid tree.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | a breadth-first walk from node 0 keeping each node's parent; read back to front, the order has every child before its parent, so subtree sizes add up in one pass, and each node keeps its first child's size and is marked bad by a child of another. O(n) |
| `good_recursive.kara` | a recursive depth-first search returning each subtree's size and counting a node when its children all came back the same; recursion as deep as the tree, 100000 on the path case. O(n) |
| `good_peel.kara` | leaves peeled off like an onion, node 0 kept back: a node whose last unpeeled neighbour is its parent hands its size up, and each parent keeps the least and greatest child size. O(n) |
| `good_euler.kara` | an Euler tour with an explicit stack and a next-edge index per node, stamping each node on entry and on leaving; a subtree's size is the stamps between, so nothing is added up. O(n) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested recursive `fn dfs` over `usize` nodes with an `&mut i32` count, `usize::MAX` for the root's parent; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's three examples and one
more (a node whose children's subtrees match in size but not in shape),
one line each; 100000 nodes, the constraints' most (a random tree, a
path, a star, and 316 legs of 316 nodes from node 0) and a perfect
binary tree of 65535 nodes, on one line; then 3000 random trees of 2 to
40 nodes, folded into a checksum. Every random tree hangs each node
from 1 on from a random earlier one, writes each edge either way round,
and shuffles the edges. `good.py` mirrors the ★ arm, and its output is
byte-identical.

```
7
6
12
7
86151 100000 100000 99857 65535
3000 random trees: good sum 50906, checksum 801197191
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the tree rooted at node 0, each node's children are
the neighbours farther from 0, each child's subtree is measured afresh
by a flood from it that may not cross back into the node, and the node
is good when every such measure is the same. It draws 2000 random trees
of 2 to 14 nodes, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | every leaf is good: the count is at least the number of leaves, and at most `n` |
| P3 | every edge written the other way round, in reverse order: the same count |
| P4 | nodes 1 to `n - 1` renamed by a random permutation: the same count |
| P5 | two copies of the tree hung from a new node 0: twice the count, and one more for the new root |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, good sum 13276: checksum
998445082, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same trees gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each child adding one node, not its subtree | P1 143, P6 143 |
| M2 | ★: only a smaller child than the first marking its parent bad | P1 1024, P3 1138, P6 1024 |
| M3 | recursive: the last child's size never kept | P1 1538, P6 1538 |
| M4 | recursive: a node not counting itself in its subtree | P1 1538, P6 1538 |
| M5 | peel: the least child size forgotten for the latest | P1 1487, P4 124, P6 1487 |
| M6 | peel: node 0 never counted | P1 640, P5 2000, P6 640 |
| M7 | euler: the parent's subtree taken for a child's | P1 1731, P5 640, P6 1731 |
| M8 | euler: the clock not moved on entering a child | P1 1538, P6 1538 |
| M9 | solution: each child adding one node, not its subtree | P1 143, P6 143 |
| M10 | solution: only a larger child than the first marking it bad | P1 896, P3 1127, P6 896 |

Some obvious mutants were left out because they change no answer:
starting each subtree's size at 2 instead of 1 doubles every size, and
stamping every leaving one tick early shortens every size by one, and
neither changes which sizes are equal; testing `pre <= 0` for `pre < 0`
in the solution cannot fire, a size being at least 1. They were judged
so by that reasoning and not run.

## Benchmarks

The bench runs the ★ arm on 12 random trees of 100000 nodes, the
constraints' most, drawn as in the harness, all before any is counted,
in all five languages. C packs the adjacency lists into one array by
counting degrees first, keeping each list in edge order as the others'
pushes do. Every implementation prints `12 random trees of 100000
nodes: good sum 1033405, checksum 922768797`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three of the four arms of my own checked clean as written:
`Vec.filled(n, Vec.new())` for the adjacency lists, a `Vec` and a head
index as a queue, `for u in order.iter().rev()`, `good.iter().filter(|g|
*g).count()`, a recursive function taking `mut ref i64` that recurses
100000 deep on the path case under every backend,
`adjacent.iter().map(|a| a.len()).collect()`, `least[p].min(..)`, and
`adjacent[u].iter().find(|v| not peeled[v]).unwrap()`. The Euler arm was
not: I wrote Rust's `while let Some(&u) = stack.last()`, which `karac
check` refused with E0001, explaining that `&` before a pattern is
Rust's copy out of a borrowed `Some` and Kāra writes it as `.cloned()`
on the value matched; `karac fix` rewrote it to `while let Some(u) =
stack.last().cloned()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 28 fixes; a second run found nothing left. The nested `fn dfs`
was hoisted to the top level ahead of `struct Solution {}`;
`vec![vec![]; n]` became `Vec.filled(n, Vec.new())`; `for e in &edges`
and `for &b in &g[a]` became `for e in ref edges` and `for b in ref
g[a]`; `&Vec<Vec<usize>>` and `&mut i32` became `ref Vec[Vec[usize]]`
and `mut ref i32`, and the calls' `&g` and `&mut ans` became `g` and
`mut ans`; `let mut cnt = 1` became `let mut cnt: i32 = 1`; `usize::MAX`
became `usize.MAX`; and in the glue `&Vec<Vec<i64>>` became `ref
Vec[Vec[i64]]`, `|&v|` lost its `&`, `Solution::` became `Solution.` and
the `as i64` was dropped. The `usize` nodes, `e[0] as usize`, `let mut
pre = -1` compared against an `i32`, and `*ans += ok` passed as written.
