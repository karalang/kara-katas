# 1857. Largest Color Value in a Directed Graph

There is a directed graph of `n` colored nodes and `m` edges. The nodes
are numbered from `0` to `n - 1`. You are given a string `colors` where
`colors[i]` is a lowercase English letter representing the color of the
`i`th node in this graph (0-indexed). You are also given a 2D array
`edges` where `edges[j] = [aj, bj]` indicates that there is a directed
edge from node `aj` to node `bj`. A valid path in the graph is a
sequence of nodes `x1 -> x2 -> x3 -> ... -> xk` such that there is a
directed edge from `xi` to `xi+1` for every `1 <= i < k`. The color
value of the path is the number of nodes that are colored the most
frequently occurring color along that path. Return the largest color
value of any valid path in the given graph, or `-1` if the graph
contains a cycle.

```
colors = "abaca", edges = [[0,1],[0,2],[2,3],[3,4]]    ->  3
colors = "a", edges = [[0,0]]                          ->  -1
```

**Constraints:** `n == colors.length`, `m == edges.length`, `1 <= n <=
10^5`, `0 <= m <= 10^5`, `colors` consists of lowercase English letters,
`0 <= aj, bj < n`.

The arms are `fn largest_path_value(colors: String, edges:
Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `largest_path_value.kara` ★ | Kahn's topological order from a `VecDeque`, each node carrying, for each of the 26 colors, the most nodes of that color on any path ending at it, handed on along every edge out; a node the order never frees lies on a cycle or after one, and the answer is then -1. O((n + m) * 26) |
| `largest_path_value_dfs.kara` | a walk depth first with an explicit stack of nodes and how many of their edges are walked, each node not yet reached, on the walk's path, or finished; an edge to a node on the path is a cycle, and a finished node holds, for each color, the most nodes of it on any path starting there. O((n + m) * 26) |
| `largest_path_value_letter.kara` | one topological order, found once by freeing nodes onto a growing list, then one pass along it for each letter that appears, each node holding the most nodes of that letter on any path ending at it. O((n + m) * 26) |
| `largest_path_value_reverse.kara` | the nodes peeled from the sinks back, last in first out, along the edges reversed, each holding, for each color, the most nodes of it on any path starting there, in one flat list of 26 to a node. O((n + m) * 26) |
| `largest_path_value_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm over `usize` nodes, the counts in `[i32; 26]` arrays), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`3 -1`); six
edges, one node, no edges, a chain of one color, a diamond, a cycle away
from the longest path, and the same edge twice (`1 1 4 2 -1 2`); the
constraints' most, a chain of 10^5 nodes of one color, 10^5 nodes of
random colors with 10^5 random edges from a lower node to a higher, and
the same chain closed into a cycle (`the most: 100000 4 -1`); and 3000
random cases of 1 to 8 nodes of 4 colors and up to 10 edges, every other
case with each edge from a lower node to a higher (`3000 random cases:
checksum 555821182`). `largest_path_value.py` mirrors the ★ arm, and its
output is byte-identical. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm checks clean as first written. The harness was
first written with `flat.chunks(2).map(...)`, which `karac check`
refuses (E0236), and `karac fix` added the `.into_iter()`; with
`char.from_u32(...)`, refused (E0236), which `karac fix` made
`char.try_from(...).ok()`; and with a `.clone()` on a string the call
only borrows, which `karac fix` dropped. The Rust solution takes 18
fixes by `karac fix`'s count, and its diff is: `use
std::collections::VecDeque;` swapped for `struct Solution {}`;
`Vec<Vec<i32>>` to `Vec[Vec[i32]]`; `colors.as_bytes()` to
`colors.bytes()`; `vec![vec![]; n]` and `vec![0; n]` to `Vec.filled(n,
Vec.new())` and `Vec.filled(n, 0)`; `vec![[0; 26]; n]` to `Vec.filled(n,
[0i32; 26])`; `VecDeque::new()` to `VecDeque.new()`; `for e in &edges`
and `for &v in &graph[u]` to `for e in ref edges` and `for v in ref
graph[u]`; `let mut ans = 0;` to `let mut ans: i32 = 0;`; and in the
harness, `Solution::` to `Solution.` and an `as i64` dropped. The
solution takes `i32` edges and gives an `i32`, so its harness narrows
each edge. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: -1 if some node reaches itself along one or more edges, and
otherwise every path from every node walked, the most frequent color on
each counted, and the largest count. It runs 2000 random cases shaped as
the harness's, each with a random renaming of the nodes for P2 and one
more edge, anywhere, for P5. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the nodes renamed give the same answer |
| P3 | the colors renamed, `a` to `z`, `b` to `y` and so on, give the same answer |
| P4 | every edge listed twice gives the same answer, which is -1 or from 1 to `n` |
| P5 | one more edge keeps a -1, and otherwise gives -1 or no less |
| P6 | the ★ arm's answer |

The one fix it needed was `karac fix` making the extra edge's parameter
`own`, as the case pushes it onto a copy of the edges. All 60,000 checks
pass on every arm: `2000 cases: checksum 788238653, 60000 checks over 5
arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build`
and `karac __mir-llvm-run`. Python, over the same cases, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. M5 and M7 touch only the colors past `d`, which the
random cases never use, so only P3's renaming, which moves them to the
far end of the alphabet, catches them.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a node's counts set from the last node before it, not the most of all of them | P1 55, P2 30, P5 11, P6 220 |
| M2 | ★: a cycle never reported | P1 736, P4 356, P5 435, P6 2944 |
| M3 | dfs: an edge from a node to itself not taken as a cycle | P1 430, P6 430 |
| M4 | dfs: every other edge out of a node skipped | P1 97, P2 31, P4 19, P6 97 |
| M5 | letter: the pass for `z` left out | P3 169 |
| M6 | letter: a node's count set from the last node before it, not the most | P1 55, P2 30, P5 11, P6 55 |
| M7 | reverse: only the first 4 colors handed back along an edge | P3 541 |
| M8 | reverse: a graph where just one node is never peeled taken as having no cycle | P1 258, P4 150, P5 168, P6 258 |
| M9 | solution: the answer set from the last node, not the largest | P1 156, P2 32, P5 27, P6 156 |
| M10 | solution: each node counted twice toward the nodes seen | P1 230, P5 63, P6 230 |

## Benchmarks

The bench builds 10 graphs once, each of 10^5 nodes of random colors and
up to 10^5 random edges from a lower node to a higher, and makes 20
calls of the ★ arm, each call's graph drawn from the checksum so far.
Each call is handed the graph itself, not a copy. It checks clean as
first written. Every implementation prints `20 calls: checksum
706974546`. C groups each call's edges into one array by node, where the
others keep a list for each node, and it keeps the counts in one block
of 26 to a node, as Go does; Kāra and Rust keep a list of 26 for each
node.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.57 s against Rust's 0.86 s (0.86 s with overflow checks on)
and Go's 0.95 s; C, with each call's edges grouped into one array, takes
0.30 s, and Python 11.7 s.
