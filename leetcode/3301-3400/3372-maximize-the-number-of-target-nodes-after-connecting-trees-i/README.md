# 3372. Maximize the Number of Target Nodes After Connecting Trees I

There are two trees, of `n` and `m` nodes, given as `edges1` and
`edges2`, and an integer `k`. A node is a target of another when the
path between them has at most `k` edges; a node is its own target. For
each node `i` of the first tree, join the two trees by one edge of any
choice, and return the most targets `i` can have; each query starts
from the trees as given.

```
edges1 = [[0,1],[0,2],[2,3],[2,4]], edges2 = [[0,1],[0,2],[0,3],[2,7],[1,4],[4,5],[4,6]], k = 2  ->  [9,7,9,8,8]
edges1 = [[0,1],[0,2],[0,3],[0,4]], edges2 = [[0,1],[1,2],[2,3]], k = 1                          ->  [6,3,3,3,3]
```

**Constraints:** `2 <= n, m <= 1000`, `edges1.length == n - 1`,
`edges2.length == m - 1`, both form trees, `0 <= k <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `targets.kara` ★ | the new edge best runs from `i` itself, so `i` gains the count, within `k - 1`, of the best node of the second tree, the same for every `i`; each count by a breadth-first walk from a queue in a `Vec` with a head index, stopping at nodes as far as the reach, the count the queue's length. O(n^2 + m^2) |
| `targets_recursive.kara` | each count by recursion: a node and, while reach is left, the count from each neighbour but the one it came from, with one less reach, through `filter(..).map(..).sum()`. O(n^2 + m^2) |
| `targets_levels.kara` | each count by levels: the frontier kept as a `Vec` of (node, came-from) pairs, the next one built from it, for as many steps as the reach allows or until it runs out; every node's count collected in one pass. O(n^2 + m^2) |
| `targets_walker.kara` | a `struct Tree` holding its neighbour lists, with `new`, `size` and a `within` method walking depth first on an explicit stack of (node, came-from, depth). O(n^2 + m^2) |
| `targets_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `build` closure making `Vec<Vec<usize>>` lists, a `bfs` function nested in the method over a `VecDeque<(usize, i32)>` with a `seen` vector, and `(0..m).map(..).max().unwrap_or(0)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`k` of 0, two single edges, and a path joined to a star with `k`
of 2), on one line; then 1000 nodes in each tree, the constraints' most
(random trees with `k` of 3, paths with `k` of 1000, and stars with `k`
of 1), each folded into a sum and a checksum, on one line; then 2000
random pairs of trees of 2 to 30 nodes, `k` from 0 to 6, folded into a
sum and a checksum. `targets.py` mirrors the ★ arm, and its output is
byte-identical.

```
[[9, 7, 9, 8, 8], [6, 3, 3, 3, 3], [1, 1, 1], [3, 3], [7, 8, 9, 8, 7]]
[(64908, 871523171), (2000000, 539729570), (3998, 635156457)]
2000 random pairs: sum 594040, checksum 681274475
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each node of the first tree, every way to join the
two trees by one edge tried, the joined graph built whole, the nodes
within `k` of that node counted by relaxing distances until nothing
changes, and the most kept. It draws 2000 random pairs of trees of 2 to
6 nodes, `k` from 0 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | each from 1 to `n + m`; with `k` of 0, every one 1 |
| P3 | the first tree's node `v` renamed `n - 1 - v`: the answers reversed |
| P4 | `k` one more: no answer less |
| P5 | the edges listed in reverse, each with its ends swapped: the same answers |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 pairs, sum 49447: checksum 57946587, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same pairs, every joining edge tried, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the walk going one step past the reach | P1 1026, P2 2000, P6 1026 |
| M2 | ★: the second tree counted within k, not k - 1 | P1 859, P2 2000, P6 859 |
| M3 | recursive: a node at the edge of the reach not counted | P1 1349, P2 2000, P6 1349 |
| M4 | recursive: the worst node of the second tree kept, not the best | P1 1657, P6 1657 |
| M5 | levels: one step fewer taken | P1 1006, P6 1006 |
| M6 | levels: only the last level counted | P1 1657, P4 276, P6 1657 |
| M7 | walker: the depth never growing, so the whole tree counted | P1 612, P6 612 |
| M8 | walker: the tree's last node left out | P1 2000, P3 526, P6 2000 |
| M9 | solution: the start never marked seen | P1 1319, P2 1143, P6 1319 |
| M10 | solution: the worst node of the second tree kept, not the best | P1 487, P6 487 |

## Benchmarks

The bench runs the ★ arm on two random trees of 1000 nodes, the
constraints' most, drawn once; then 20 rounds, the r-th answering with
`k = 2 + r`, so the later rounds walk most of each tree from every
node, in all five languages. Every implementation prints `20 rounds
over 1000 and 1000 nodes: sum 26142098, checksum 248487404`. Kāra, Rust
and Go keep each node's neighbours in a growable vector of their own,
as the ★ arm does, and each walk allocates its distances and queue; C
keeps the neighbours as slices of one block it sizes by counting first,
and each walk mallocs and frees its distances and queue.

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

Three arms of my own checked clean as written: `(0..second.len())
.map(|v| within(second, v, k - 1)).max().unwrap()`, a queue from
`[start].to_vec()` read through a head index, a recursive `1 +
near[u].iter().filter(|v| v != from).map(..).sum()`, a `struct Tree`
with methods on `self`, and `while let Some((u, from, depth)) =
stack.pop()`. The levels arm, written `let best = counts(..).iter()
.max().unwrap();`, drew E0200: the maximum is a reference into the
vector `counts` returns, which is dropped at the end of the statement,
as in Rust (E0716); there is no fix, and it is written `into_iter()`.
In the differential, a closure written `|edges: ref Vec[Vec[i64]]| ->
Vec[Vec[i64]] { .. }` drew E0001, Kāra's closures not declaring a
return type, and `karac fix` moved the type to the binding, `let flip:
Fn(ref Vec[Vec[i64]]) -> Vec[Vec[i64]] = |edges| { .. }`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 55 fixes; a second run found nothing left. `use
std::collections::VecDeque;` was removed; the `fn bfs` nested in the
method was moved out to the top level; `struct Solution {}` was added;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`; the `build` closure's `->
Vec<Vec<usize>>` was dropped and its `&Vec<Vec<i32>>` parameter became
`ref Vec[Vec[i32]]`; `vec![vec![]; n]` and `vec![false; g.len()]`
became `Vec.filled(..)`; the `as usize` casts became `as i64`, and
`bfs`'s `&Vec<Vec<usize>>` and `usize` parameters `ref Vec[Vec[i64]]`
and `i64`; `VecDeque::new()` became `VecDeque.new()`; `for &v in
&g[u]` became `for v in ref g[u]`; `!seen[v]` became `not seen[v]`;
`build(&edges1)` and `bfs(&g2, ..)` lost their `&`; and in the glue
`&Vec<Vec<i64>>` became `ref`, `|&x|` lost its `&` and `Solution::`
became `Solution.`. `for e in edges` over the closure's borrowed
parameter, `while let Some((u, d)) = q.pop_front()`, `.max()
.unwrap_or(0)` and `.into_iter().map(|x| x as i64)` passed as written.
