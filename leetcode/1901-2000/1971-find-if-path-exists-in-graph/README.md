# 1971. Find if Path Exists in Graph

There is a bi-directional graph with `n` vertices, where each vertex is
labeled from `0` to `n - 1` (inclusive). The edges in the graph are
represented as a 2D integer array `edges`, where each `edges[i] = [u_i,
v_i]` denotes a bi-directional edge between vertex `u_i` and vertex
`v_i`. Every vertex pair is connected by at most one edge, and no vertex
has an edge to itself. You want to determine if there is a valid path
that exists from vertex `source` to vertex `destination`. Given `edges`
and the integers `n`, `source`, and `destination`, return `true` if
there is a valid path from `source` to `destination`, or `false`
otherwise.

```
n = 3, edges = [[0,1],[1,2],[2,0]],
source = 0, destination = 2                    ->  true
n = 6, edges = [[0,1],[0,2],[3,5],[5,4],[4,3]],
source = 0, destination = 5                    ->  false
```

**Constraints:** `1 <= n <= 2 * 10^5`; `0 <= edges.length <= 2 * 10^5`;
`edges[i].length == 2`; `0 <= u_i, v_i <= n - 1`; `u_i != v_i`; `0 <=
source, destination <= n - 1`; there are no duplicate edges and no self
edges.

The arms are `fn valid_path(n: i64, edges: Vec[Vec[i64]], source: i64,
destination: i64) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `valid_path.kara` ★ | every edge joins its ends' sets in a union-find with path compression; a path exists when the source and the destination end in one set. O((n + m) α(n)) |
| `valid_path_bfs.kara` | the edges as lists of neighbours, built with `Vec.filled(n, Vec.new())`, and a breadth-first search from the source over a `VecDeque` until it meets the destination. O(n + m) |
| `valid_path_dfs.kara` | the edges, both ways round, sorted into one list of pairs, each node's neighbours a run of it found through offsets, and a depth-first search with a stack. O(n + m log m) |
| `valid_path_map.kara` | the neighbours in a `Map` from each node with an edge, filled through `entry(..).or_insert(..)`, the nodes reached in a `Set`, and the frontier grown a level at a time. O(n + m) |
| `valid_path_solution.kara` | a Rust solution as LeetCode's Rust users write it (lists of `usize` neighbours from `vec![vec![]; n]`, a `VecDeque` breadth-first search), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); five edges, one node, the source the destination with no edges,
two nodes and no edge, one edge, and two triangles with the query across
them (`true true false true false`); the constraints' most, 2 * 10^5
nodes, a path from end to end with its edges shuffled, the same path
with its middle edge taken out, and 2 * 10^5 random edges with four
queries (`the most: true false 3 of 4`); and 3000 random cases of 1 to 8
nodes and up to as many edges (`3000 random cases: 1845 with a path,
checksum 701536858`). `valid_path.py` mirrors the ★ arm, and its output
is byte-identical; Python's literal reading, the nodes reached grown by
any edge with one end reached until nothing changes, agrees with it on
20000 random cases of up to 9 nodes. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, an empty list literal `[]` passed as `Vec[Vec[i64]]`,
`pairs[k].1` and `adjacent.entry(e[0]).or_insert(Vec.new()).push(e[1])`
among them. The Rust solution takes 29 fixes by `karac fix`'s count, and
its diff is: the `use` line dropped and `struct Solution {}` added;
`usize` to `i64`, in `Vec<Vec<usize>>` and every `as usize`, which goes
where the value is an index already (`visited[source as usize]` to
`visited[source]`); `vec![vec![]; n]` and `vec![false; n]` to
`Vec.filled`; `VecDeque::new()` to `VecDeque.new()`; `for e in &edges`
and `for &next in &graph[node]` to `for e in ref edges` and `for next in
ref graph[node]`; `!` to `not`; and in the adapter, `Vec<Vec<i32>>` to
`Vec[Vec[i32]]`, `|&x|` to `|x|` and `Solution::` to `Solution.`. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the nodes a path from the source reaches, grown by any edge
with one end reached until a pass over the edges changes nothing. It
runs 2000 random cases of 1 to 9 nodes and any number of edges they
allow. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the edges turned around and in reverse order give the same answer |
| P3 | the source and the destination swapped give the same answer |
| P4 | the nodes renamed by a random permutation give the same answer |
| P5 | an edge added from the source to the destination makes a path, and every node has a path to itself |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 161195071,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Two edits
drafted first were set aside before any run as equivalent: the ★ arm's
root `a` hung under the edge's second end itself rather than under that
end's root, and the second end's root not looked up at all, which come
to the same thing; either still joins the two sets, as the end lies in
the other set's tree.

| | edit | failures by property |
|---|---|---|
| M1 | ★: an edge's first end, not its root, hung under the other root | P1 118, P2 185, P6 472 |
| M2 | ★: the source's root compared with the destination itself | P1 968, P2 555, P3 401, P5 1033, P6 3872 |
| M3 | bfs: each edge kept one way only | P1 343, P2 492, P3 492, P6 343 |
| M4 | bfs: the source never taken as the destination | P1 646, P5 2000, P6 646 |
| M5 | dfs: each node's run of neighbours counted from one place early | P1 388, P3 468, P4 307, P5 689, P6 388 |
| M6 | dfs: each node's last neighbour never followed | P1 369, P3 320, P4 249, P5 394, P6 369 |
| M7 | map: an edge's second end given itself as a neighbour | P1 343, P2 492, P3 492, P6 343 |
| M8 | map: the destination never added to the frontier | P1 960, P5 1354, P6 960 |
| M9 | solution: an edge's second end given itself as a neighbour | P1 343, P2 492, P3 492, P6 343 |
| M10 | solution: the destination marked as seen in place of the source | P1 960, P5 1354, P6 960 |

## Benchmarks

The bench draws five graphs of 2 * 10^5 nodes and 2 * 10^5 random edges
once, and makes 60 calls of the ★ arm, each on the graph, source and
destination the checksum so far picks. Each language keeps the
union-find in a flat list of its own integers; the edges are Kāra's
`Vec[Vec[i64]]`, Rust's `Vec<Vec<i64>>`, Go's `[][]int64` and Python's
lists of pairs, and C a flat array of pairs. Every implementation prints
`60 calls: checksum 701762026`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.87 s against Rust's 0.66 s (0.69 s with overflow checks
on), C's 0.56 s and Go's 0.83 s; Python takes 17.8 s.
