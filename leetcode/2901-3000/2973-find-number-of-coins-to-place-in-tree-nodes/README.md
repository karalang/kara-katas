# 2973. Find Number of Coins to Place in Tree Nodes

You are given an **undirected** tree with `n` nodes labeled from `0` to
`n - 1`, and rooted at node `0`. You are given a 2D integer array
`edges` of length `n - 1`, where `edges[i] = [ai, bi]` indicates that
there is an edge between nodes `ai` and `bi` in the tree.

You are also given a **0-indexed** integer array `cost` of length `n`,
where `cost[i]` is the **cost** assigned to the `ith` node.

You need to place some coins on every node of the tree. The number of
coins to be placed at node `i` can be calculated as:

- If size of the subtree of node `i` is less than `3`, place `1` coin.
- Otherwise, place an amount of coins equal to the **maximum** product
  of cost values assigned to `3` distinct nodes in the subtree of node
  `i`. If this product is **negative**, place `0` coins.

Return *an array* `coin` *of size* `n` *such that* `coin[i]` *is the
number of coins placed at node* `i`*.*

```
edges = [[0,1],[0,2],[0,3],[0,4],[0,5]], cost = [1,2,3,4,5,6]
    ->  [120, 1, 1, 1, 1, 1]
edges = [[0,1],[0,2],[1,3],[1,4],[1,5],[2,6],[2,7],[2,8]],
cost = [1,4,2,3,5,7,8,-4,2]
    ->  [280, 140, 32, 1, 1, 1, 1, 1, 1]
edges = [[0,1],[0,2]], cost = [1,2,-2]  ->  [0, 1, 1]
```

**Constraints:** `2 <= n <= 2 * 10^4`; `edges` is a valid tree;
`1 <= |cost[i]| <= 10^4`.

The best product of three uses the three largest costs or the two
smallest with the largest, so a subtree only ever needs to pass up five
of its costs.

## Approaches

| file | mechanism |
|---|---|
| `coins.kara` ★ | the nodes ordered by a breadth-first walk from the root and handled in reverse, each node's costs that matter, its own and its children's fives, sorted and cut to the two smallest and three largest. O(n) |
| `coins_merge.kara` | every subtree's costs kept whole and sorted, a node's list its own cost merged in turn with each child's, and the coin read from the two ends. O(n log n) on a random tree, O(n^2) at worst |
| `coins_dfs.kara` | a recursive walk from the root, each call setting its node's coin and returning the at most five sorted costs that matter. O(n) |
| `coins_euler.kara` | an Euler tour by an explicit stack that pushes each node again to mark its exit, so every subtree is one slice of the costs in entry order; each node sorts a copy of its slice. O(n * depth * log n) |
| `coins_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `fn dfs` nested in the method, recursing with `usize::MAX` as the root's parent and cutting `v` to `vec![v[0], v[1], v[m - 3], v[m - 2], v[m - 1]]`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's three examples; the total
and a checksum of the coins on a random tree of 2 * 10^4 nodes,
LeetCode's most, with costs from -10^4 to 10^4; then a total and a
checksum over 20000 random trees of 2 to 40 nodes with costs up to 3,
100 or 10^4 either side of 0. Each random tree joins every node to an
earlier one, then shuffles the edges and writes each either way round.
The random costs take in 0, which LeetCode leaves out, so that a best
product of exactly 0 is tried; every arm treats it like any other cost.
`coins.py` mirrors the ★ arm and its output is byte-identical.

```
[120, 1, 1, 1, 1, 1]
[280, 140, 32, 1, 1, 1, 1, 1, 1] [0, 1, 1]
2037634805352103 471770446
20000 random trees: 13866442012032656 coins, checksum 480574645
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each node's subtree found by asking every node whether
its path to the root passes through it, then every three distinct
nodes of a subtree of 3 or more tried, the coin the best product or 0
when every product is negative, and 1 for a smaller subtree. It draws
2000 random trees of 2 to 10 nodes with costs up to 2, 5 or 100 either
side of 0, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the edges listed in reverse, each written the other way round: the same coins |
| P3 | the nodes after the root renamed, v to n - v: the coins renamed the same way |
| P4 | every cost doubled: each coin of a subtree of 3 or more times 8, the rest still 1 |
| P5 | no coin negative, a coin of 1 wherever the subtree has fewer than 3 nodes, and no coin below its child's when the child's subtree has 3 or more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, coins 298647497: checksum
350749527, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same trees gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the two smallest never kept | P1 786, P5 320, P6 786 |
| M2 | ★: a negative best product kept as the coin | P1 439, P5 439, P6 439 |
| M3 | merge: the second list's last cost dropped once the first runs out | P1 1629, P2 57, P4 1158, P5 555, P6 1629 |
| M4 | merge: the two smallest times the largest never tried | P1 1116, P5 242, P6 1116 |
| M5 | dfs: only four costs passed up, the third largest dropped | P1 33, P5 33, P6 33 |
| M6 | dfs: a subtree of exactly 3 left at 1 | P1 1032, P4 1040, P5 79, P6 1032 |
| M7 | euler: each subtree's slice one short at its end | P1 1453, P2 1012, P4 1040, P5 216, P6 1453 |
| M8 | euler: a subtree of exactly 3 left at 1 | P1 1032, P4 1040, P5 79, P6 1032 |
| M9 | solution: the costs never sorted | P1 1271, P2 1135, P5 437, P6 1271 |
| M10 | solution: a subtree under 3 given 0 | P1 2000, P4 2000, P5 2000, P6 2000 |

## Benchmarks

The bench draws 20 random trees of 2 * 10^4 nodes, LeetCode's most,
with costs from -10^4 to 10^4, all first, then answers each 10 times by
the ★ arm in all five languages, every coin folded into the checksum.
The C twin keeps each node's list in one buffer with room for its own
cost and five from each child, where the others grow a list per node.
Every implementation prints `20 trees of 20000 nodes, 10 rounds:
checksum 272125353`.

BENCHTAB

## Verification

All five arms print the same output as `coins.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own and the differential checked clean as
written. The Euler arm came with `if !seen[v]`, out of Rust habit; the
check refused the `!` (E0001), and `karac fix` made it `not seen[v]`.

LeetCode's Rust template took 54 `karac fix` edits in one run, the
wrapper included. The nested `fn dfs` was lifted out of the method to
the top level, and `struct Solution {}` came for the `impl`. Every
`Vec<..>` became `Vec[..]`, `vec![vec![]; n]` and `vec![0i64; n]`
became `Vec.filled(..)`, and the two `vec![..]` lists built inside
`dfs` became plain `[..]` literals that still grow by `extend`. The
`&Vec<..>` and `&mut Vec<i64>` parameters became `ref` and `mut ref`,
with `&g, &cost, &mut ans` at the call becoming `g, cost, mut ans`.
`for &w in &g[u]` and `for e in &edges` became `for .. in ref ..`;
`sort_unstable` became `sort`; `usize::MAX` and `Solution::` took `.`,
and the `|&x|` and `|&y|` lost their `&`. The `let (a, b) = (e[0] as
usize, e[1] as usize)` and the `if m < 3 { 1 } else { .. }` passed as
written.
