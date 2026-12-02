# 2646. Minimize the Total Price of the Trips

There exists an undirected and unrooted tree with `n` nodes indexed from
`0` to `n - 1`, given by `edges`. Each node has a price, given by
`price`; the price sum of a path is the sum of the prices of all nodes on
it. `trips[i] = [start, end]` asks for a trip from `start` to `end` by
any path. Before the first trip, you may choose some non-adjacent nodes
and halve their prices. Return the minimum total price sum to perform
all the given trips.

```
n = 4, edges = [[0,1],[1,2],[1,3]], price = [2,2,10,6],
trips = [[0,3],[2,1],[2,3]]                            ->  23
n = 2, edges = [[0,1]], price = [2,2], trips = [[0,0]] ->  1
```

**Constraints:** `1 <= n <= 50`; `edges` is a valid tree;
`price[i]` is even, `1 <= price[i] <= 1000`; `1 <= trips.length <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `price.kara` ★ | each trip's path is found by a depth-first search from its start that reports whether it reached the end, counting every node on the way back; then a depth-first search gives, for each node, the cheapest cost of its subtree with the node at full price or halved, a halved node's children all at full price. O(n t) for t trips |
| `price_climb.kara` | no recursion: a breadth-first search from node 0 gives parents and depths, a trip is walked by moving the deeper end up until the two meet, and the two costs are filled in reverse breadth-first order. O(n t) |
| `price_naive.kara` | read more literally: all distances by Floyd-Warshall, a node on a trip's path when its distances to the two ends add up to theirs, and the halving chosen by a recursion that carries whether the parent was halved and tries both choices, with no table kept. O(n^3 + n t), and up to 2^depth calls |
| `price_rec.kara` | recursion that returns its results: a trip's path is the recursion's `Option[Vec]` answer, and a subtree's (full, halved) pair is a `fold` over its children. Depth: n |
| `price_iter.kara` | iterators: the levels grown with `flat_map` and `filter`, each end's climb to the root by `successors`, the path as the two climbs `take_while` short of where they `find` they meet, and the costs over the order `rev`ersed with `map` and `sum` |
| `price_solution.kara` | LeetCode's Rust template: `i32` and `Vec<Vec<i32>>` in, `vec![vec![]; n]` of `usize`, helper `fn`s in the `impl` called through `Self::`, `&mut Vec<i32>` for the counts, `usize::MAX` for no parent and a closure with a return type; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one node visited twice, a path whose two ends are worth halving, a star
whose leaves are, and a trip that stays put on a dear node), then 2000
random trees of 1 to 8 nodes, each joined to an earlier one, with even
prices up to 20 and 1 to 6 trips, and 3 of 50 nodes with even prices up
to 1000 and 100 trips, as a total of the answers and a checksum.
`price.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that tries every set of nodes
with no two adjacent and prices every trip's path, on 3000 random trees
of 1 to 8 nodes with their labels shuffled, and the two agreed on all of
them.

## Check and fix

`check` flagged none of the ★, climb, naive and rec arms, and `karac
fix` finds nothing on them.

The iter arm first grew each level with a `flat_map` whose closure
returns `adj[v].iter().filter(|u| u != parent[v])`. `check` reports it
(E0235 and E0500: the returned closure captures `parent` by move, so the
`flat_map` could call it only once), and `karac fix` borrows it first,
`let parent_ref = ref parent;`, and reads `parent_ref` in the closure.
The fix also joined the four-line method chain it rewrote into one line
of about 140 columns, which was laid out again by hand.

