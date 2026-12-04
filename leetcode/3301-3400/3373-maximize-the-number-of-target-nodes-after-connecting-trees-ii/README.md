# 3373. Maximize the Number of Target Nodes After Connecting Trees II

There are two trees, of `n` and `m` nodes, given as `edges1` and
`edges2`. A node is a target of another when the path between them has
an even number of edges; a node is its own target. For each node `i` of
the first tree, join the two trees by one edge of any choice, and
return the most targets `i` can have; each query starts from the trees
as given.

```
edges1 = [[0,1],[0,2],[2,3],[2,4]], edges2 = [[0,1],[0,2],[0,3],[2,7],[1,4],[4,5],[4,6]]  ->  [8,7,7,8,8]
edges1 = [[0,1],[0,2],[0,3],[0,4]], edges2 = [[0,1],[1,2],[2,3]]                          ->  [3,6,6,6,6]
```

**Constraints:** `2 <= n, m <= 10^5`, `edges1.length == n - 1`,
`edges2.length == m - 1`, both form trees.

## Approaches

| file | mechanism |
|---|---|
| `targets.kara` ★ | two nodes are targets of each other exactly when their depths have the same parity, so each tree splits in two; node `i` has its own class's count in the first tree, and, joined to the right node of the second, the larger of that tree's two counts. Both trees coloured by a breadth-first walk from node 0 over a `VecDeque`, the counts in an `Array[i64, 2]`. O(n + m) |
| `targets_stack.kara` | the same split, each tree coloured depth first from an explicit stack of (node, came-from, odd) entries, a node's colour kept as a `bool` and the two classes counted as they are reached. O(n + m) |
| `targets_levels.kara` | the same split, counted level by level: the frontier of (node, came-from) pairs walked out from node 0, each level's size added to the even or the odd total, the next frontier built with `extend` over a filtered map. O(n + m) |
| `targets_unionfind.kara` | no walk at all: a `struct Parity` union-find that keeps each node's parity against its parent, every edge joining two nodes of opposite parity; a node's parity against its root, found with the path compressed, is its colour. O((n + m) α) |
| `targets_solution.kara` | a Rust solution as LeetCode's Rust users write it: `build` and a recursive `dfs` nested in the method, colouring into a `Vec<usize>` and counting into a `[i32; 2]`, the parent `usize::MAX` at the root; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (two single edges, a path joined to a star, and a star joined to a
path), on one line; then `10^5` nodes in each tree, the constraints'
most (random trees, a path joined to a star, and a path listed from its
far end joined to a random tree), each folded into a sum and a
checksum, on one line; then 2000 random pairs of trees of 2 to 30
nodes, folded into a sum and a checksum. `targets.py` mirrors the ★
arm, and its output is byte-identical.

```
[[8, 7, 7, 8, 8], [3, 6, 6, 6, 6], [2, 2], [6, 5, 6, 5, 6], [4, 6, 6, 6]]
[(10000311552, 818791084), (14999900000, 229197047), (10007600000, 899840162)]
2000 random pairs: sum 620482, checksum 163091883
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each node of the first tree, every way to join the
two trees by one edge tried, the joined graph built whole, distances
from that node found by relaxing until nothing changes, the nodes at an
even distance counted, and the most kept. It draws 2000 random pairs of
trees of 2 to 7 nodes, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | each from `1 + ceil(m / 2)` to `n + m` |
| P3 | the first tree's node `v` renamed `n - 1 - v`: the answers reversed |
| P4 | the two ends of every edge of the first tree: the same total for every edge |
| P5 | the edges listed in reverse, each with its ends swapped: the same answers |
| P6 | each arm agrees with at least three of the other four |

P4 holds because the two ends of an edge are always of opposite
classes. It prints `2000 pairs, sum 47989: checksum 220271208, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same pairs, every joining edge tried, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the second tree's smaller class taken, not its larger | P1 1259, P2 552, P6 1259 |
| M2 | ★: a node given the other colour's count | P1 1268, P6 1268 |
| M3 | stack: a child given its parent's colour | P1 2000, P6 2000 |
| M4 | stack: the evens and odds swapped in the answer | P1 1268, P6 1268 |
| M5 | levels: each level counted as one node | P1 1802, P2 902, P3 1197, P6 1802 |
| M6 | levels: every level written with parity 0 | P1 1268, P3 622, P6 1268 |
| M7 | unionfind: an edge joining nodes of the same parity | P1 2000, P6 2000 |
| M8 | unionfind: the compressed parity not accumulated | P1 1339, P4 1016, P5 1761, P6 1339 |
| M9 | solution: the colour not flipped going down | P1 2000, P6 2000 |
| M10 | solution: the first tree's counts used for the second | P1 1512, P2 521, P6 1512 |

## Benchmarks

The bench runs the ★ arm on two random trees of `10^5` nodes, the
constraints' most, drawn once; then 12 rounds, the r-th hanging one
node of each tree from a new parent and answering again, in all five
languages. Every implementation prints `12 rounds over 100000 and
100000 nodes: sum 120004832620, checksum 343512577`. Kāra, Rust and Go
keep each node's neighbours in a growable vector of their own, as the ★
arm does; Kāra and Rust walk from a `VecDeque`, Go from a slice it
takes from the front. C keeps the neighbours as slices of one block it
sizes by counting first, and its queue is an array with a head index.

BENCHTAB

## Verification

All five arms print the same output as `targets.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Two arms of my own checked clean as written: a stack of `(i64, i64,
bool)` popped by `while let Some((u, from, here))`, `not here` pushed
for a child, `if o { odds } else { evens } + best` inside a `map`,
`next.extend(near[u].iter().filter(|v| v != from).map(|v| (v, u)))`,
and `by_levels(edges2).1.into_iter().max().unwrap()` on a tuple the
call returns. The ★ arm wrote its counts as `let mut counts = [0, 0];`
and returned them as an `Array[i64, 2]`; that drew E0200, a list
literal with no type given being a `Vec`, and `karac fix` wrote `let
mut counts: Array[i64, 2] = [0, 0];`. The union-find arm wrote its
writing methods as `fn find(mut self, ..)`, which drew E0001 for both,
and `karac fix` wrote `mut ref self`, with the same rewrite of its
counts. Its `Parity { parent: (0..n).collect(), flip: Vec.filled(n, 0)
}`, `for node in path.iter().rev()` writing through `self`, and
`(0..n).map(|v| sets.find(v).1).collect()`, a closure calling a method
that writes the set it captured, passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 66 fixes; a second run found nothing left. `use
std::cmp::max;` was removed; the `fn build` and `fn dfs` nested in the
method were moved out to the top level; `struct Solution {}` was added;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `vec![vec![]; n]` and `vec![0;
g1.len()]` became `Vec.filled(..)`; the `&Vec<Vec<usize>>`, `&mut
Vec<usize>` and `&mut [i32; 2]` parameters became `ref
Vec[Vec[usize]]`, `mut ref Vec[usize]` and `mut ref Array[i32, 2]`, and
the arguments `&mut c1` `mut c1`; `for &v in &g[u]` became `for v in ref
g[u]`; `usize::MAX` became `usize.MAX`; `build(&edges1)` and `dfs(&g1,
..)` lost their `&`; `|&c|` lost its `&`; and in the glue
`&Vec<Vec<i64>>` became `ref`, `|&x|` lost its `&` and `Solution::`
became `Solution.`. `[0i32; 2]`, the `as usize` casts, `c ^ 1`, a
recursion `10^5` deep on the path, and `max(cnt2[0], cnt2[1])` passed
as written.
