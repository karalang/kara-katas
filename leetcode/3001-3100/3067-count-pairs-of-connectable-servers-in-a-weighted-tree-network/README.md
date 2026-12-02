# 3067. Count Pairs of Connectable Servers in a Weighted Tree Network

You are given an unrooted weighted tree with `n` vertices representing
servers numbered from `0` to `n - 1`, an array `edges` where `edges[i]
= [ai, bi, weighti]` represents a bidirectional edge between vertices
`ai` and `bi` of weight `weighti`. You are also given an integer
`signalSpeed`.

Two servers `a` and `b` are **connectable** through a server `c` if:

- `a < b`, `a != c` and `b != c`.
- The distance from `c` to `a` is divisible by `signalSpeed`.
- The distance from `c` to `b` is divisible by `signalSpeed`.
- The path from `c` to `b` and the path from `c` to `a` do not share any
  edges.

Return *an integer array* `count` *of length* `n` *where* `count[i]`
*is the **number** of server pairs that are **connectable** through*
*the server* `i`.

```
edges = [[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], signalSpeed = 1
    ->  [0, 4, 6, 6, 4, 0]
edges = [[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], signalSpeed = 3
    ->  [2, 0, 0, 0, 0, 0, 2]
```

**Constraints:** `2 <= n <= 1000`; `edges.length == n - 1`; `1 <=
weighti <= 10^6`; `1 <= signalSpeed <= 10^6`; the edges form a valid
tree.

## Approaches

Two paths from c share no edge exactly when they leave c by different
neighbours, so every arm counts, for each neighbour's side of the tree,
the servers there at a distance divisible by the speed, and pairs the
sides.

| file | mechanism |
|---|---|
| `servers.kara` ★ | for each centre, a stack walk into each side, carrying parent and distance; each side's count is multiplied by the running sum of the sides before it. O(n^2) |
| `servers_recursive.kara` | a recursive function counts a side; the pairs build up from the counts as in the ★ arm, inside a `map` over the centres. O(n^2) time, O(n) stack |
| `servers_bfs.kara` | one `VecDeque` walk from each centre over the whole tree, each server tagged with the side it was reached through; the pairs come at once as (S^2 - the sum of the squares) / 2 for a total S. O(n^2) |
| `servers_rooted.kara` | the tree rooted at each centre by a stack walk recording parent, distance and order; read back in reverse, each server adds its hits to its parent's subtree count, and the centre's children's counts are paired. O(n^2) |
| `servers_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![]; n]` adjacency of `(usize, i32)`, a nested recursive `fn dfs` counting a side, and the pairs from a running sum, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 1000
servers, LeetCode's most, in a path and in a star, every weight 1 and
speed 1, as the sum of the counts and a checksum over them; then the
total and a checksum over 2000 random trees of 2 to 40 servers, each
joined to an earlier one, weights from 1 up to 3, 10 or 10^6 and speed
from 1 up to 2, 5 or 10^6. `servers.py` mirrors the ★ arm and its
output is byte-identical.

```
[0, 4, 6, 6, 4, 0] [2, 0, 0, 0, 0, 0, 2]
path 166167000 479876941, star 498501 973755680
2000 random trees: 564575 pairs, checksum 958817246
```

The path's sum is c * (999 - c) over every c, 166167000, and the
star's is the centre's 999 * 998 / 2, 498501.

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each server c, the tree rooted at c by repeated
passes over the edge list, then every pair a < b of other servers with
both distances divisible by the speed, each path from c taken as the
servers it runs through, and the pair counted when the two paths share
no server, which in a tree rooted at c is when they share no edge. It
draws 2000 random trees of 2 to 9 servers, each joined to an earlier
one, weights from 1 up to 2, 5 or 20 and speed from 1 up to 2, 3 or 7,
all before any arm answers.

| | property |
|---|---|
| P1 | the counts are the literal reading's |
| P2 | every server v renamed n - 1 - v: the counts reversed |
| P3 | every weight and the speed tripled: the same counts |
| P4 | every weight times the speed: the counts at speed 1 |
| P5 | n counts, none negative, and 0 for a server with one neighbour |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, 16248 pairs: checksum 766122561,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading that tags each server with the
first step from c gives the same total and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the side just before met | P1 718, P6 718 |
| M2 | ★: each side entered at distance 0 | P1 1154, P6 1154 |
| M3 | recursive: weights past the first edge ignored | P1 654, P6 654 |
| M4 | recursive: every server on a side counted | P1 1154, P6 1154 |
| M5 | bfs: the counts summed, not squared | P1 1452, P5 1431, P6 1452 |
| M6 | bfs: a side's first server left unmarked | P1 971, P6 971 |
| M7 | rooted: each child adds one, not its subtree's count | P1 1098, P6 1098 |
| M8 | rooted: a distance only the last edge's weight | P1 547, P6 547 |
| M9 | solution: each side entered at distance 0 | P1 1154, P6 1154 |
| M10 | solution: the centre paired with each server too | P1 1815, P5 1803, P6 1815 |

## Benchmarks

The bench builds 20 random trees of 1000 servers, LeetCode's most,
each joined to an earlier one with weights up to 1000, all first, then
answers each twice, at speed 2 and 3, by the ★ arm in all five
languages, every count folded into the checksum. Rust, Go and C reuse
one stack across the walks, and C holds the adjacency in compressed
rows. Every implementation prints `20 trees of 1000 servers, 2 rounds:
checksum 472008041`.

BENCHTAB

## Verification

All five arms print the same output as `servers.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: tuple patterns over
an adjacency `Vec[Vec[(i64, i64)]]`, `for (next, w) in adj[v].iter()`
and `for (side, (first, weight)) in adj[c].iter().enumerate()`, binding
copies; `while let Some((v, parent, dist)) = stack.pop()`; and `|k| k *
k` over a `Vec[i64]`'s `iter()`.

The differential's literal reading first wrote a closure `|a: i64| ->
Vec[i64] { .. }`. The check refused it (E0001): a Kāra closure does not
declare its return type, which is inferred from the body, and it named
the fix, so the `-> Vec[i64]` went.

LeetCode's Rust template took 40 `karac fix` edits in one run, the glue
included: the nested `fn dfs` was hoisted to the top level, its
`&Vec<Vec<(usize, i32)>>` becoming `ref Vec[Vec[(i64, i32)]]` and its
`usize` parameters `i64`, with `let mut cnt: i32` annotated;
`struct Solution {}` came for the `impl`; `vec![vec![]; n]` became
`Vec.filled(n, Vec.new())` and `vec![0; n]` became `Vec.filled(n,
0i32)`, with `let mut s: i32` annotated to match; `for e in &edges`
and `for &(b, w) in &g[a]` became `for e in ref edges` and `for (b, w)
in ref g[a]`; `e[0] as usize` became `e[0] as i64`; and in the glue
`|&x| x as i32` became `|x| x as i32`.
