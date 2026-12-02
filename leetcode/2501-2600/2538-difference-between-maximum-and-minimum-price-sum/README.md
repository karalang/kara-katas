# 2538. Difference Between Maximum and Minimum Price Sum

There exists an undirected and initially unrooted tree with `n` nodes
indexed from `0` to `n - 1`. You are given the integer `n` and a 2D
integer array `edges` of length `n - 1`, where `edges[i] = [ai, bi]`
indicates that there is an edge between nodes `ai` and `bi` in the tree.

Each node has an associated price. You are given an integer array
`price`, where `price[i]` is the price of the `i`th node.

The **price sum** of a given path is the sum of the prices of all nodes
lying on that path.

The tree can be rooted at any node `root` of your choice. The incurred
**cost** after choosing `root` is the difference between the maximum
and minimum price sum amongst all paths starting at `root`.

Return the **maximum** possible **cost** amongst all possible root
choices.

```
n = 6, edges = [[0,1],[1,2],[1,3],[3,4],[3,5]], price = [9,8,7,6,10,5]  ->  24
n = 3, edges = [[0,1],[1,2]], price = [1,1,1]                           ->  2
```

**Constraints:** `1 <= n <= 10^5`; `edges.length == n - 1`;
`0 <= ai, bi <= n - 1`; `edges` represents a valid tree;
`price.length == n`; `1 <= price[i] <= 10^5`.

## Approaches

Every price is positive, so a root's cheapest path is the root alone,
and its cost is its dearest path less its own price. The answer is the
dearest path in the tree with the price of one of its ends left out.

| file | mechanism |
|---|---|
| `price.kara` ★ | one pass up a breadth-first order, children before parents: each node keeps its dearest path down with the far end's price and without it, and an earlier branch's path joined with a child's, one with its end and one without, is a candidate. O(n) |
| `price_reroot.kara` | rerooting: a pass up gives each node its dearest path down, a pass down the dearest path that leaves it through its parent, from the parent's best two branches; a root's cost is the dearer of the two less its price. O(n) |
| `price_naive.kara` | the statement as written: every node tried as the root, its dearest path a walk of the whole tree with a stack. O(n^2) |
| `price_rec.kara` | recursion: the ★ arm's pass as a depth-first recursion returning a node's two dearest paths and raising the best join through a `mut ref`; as deep as the tree |
| `price_iter.kara` | iterators: the adjacency lists a `fold` over the edges, the breadth-first order grown by `extend` with a `filter` of the children, and each node's two paths a `fold` over its children that carries the best join |
| `price_solution.kara` | LeetCode's Rust template: an `i32`, `Vec<Vec<i32>>` and `Vec<i32>` in, `i64` out; the ★ arm's join as a recursive `fn dfs` nested in the method, over `Vec<Vec<usize>>` lists; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one node, two, a star, and a path whose two ends cost 10^5,
100002); then 2000 random trees of 1 to 8 nodes with prices to 10, and
20 of 1 to 1000 nodes with prices to 10^5, as a total and a checksum.
`price.py` mirrors the ★ arm and its output is byte-identical, and the
mirror was checked on 3000 random trees of 1 to 8 nodes against a
reading of the statement that roots the tree at every node and walks
every path from it, and the two agreed on every case. The random trees
hang each node on an earlier one, so the recursion is shallow; the
bench takes trees of 10^5 nodes.

## Check and fix

`check` reported nothing on the ★, reroot, naive and rec arms as first
written.

