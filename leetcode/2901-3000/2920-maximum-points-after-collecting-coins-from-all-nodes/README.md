# 2920. Maximum Points After Collecting Coins From All Nodes

There exists an undirected tree rooted at node `0` with `n` nodes
labeled from `0` to `n - 1`. You are given a 2D **integer** array
`edges` of length `n - 1`, where `edges[i] = [ai, bi]` indicates that
there is an edge between nodes `ai` and `bi` in the tree. You are also
given a **0-indexed** array `coins` of size `n` where `coins[i]`
indicates the number of coins in the vertex `i`, and an integer `k`.

Starting from the root, you have to collect all the coins such that the
coins at a node can only be collected if the coins of its ancestors
have been already collected.

Coins at `nodei` can be collected in one of the following ways:

- Collect all the coins, but you will get `coins[i] - k` points. If
  `coins[i] - k` is negative then you will lose `abs(coins[i] - k)`
  points.
- Collect all the coins, but you will get `floor(coins[i] / 2)` points.
  If this way is used, then for all the `nodej` present in the subtree
  of `nodei`, `coins[j]` will get reduced to `floor(coins[j] / 2)`.

Return *the **maximum points** you can get after collecting the coins
from **all** the tree nodes.*

```
edges = [[0, 1], [1, 2], [2, 3]], coins = [10, 10, 3, 3], k = 5  ->  11
edges = [[0, 1], [0, 2]],         coins = [8, 4, 4],       k = 0  ->  16
```

**Constraints:** `n == coins.length`; `2 <= n <= 10^5`; `0 <= coins[i]
<= 10^4`; `edges.length == n - 1`; `0 <= edges[i][0], edges[i][1] < n`;
`0 <= k <= 10^4`; `edges` represents a valid tree.

## Approaches

A node's coins are 0 after 14 halvings (`10^4 < 2^14`), so the state is
the node and how many halvings reach it, 0 to 14. With `j` halvings
above it a node either collects `(coins >> j) - k` and passes `j` on,
or collects `coins >> (j + 1)` and passes `j + 1` on, capped at 14.

| file | mechanism |
|---|---|
| `points.kara` ★ | `best[v][j]` for the subtree of `v`, filled bottom up: the tree is put in breadth-first order from the root and walked from the back, so children come before their parent. O(15 n) |
| `points_dfs.kara` | a recursive depth-first walk, each call returning a fixed `Array[i64, 15]` of bests for its subtree, built from the children's arrays added up both ways. O(15 n), one stack frame per level |
| `points_memo.kara` | top down on the pair: `points(v, j)` asks each child for `j` or `j + 1`, memoized in a table of `Option`s; the children lists come from a first walk with an explicit stack and `while let`. O(15 n) states |
| `points_stack.kara` | an explicit post-order with a stack of `(node, parent, done)` tuples, each node pushed back as done above its children; the bests in one flat `Vec` at `v * 15 + j`. O(15 n) |
| `points_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `Vec<Vec<usize>>` adjacency, a recursive `Self::dfs` with a parent and an `i32` memo with -1 for unknown, `usize::MAX` for the root's parent, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; a path of
2000 nodes of 10^4 coins with `k = 10^4`; then a checksum of 2003
random trees, 2000 of 2 to 200 nodes and 3 of 10^5, LeetCode's most,
each a path, a deep tree or a random one, with coins and `k` up to a
bound of 10, 1000 or 10^4. A path of 10^5 is the deepest tree the
constraints allow, and the recursive arms take it under every lane.
`points.py` mirrors the ★ arm and its output is byte-identical.

```
11 16
9995
2003 random trees: checksum 196153225
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of a way for each node tried, the coins
collected root first in breadth-first order on a working copy of
`coins`, the second way halving the copy at every node of the subtree
(found by walking each node's parents up), and the most points kept.
It draws 1800 random trees of 1 to 9 nodes with coins and `k` up to
20, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every node but the root relabelled `n - i`: the same answer |
| P3 | the edges listed backwards, each one turned round: the same answer |
| P4 | `k = 0`: every coin, the sum of `coins` |
| P5 | the answer is at least the first way taken everywhere, at least 0, and at most the sum of `coins` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 trees: checksum 50848946, 54000 checks
over 5 arms: 0 failures` under every lane in Verification, and a Python
dynamic program over the same trees gives the same checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 replaces a first M5 that stored every result
in the slot for no halving. That slot is read only by the call that
first fills it, so every other state was computed afresh: the edit cost
the memo its hits and changed no answer.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a halving not passed down | P1 1273, P6 1273 |
| M2 | ★: the root read as halved once | P1 1777, P4 1786, P5 783, P6 1777 |
| M3 | dfs: the children's halved bests read unhalved | P1 1273, P6 1273 |
| M4 | dfs: the second way keeps the node's coins whole | P1 1701, P6 1701 |
| M5 | memo: a deeper halving read from the slot for one | P1 569, P6 569 |
| M6 | memo: no child ever recorded | P1 1579, P4 1612, P5 690, P6 1579 |
| M7 | stack: a node never pushed back to finish | P1 1777, P4 1786, P5 863, P6 1777 |
| M8 | stack: only the first way taken | P1 1428, P5 915, P6 1428 |
| M9 | solution: a halving passed down only from the top | P1 569, P6 569 |
| M10 | solution: only the first way remembered | P1 1428, P5 915, P6 1428 |

## Benchmarks

The bench draws 6 trees of 10^5 nodes, LeetCode's most, two each of
paths, deep trees and random trees, coins and `k` up to 10^4, all
first, then answers each twice by the ★ arm in all five languages; the
C mirror keeps its adjacency in compressed rows. Every implementation
prints `6 trees of 100000, 2 rounds: checksum 718105693`.

BENCHTAB

## Verification

All five arms print the same output as `points.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The dfs arm returns
a fixed `Array` by value from every call, 10^5 deep on a path.

LeetCode's Rust template took 44 `karac fix` edits in one run, the
wrapper included. Unlike kata 2915's, it kept its `usize`s: the
`usize` parameters, the `as usize` on the edge ends and `usize::MAX`
(now `usize.MAX`) all stayed. The borrowed parameters
`&Vec<Vec<usize>>` and `&Vec<i32>` became `ref Vec[..]` rather than
bare ones, `&mut Vec<Vec<i32>>` became `mut ref`, `for e in &edges` and
`for &v in &g[u]` became `for .. in ref ..`, and the calls passing
`&g, &coins, &mut memo` became `g, coins, mut memo`. `vec![vec![]; n]`
became `Vec.filled(n, Vec.new())`, `Self::` became `Solution.`, and
`struct Solution {}` came for the `impl`.