The template wrote `Vec<Vec<i32>>` and its kin seven times, `vec![vec![];
n]`, `vec![0i32; n]`, `for e in &edges`, `&g`, `&mut cnt`, `&price`,
`&Vec<..>` and `&mut Vec<..>` parameters, `for &v in &g[u]`,
`Self::count` and `Self::dp`, `usize::MAX`, `&&`, `struct Solution;`, a
closure with a `-> Vec<Vec<i32>>` return type, `|&x|` closures and a
`Solution::` call. `check` reports 21 errors and `karac fix` carries the
arm in one call, reporting 75 edits. The generic brackets take Kāra's
spelling; the `&`s leave the arguments and patterns, `&edges` becomes
`ref edges`, `&mut cnt` becomes `mut cnt`, and the parameters become
`ref` and `mut ref`; `Self::` names `Solution.`; the `usize`s become
`i64`, so `usize::MAX` becomes `i64.MAX`; the `vec!`s become
`Vec.filled`; the closure's return type moves into a `Fn` annotation on
its binding; and the adapter's `as i64` goes, as the `i32` result
widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of nodes with no two adjacent is tried as the ones
halved, every trip's path found by a breadth-first search over the edge
list and priced, and the cheapest total kept. It checks 400 random trees
of 1 to 6 nodes with even prices up to 20 and 1 to 5 trips, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the nodes numbered from the other end: the same answer |
| P3 | every trip taken the other way: the same answer |
| P4 | every price doubled: the answer doubled |
| P5 | a new node hung from node 0 that no trip visits: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 trees, total 15592: checksum 312483871,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python mirror. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: each trip ending at its start | P1 283, P3 248, P6 283 |
| M5 | ★: a trip's end not counted | P1 400, P3 246, P6 400 |
| M6 | ★: the root never halved | P1 208, P2 217, P6 208 |
| M7 | climb: the meeting node not counted | P1 400, P2 237, P6 400 |
| M10 | climb: parents filled before children | P1 182, P2 233, P6 182 |
| M11 | climb: each child of a full node halved | P1 19, P6 19 |
| M14 | naive: every distance at most 1 | P1 177, P6 177 |
| M15 | naive: the distances through node 0 only | P1 134, P2 63, P6 134 |
| M16 | naive: each visit priced at half | P1 400, P4 174, P6 400 |
| M17 | rec: only the next node kept | P1 177, P3 158, P6 177 |
| M18 | rec: a halved node's child halved too | P1 288, P6 288 |
| M19 | rec: a halved node free | P1 400, P6 400 |
| M23 | iter: the second end's side left off | P1 223, P2 239, P3 259, P6 223 |
| M25 | iter: no child halved under a full node | P1 266, P2 288, P6 266 |
| M26 | iter: the root always halved | P1 162, P2 206, P6 162 |
| M27 | solution: each node before the end counted twice | P1 283, P3 228, P6 283 |
| M29 | solution: a trip's end counted twice | P1 400, P3 226, P6 400 |

P1 and P6 kill all seventeen, P2 seven, P3 six and P4 one. P5 kills
none of them: every edit here prices the trips' nodes, and the new node
is on no trip, so it guards only an arm that reads past the old nodes.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit, because the same slip
fails alike in every arm: a halved node's child halved too, or a halved
parent ignored (M1, M8, M13, M24, as M18); no child halved under a full
node (M2, M12, as M25); halving saving nothing (M3, M9, M28, as M19); a
trip's end not counted (M20, as M5); the meeting node not counted (M22,
as M7); each child of a full node halved (M21, M31, as M11); and the
root always halved (M30, as M26).

One edit was replaced before the final run: the template arm's halved
node's child halved too failed as five others did, which left that arm
one edit of its own short. Its place went to M27.

## Verification

Every arm prints the same output as `price.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.34 to 0.94 s under every lane (compile included where there is one),
and the differential 0.89 to 1.7 s.

## Benchmarks

The bench builds a tree of 5000 nodes, each joined to an earlier one,
with even prices up to 1000 once from its own generator, then makes 200
passes, each changing 10 prices the generator picks, drawing 100 new
trips and asking for the cheapest total, and folds every answer plus the
pass into the checksum. It uses the ★ arm's two depth-first searches in
all five languages, the neighbours in compressed adjacency arrays in C
and in vectors or lists in the rest. Every implementation prints `200
passes over a tree of 5000 nodes: checksum 367752548`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