The iter arm's first `fold` took its accumulator as `|adj:
Vec[Vec[i64]], e|`, rebound it `let mut adj = adj;`, pushed both ends
of the edge and handed it back. An annotated bare closure parameter
borrows (design.md § Parameter modes), so `check` reported three
errors: the two `.push` writes into a borrowed place (E0517) and the
tail giving the borrowed accumulator away (E0200). Each error's fix is
`own` on the parameter. But the tail's error was re-reported by the
explanation for a closure that hands back an item it was lent, which
put `.clone()` in place of `own`, and `karac fix` applied both edits.
The arm then checked and ran right, but copied the whole adjacency list
at every edge, which made a quadratic `fold`. That was kara
B-2026-12-02-221, fixed in the compiler: the tail now keeps its `own`
edit. `karac fix` writes `|adj: own Vec[Vec[i64]], e|`, one edit, and a
second call finds nothing.

The template wrote `struct Solution;`, `Vec<Vec<i32>>`, `Vec<i32>`,
`vec![vec![]; n]`, `usize` indices and a `usize::MAX` sentinel, `&`
arguments, `&mut best`, `for &c in &adj[v]`, `0i64` literals, `vec![..]`
in the adapter and a `Solution::max_output` call, with `fn dfs` nested
in the method. `check` reports 19 errors and `karac fix` carries the
arm in one call, reporting 47 edits: it moves `dfs` to the top level,
writes its parameters `ref Vec[Vec[i64]]`, `ref Vec[i32]` and `mut ref
i64`, turns the `usize` indices into `i64` with `i64.MAX` as the
sentinel, and drops the `as i64` on `price[v]`, which widens on its
own. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every node tried as the root, and the dearest path from it
found by a recursion over the whole tree. It checks 300 random trees of
1 to 9 nodes with prices to 10, then 50 paths and 50 stars of the same
sizes, each edge written either way round; all are drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the nodes renumbered: the same answer |
| P3 | each edge written backwards, and the edges in reverse order: the same answer |
| P4 | a leaf dearer than the whole tree hung on node 0: its price, plus the dearest path that ends at node 0 less the price of its start |
| P5 | one node: 0; more: at least the dearest price, at most the sum of the prices less the cheapest |
| P6 | each arm agrees with at least three of the other five |

The renumbering sends node `v` to `(5v + 3) mod n` when `n` is not a
multiple of 5, and to `n - 1 - v` when it is. With a leaf dearer than
the rest of the tree, every root's dearest path runs to the leaf, so
the best root is the far end of the dearest path into node 0, and P4's
answer is computed in the harness by one walk from node 0. The
differential prints `400 cases, total 7484: checksum 421479511, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the join checked after the child is folded in | P1 268, P2 267, P4 37, P5 181, P6 268 |
| M4 | ★: the nodes walked parents first | P1 339, P2 104, P4 400, P5 138, P6 339 |
| M5 | ★: a node alone counts its price | P1 37, P5 37, P6 37 |
| M7 | reroot: the path above counts its node twice | P1 240, P2 252, P4 249, P5 138, P6 240 |
| M8 | reroot: the second deepest branch never kept | P1 46, P2 71, P3 58, P6 46 |
| M10 | reroot: the path up ignores the sibling branches | P1 236, P2 254, P4 363, P6 236 |
| M12 | naive: the root's price not taken off | P1 400, P4 400, P5 192, P6 400 |
| M13 | naive: the dearest path kept from one root to the next | P1 147, P2 121, P4 148, P6 147 |
| M15 | naive: the walk stops at the root's neighbours | P1 314, P4 363, P6 314 |
| M16 | rec: the join of two paths that both keep their ends | P1 261, P2 255, P4 309, P5 25, P6 261 |
| M19 | rec: the path with its end from the last child only | P1 49, P2 50, P3 67, P6 49 |
| M20 | rec: the best only from the last child | P1 55, P2 78, P3 52, P6 55 |
| M21 | iter: the join counts only the child's path without its end | P1 140, P2 127, P3 192, P4 400, P5 28, P6 140 |
| M22 | iter: the node's price added twice to the path without its end | P1 310, P2 189, P3 199, P4 363, P5 191, P6 310 |
| M23 | iter: the path without its end seeded with the node's price | P1 363, P4 400, P5 155, P6 363 |
| M27 | solution: the children after the parent skipped | P1 249, P2 220, P3 249, P4 249, P5 51, P6 249 |
| M30 | solution: the edges read one way only | P2 232 |

P6 kills sixteen of the seventeen and P1 the same sixteen; M30 is
killed by P2 alone. Its random trees hang each node on a smaller one,
so an arm rooted at node 0 that reads each edge from its smaller end
still finds every child, and only the renumbered tree has an edge whose
smaller end is the child. P2 kills thirteen, P4 twelve, P5 ten and P3
six.

The first version of the differential had a property that killed none
of the edits: every price tripled, the answer tripled. Each edit that
miscounts a path miscounts it in proportion. It was replaced by P4, the
dear leaf hung on node 0, which moves the answer by an amount the
harness works out on its own.

Five of the edits were replaced. Four are equivalent: the reroot arm's
tie for the deepest branch taking the second (a branch can match the
deepest but not exceed it), the naive arm's walk adding the price of
the node it left instead of the one it reached (it then sums every path
less its far end, which is the same maximum), the rec arm rooted at
the last node instead of node 0, and the template's root given node 0
as its parent (node 0 is never its own neighbour). One was refused by
`check`: a `!` written for `not` in the iter arm's filter. They became
the edits listed above as M7, M13, M19, M23 and M27.

Fourteen are not kept, and none survives. Six fail exactly as a kept
one: the ★ arm's path without its end starting at the node and the rec
arm's two (M3, M17, M18) as the iter arm's seed (M23); the iter arm's
order walked forwards (M24) as the ★ arm's (M4); its best seeded with
the dearest price (M25) as the ★ arm's node alone (M5); and the ★ arm's
join of the child's path without its end (M1) as the iter arm's (M21).
Two fail exactly as each other: the reroot arm's path up without the
parent's price (M6) and the naive arm's only node 0 tried as the root
(M11). The other six (M9, M14, M26, M28, M29, M31) fail in ways of their
own, in arms that already hold their kept edits.

## Verification

Every arm prints the same output as `price.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.7 s, the naive arm 12.5 s, and the
differential 1.1 s; under `karac __mir-llvm-asan` the arms take 0.4 to
1.5 s and the differential 0.9 s.

## Benchmarks

The bench builds 20 random trees of 10^5 nodes once from its own
generator, each node hung on a random earlier one with prices to 10^5,
then makes 10 passes. Each pass asks every tree, starting at an offset
the checksum so far picks, and folds each answer plus the pass into the
checksum. The bench reads each case as `let (edges, price) = ref
cases[..]`. The bench uses the ★ arm in all five languages, each
building its adjacency lists per call: C with a growable array per
node, Rust's `Vec<Vec<i64>>`, Go's slices and Python's lists. Every
implementation prints `10 passes over 20 trees of 100000 nodes:
checksum 203268423`.

BENCHTAB
