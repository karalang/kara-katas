# 3367. Maximize Sum of Weights after Edge Removals

A tree of `n` nodes is given as `edges[i] = [u, v, w]`, an edge of
weight `w` between `u` and `v`. Remove edges so that every node is left
with at most `k` edges. Return the largest possible total weight of the
edges that remain.

```
edges = [[0,1,4],[0,2,2],[2,3,12],[2,4,6]], k = 2                  ->  22
edges = [[0,1,5],[1,2,10],[0,3,15],[3,4,20],[3,5,5],[0,6,10]], k = 3  ->  65
```

**Constraints:** `2 <= n <= 10^5`, `1 <= k <= n - 1`, `edges.length ==
n - 1`, `1 <= w <= 10^6`, the edges form a tree.

## Approaches

| file | mechanism |
|---|---|
| `weights.kara` ★ | the tree rooted at 0 and walked in an order from a stack, so every node comes before its children; then in reverse, each node has two bests, one free to keep `k` edges to its children and one keeping `k - 1` for the edge to its parent. A child offers the gain of keeping its edge, the weight plus its parent-edge best less its free best, and the node takes the largest gains above 0, sorted, through `take(k).filter(..).sum()`. O(n log n) |
| `weights_recursive.kara` | by recursion from node 0: a node returns its two bests as a pair, after sorting what keeping each child's edge would gain and walking the gains with `enumerate` until one is 0 or less. O(n log n) |
| `weights_peel.kara` | no root chosen: the leaves peeled off the tree from a `VecDeque`, each node settled once every neighbour but one has reported to it, the one left found with `find` and `let .. else`, and its two bests sent there; the node settled last, with no neighbour left, holds the answer. O(n log n) |
| `weights_heap.kara` | the tree rooted at 0 by a breadth-first walk, the nodes then settled from the deepest level up; each node puts its children's gains in a `PriorityQueue` and pops the largest `k` through a `match` with a guarded arm, keeping the ones above 0. O(n log n) |
| `weights_solution.kara` | a Rust solution as LeetCode's Rust users write it: an adjacency list of `(usize, i64)`, a `dfs` nested in the method, returning `(i64, i64)`, with the parent as `usize::MAX` at the root, and the gains sorted with `sort_unstable_by(|a, b| b.cmp(a))`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one edge with `k` of 1, a star of three edges with `k` of 1, and a
path with `k` of 1), on one line; then `10^5` nodes, the constraints'
most, weights up to `10^6` (a random tree with `k` of 2, a star with
`k` of 1000, and a spine of 1000 nodes with the rest hung on it at
random, `k` of 3), on one line; then 2000 random trees of 2 to 30 nodes,
weights up to a top of 1 to 50, `k` from 1 to 4, folded into a sum and a
checksum. `weights.py` mirrors the ★ arm, and its output is
byte-identical.

```
[22, 65, 7, 9, 10]
[31899366260, 995048625, 2939933740]
2000 random trees: sum 326943, checksum 50271435
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of edges to keep, picked by the bits of a
mask, kept when no node is left with more than `k` of them; the largest
total weight kept. It draws 2000 random trees of 2 to 8 nodes, weights
up to a top of 1 to 20, each edge's ends in either order, `k` from 1 to
3, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to the total weight; with `k` of `n - 1`, the total weight |
| P3 | every node `v` renamed `n - 1 - v`: the same answer |
| P4 | every weight doubled: twice the answer |
| P5 | `k` one more: an answer no less |
| P6 | each arm agrees with at least three of the other four |

P3 moves node 0, where three of the arms root the tree, to another
place in it. It prints `2000 trees, sum 36929: checksum 993989308, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same trees, the same masks, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the edge to the parent not left room for | P1 644, P3 678, P6 644 |
| M2 | ★: a child's gain counted without its edge's weight | P1 2000, P2 2000, P6 2000 |
| M3 | recursive: the gains taken from the smallest up | P1 827, P3 750, P5 1, P6 827 |
| M4 | recursive: a gain of 0 or less still taken | P1 156, P3 370, P6 156 |
| M5 | peel: the best sent on without the node's children kept | P1 1287, P2 1287, P3 514, P6 1287 |
| M6 | peel: a node settled while two neighbours still wait | P1 211, P2 211, P3 295, P6 211 |
| M7 | heap: one gain more taken than k | P1 613, P3 505, P6 613 |
| M8 | heap: the edge to the parent given the full k | P1 644, P3 678, P6 644 |
| M9 | solution: a child's best with its edge kept taken as its free best | P1 644, P3 678, P6 644 |
| M10 | solution: the gains sorted the wrong way | P1 827, P3 750, P5 1, P6 827 |

## Benchmarks

The bench runs the ★ arm on a random tree of `10^5` nodes, the
constraints' most, weights up to `10^6`, drawn once; then 10 rounds,
the r-th setting one edge's weight and answering with `k = 1 + r % 5`,
in all five languages. Every implementation prints `10 rounds over
100000 nodes: sum 365256404753, checksum 926589384`. Kāra, Rust and Go
keep each node's neighbours and gains in a growable vector of their
own, as the ★ arm does, and sort a copy of the gains; C keeps them as
slices of two blocks it sizes by counting first, and sorts them in
place with `qsort`.

BENCHTAB

## Verification

All five arms print the same output as `weights.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `Vec.filled(n,
Vec.new())` typed `Vec[Vec[(i64, i64)]]`, `while let Some(u) =
stack.pop()`, `for (v, w) in near[u].iter()`, `g.sort_by(|a, b|
b.cmp(a))`, `g.iter().take(k - 1).filter(|x| x > 0).sum()` added to an
`i64`, a recursive function returning a tuple destructured by `let
(free, held) = ..`, a `VecDeque` collected from a filtered range, `let
Some((p, w)) = near[u].iter().find(|(v, _)| not done[v]) else { ..;
continue; };`, a `Vec[(i64, i64)]` of parents read with `.0`, and a
`PriorityQueue.max_first()` popped in a `match` with `Some(g) if g > 0`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 40 fixes; a second run found nothing left. The `fn dfs` nested
in the method was moved out to the top level; `struct Solution {}` was
added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `vec![vec![]; n]` became
`Vec.filled(n, Vec.new())` and `vec![]` `Vec.new()`; `for e in &edges`
became `for e in ref edges` and `for &(v, w) in &g[u]` `for (v, w) in
ref g[u]`; the `as usize` casts became `as i64`, and `dfs`'s `usize`
parameters and its `&Vec<Vec<(usize, i64)>>` became `i64` and `ref
Vec[Vec[(i64, i64)]]`; `0i64` became `0`; `sort_unstable_by` became
`sort_by`; `(i, &d)` lost its `&`; the call `dfs(&g, 0, usize::MAX, k as
usize)` became `dfs(g, 0, i64.MAX, k)`; and in the glue `&Vec<Vec<i64>>`
became `ref`, `|&x|` lost its `&` and `Solution::` became `Solution.`.
`let (a, b) = dfs(..)`, `i + 1 < k` and `.0` on the call's result passed
as written.
