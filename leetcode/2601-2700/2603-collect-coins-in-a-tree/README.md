# 2603. Collect Coins in a Tree

An undirected tree on vertices `0..n-1` is given by
`edges`, and `coins[i]` is `1` when vertex `i` holds a
coin. Start at any vertex; repeatedly, either collect
every coin within distance `2` of where you stand, or
move to an adjacent vertex. Return the minimum number
of edges traversed to collect every coin **and return
to the starting vertex**, counting an edge every time
it is crossed.

Constraints: `1 <= n <= 3 * 10^4`, `coins[i]` is `0` or
`1`, `edges` has `n - 1` entries forming a tree.

```
coins = [1,0,0,0,0,1]
edges = [[0,1],[1,2],[2,3],[3,4],[4,5]]        ->  2

coins = [0,0,0,1,1,0,0,1]
edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],
         [5,7]]                                 ->  2
```

The return to the start is load-bearing, and the first
example is the proof: standing at `2` collects the coin
at `0`, one step to `3` collects the coin at `5`, so
ending anywhere would cost `1` -- the answer `2` is the
step back. In the second example, start at `0` (coins
at `3` and `4` are within distance `2`), step to `2`
for the coin at `7`, and step back. A round trip on a
tree crosses every edge it uses twice, so the whole
problem is choosing the smallest connected set of
vertices whose distance-2 neighbourhoods cover every
coin; the answer is twice its edge count, or `0` when
one vertex (or none, if there are no coins) suffices.

Each arm is `collect_coins(coins, edges)` over
`Slice[i64]` and `Slice[(i64, i64)]`.

## Approaches

| file | mechanism |
|---|---|
| `collect_coins.kara` ★ | leaf pruning in topological order: a queue peels coinless leaves (degrees updated as each goes) until every remaining leaf holds a coin, then two whole layers of leaves are peeled as snapshots, whatever they hold; twice the edges left standing is the answer. O(n) |
| `collect_coins_solution.kara` | the Solution arm: a DFS DP over farthest-coin distances, rerooted. An edge must be crossed exactly when each side holds a coin at distance at least 2 from its own end (at least 3 from the far end, so it cannot be collected from across); `down[u]` is the farthest coin in u's subtree, `up[u]` the farthest outside it, sibling branches combined through each node's top two. O(n) |
| `collect_coins_brute.kara` | the statement read literally: BFS over walk states (where you stand, which coins are collected) for every start vertex, entering a vertex OR-ing its distance-2 cover mask into the state, goal the start with the full mask. O(n^2 2^k) for k coins, small trees only |
| `differential.kara` | the three arms against a subset-search oracle, seven more properties |

The two linear arms are the same core seen from two
sides. Pruning deletes exactly the edges the DP
rejects: an edge survives the coinless peel only if
both sides hold coins, and survives the two extra
layers only if each side's coin is at least 2 edges
from its end. The nearest-coin version of the DP
would be wrong -- a side can hold a near coin that
masks a farther one still needing cover from this
side -- which is why the DP tracks the *farthest*
coin on each side, not the nearest.

Probing notes: the idiomatic forms all work as
written -- `Vec.filled(n, Vec.new())` for the adjacency
lists, `VecDeque` with `while let Some(u) =
queue.pop_front()` for the peel, an explicit `Vec`
stack with `stack.pop()` for the DFS order (so a path
of 3 * 10^4 vertices never recurses), tuple
destructuring in `for (u, v) in edges.iter()`, bitwise
`<<`, `|` and `&` for the brute's and oracle's masks,
`.max` / `.min` on `i64`, `(0..n).map(|u|
adj[u].len()).collect()` for the degrees, and
`edges.iter().rev().map(|(u, v)| (v, u)).collect()`
plus `coins.clone()` for the differential's variants.
One friction, caught by the checker with the fix
named: inside an f-string interpolation a string
literal takes plain quotes -- `parts.join(" ")`, not
escaped quotes. No feature gap found; nothing here
needs a ledger row.

The harness folds every answer into a checksum by
`(check * 131 + got) % 1000000007`. Random trees come
from the LCG (`seed = (seed * 1103515245 + 12345) %
2147483648`, draw `seed / 65536`, seeded with 2603):
vertex `i` hangs off a uniform earlier vertex, then
each vertex holds a coin with probability one half.

The three arms print the same 3 lines: the two public
examples and ten more (a single coin, two coinless
vertices, two coins on one edge, coins at the ends of
paths of 5 and 7 vertices, a star with a coin on every
leaf, a Y whose three arms of length 3 end in coins,
no coins, a lone coin at a path's end, two adjacent
coins mid-path) (`fixed: 2 2 0 0 0 0 4 0 6 0 0 0`);
every coin mask on four 8-vertex shapes -- path, star,
balanced binary tree, caterpillar (`big sweep: 1024
cases, 1056 in all, checksum 344981021`); and 2000
random trees of 1 to 12 vertices (`2000 random trees:
1336 in all, checksum 101267407`). `collect_coins.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle sharing no mechanism with any of
them: every subset of vertices is tried as the set the
walk visits, the connected ones whose distance-2
neighbourhoods cover every coin are kept, and the
answer is twice the edges of the smallest such set
(`0` for a singleton, or the empty set when there are
no coins). 300 random trees of 4 to 11 vertices from
the LCG, a coin with probability one third so coins
are often far apart, every one drawn before any arm
answers.

| | property |
|---|---|
| P1 | every arm equals the oracle |
| P2 | vertices renumbered from the other end: same answer |
| P3 | edges listed backwards, ends swapped: same answer |
| P4 | a coinless chain of 3 hung off vertex 0: same answer |
| P5 | the answer is even and at most 2(n - 1) |
| P6 | no coins, or a single coin: 0 |
| P7 | one more coin never lowers the answer |
| P8 | the arms agree with each other |

All 7,200 checks pass: `300 trees, total 88: checksum
682753230, 7200 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random trees from the
LCG (1..32768 vertices each, 369463 in all; vertex `i`
hangs off a uniform earlier vertex, then a coin with
probability 1/8; `n` and the answer folded into the
checksum). Every implementation prints `20 random
trees: checksum 96801128`; that sink was verified
identical across the Kara, Rust (both overflow
settings), C and Python mirrors. Generation is inside
the timed region for every implementation, so the
numbers are as much about building the workload from
the LCG and the adjacency lists as about the peel.
BENCHTAB

Measured by hand (load average about 1.5; mins in
parentheses), whole-process medians of 9 runs, Python
5 runs: Kara 297.9 ms (221.2), Rust 294.7 ms (225.0),
Rust with overflow checks 290.4 ms (229.6), C 191.3 ms
(120.9), Python 2108.5 ms (1907.1) -- Kara and Rust are
level at the median on this adjacency-and-queue
workload, and C's lead comes with a representation
caveat: its adjacency is compressed CSR arrays where
the others keep a list of lists. The Go mirror is
written but untested -- no Go toolchain on this
machine.
