# 2581. Count Number of Possible Root Nodes

Alice has an undirected tree of `n` nodes labelled `0` to `n - 1`,
given as `edges` where `edges[i] = [a_i, b_i]`. Bob makes guesses about
it: each guess `[u, v]` says `u` is the parent of `v`, and Alice says
only that at least `k` of the guesses are right. Return the number of
nodes that could be the root of the tree.

```
edges = [[0,1],[1,2],[1,3],[4,2]], guesses = [[1,3],[0,1],[1,0],[2,4]], k = 3  ->  3
edges = [[0,1],[1,2],[2,3],[3,4]], guesses = [[1,0],[3,4],[2,1],[3,2]], k = 1  ->  5
```

**Constraints:** `2 <= n <= 10^5`; `1 <= guesses.length <= 10^5`; the
edges form a tree; `u_j` and `v_j` are joined by an edge; the guesses
are unique; `0 <= k <= guesses.length`.

## Approaches

| file | mechanism |
|---|---|
| `roots.kara` ★ | rerooting: the guesses in a `Set`, the tree walked breadth-first from node 0 into an order list, the guesses right with root 0 counted, then each node's count taken from its parent's, less the guess (parent, node) and plus the guess (node, parent), since moving the root across one edge turns only that edge. O(n + g) |
| `roots_sorted.kara` | the same rerooting with the guesses as a sorted `Vec` searched by `binary_search`, and the walk from a `VecDeque`. O(n log g + g log g) |
| `roots_naive.kara` | every node tried as the root: the tree walked from it to find each node's parent, and every guess checked against those parents. O(n (n + g)) |
| `roots_rec.kara` | recursion: one depth-first walk from node 0 counts the guesses right there, and a second hands each child its parent's count with the one edge turned, counting the roots that reach k. As deep as the tree |
| `roots_iter.kara` | iterators: the adjacency `fold`ed from the edges, the walk order grown by `extend`ing each node's unvisited neighbours, and the counts `filter`ed against k. O(n + g) |
| `roots_solution.kara` | LeetCode's Rust template: `Vec<Vec<i32>>` edges and guesses, a `HashSet<(usize, usize)>` of guesses, a `vec![vec![]; n]` adjacency and two passes over a walk from an explicit stack; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and three
more, then 2000 random trees of 2 to 10 nodes and 20 of 2 to 500, each
edge written either way round and guessed one way, the other, both or
neither, with k drawn up to the number of guesses, each set as a total
of the answers and a checksum. The trees stop at 500 nodes, short of
the constraint's 10^5, so that the naive arm's O(n^2) walks finish
under the MIR interpreter. `roots.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against a reading that walks
the tree from every root, on 3000 random trees of 2 to 9 nodes with
shuffled labels, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `use std::collections::HashSet;`, `struct
Solution;`, `vec![vec![]; n]`, `vec![usize::MAX; n]`,
`Vec::with_capacity`, `vec![0usize]`, `vec![0i32; n]`, `for e in
&edges`, `for &v in &g[u]`, `&(p, u)` arguments to `contains` and a
`Solution::` call. `check` reports 17 errors and `karac fix` carries
the arm in one call, reporting 29 edits: the `use` line goes, `HashSet`
becomes `Set`, each `vec![x; n]` becomes `Vec.filled(n, x)` and
`vec![0usize]` becomes `[0usize]`, `::` paths are written with `.`,
`&edges` becomes `ref edges`, the `&` patterns and `&` arguments go,
the struct gets its braces, and the wrapper's `as i64` widening goes.
The `usize` indices stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for every root, each node's distance from it found by
relaxing over the edge list until nothing changes, and a guess (u, v)
right when u and v share an edge and v is one further than u. It checks
400 random trees of 2 to 9 nodes, with the labels shuffled so that node
0 is anywhere in the tree, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every label i written n - 1 - i: the same answer |
| P3 | k = 0: n |
| P4 | k + 1: no more roots |
| P5 | every edge guessed both ways and k = n - 1: n |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 trees, total 1353: checksum 861992939,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: a reversed guess not won on rerooting | P1 143, P2 109, P5 400, P6 143 |
| M5 | ★: each count taken from root 0 | P1 68, P2 83, P6 68 |
| M6 | ★: the first child left out of the root count | P1 84, P2 113, P3 28, P5 400, P6 84 |
| M7 | sorted: the guesses not sorted | P1 151, P2 111, P5 375, P6 151 |
| M8 | sorted: node 1 left out of the root count | P1 84, P2 92, P3 21, P5 400, P6 84 |
| M9 | sorted: the rerooting step signed backwards | P1 164, P2 179, P3 52, P6 164 |
| M12 | naive: only exactly k right counted | P1 208, P3 386, P4 89, P6 208 |
| M15 | naive: the root not marked seen | P1 122, P6 122 |
| M16 | naive: a right guess counted twice | P1 175, P6 175 |
| M17 | rec: only the root's own edges counted | P1 172, P2 125, P3 96, P5 344, P6 172 |
| M18 | rec: a guess lost on rerooting kept | P1 146, P2 108, P6 146 |
| M20 | rec: the moved count not passed down | P1 114, P2 57, P6 114 |
| M22 | iter: the root counted with guesses turned around | P1 152, P2 169, P3 44, P6 152 |
| M24 | iter: the root count started at 0 | P1 230, P2 134, P3 230, P5 400, P6 230 |
| M26 | iter: root 0 never counted | P1 246, P2 57, P3 400, P5 400, P6 246 |
| M28 | solution: the count not carried down | P1 234, P2 123, P3 271, P5 400, P6 234 |
| M30 | solution: only the first child in the root count | P1 190, P2 97, P3 132, P5 362, P6 190 |

P1 and P6 kill all seventeen, P2 fourteen, P3 ten, P5 nine and P4 one.
P4 catches only an arm that is not monotone in k, which only the
naive arm's count of roots with exactly k right is.

Thirty of the first edits were killed and kept their place. One was
replaced: the naive arm's guess read turned around (`parent[u] == v`)
failed exactly as the sorted arm's lookup turned around (M11), and no
first edit failed P4, so it gave way to M12, which counts a root only
when exactly k guesses are right. None crashed or failed differently
under the two backends.

Fourteen are not kept, and none survives. Seven fail exactly as a kept
edit: a guess lost on rerooting kept in the ★ and iter arms (M1, M23,
as M18); the ★ arm's root counted with guesses turned around (M4, as
M22); the naive arm's node 0 never tried as root (M13, as M26); and the
won guess read the wrong way in the rec, iter and template arms (M21,
M25, M29, as M20, the rec arm's moved count not passed down). Seven
fail alike in a group or alone, none as a kept edit: exactly k right
not enough in every arm but the iter one (M3, M10, M14, M19, M27); the
sorted arm's lookup turned around (M11), as the replaced edit did; and
the template's answer starting at 1 (M31).

## Verification

Every arm prints the same output as `roots.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 0.6 s, except the naive arm at 5.9 s,
and the differential 1.6 s; under `karac __mir-llvm-asan` (compile
included) the arms take 0.5 to 0.6 s, except the naive arm at 1.1 s,
and the differential 1.0 s.

## Benchmarks

The bench builds 4 trees of 50000 nodes once from its own generator,
each node v > 0 hung under a node drawn below it and each edge guessed
downward, upward, both ways or not at all, so about 50000 guesses a
tree. It then makes 10 passes. Each pass redraws how one edge of every
tree is guessed, then asks every tree, starting at an offset the
checksum so far picks, with k drawn within 10 of the number of guesses
right with root 0, and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages, each
building the adjacency and the guess set afresh per call: Rust with a
`HashSet`, Go with a `map`, Python with a `set`, and C, which has no
set, with an open-addressed table, its adjacency packed by offset.
Every implementation prints `10 passes over 4 trees of 50000 nodes:
checksum 372040876`.

BENCHTAB
