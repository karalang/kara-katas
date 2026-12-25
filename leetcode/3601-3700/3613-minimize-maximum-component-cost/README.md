# 3613. Minimize Maximum Component Cost

You are given an undirected
connected graph with `n` nodes
labelled `0..n-1` and edges `[u, v,
w]`. Remove edges so that at most
`k` connected components remain. A
component's cost is the maximum edge
weight inside it, or `0` for an
isolated node. Return the minimum
possible value of the maximum
component cost.

```
n = 5, edges = [[0,1,4],[1,2,3],[1,3,2],[3,4,6]], k = 2 -> 4
n = 4, edges = [[0,1,5],[1,2,5],[2,3,5]], k = 1 -> 5
```

In the first example keeping the
edges of weight `2` and `3` leaves
three components -- `{1, 2, 3}`,
`{0}` and `{4}` -- so a third edge
must stay, and the cheapest third
edge is the weight-`4` one, giving
maximum cost `4`. In the second, `k
= 1` keeps a spanning tree of the
path, whose largest edge weighs `5`.

**Constraints:** `1 <= n <= 5 *
10^4`, `0 <= edges.length <= 10^5`,
`1 <= w <= 10^6`, `1 <= k <= n`, and
the graph is connected. Each arm is
`fn min_cost(n: i64, edges: ref
Vec[Vec[i64]], k: i64) -> i64` (the
solution arm as `Solution.min_cost`;
the brute arm as `min_cost_brute`)
-- `Vec[Vec[i64]]` is the LeetCode
edge-list shape, matching kata 3608,
rather than `Vec[(i64, i64, i64)]`.
Outside the constraints every arm
agrees on the degenerate readings:
`k` below `1` is treated as `1`, `k
>= n` answers `0`, self-loops and
edges with an endpoint outside
`0..n-1` are ignored, and a
disconnected graph that cannot reach
`k` components answers its largest
edge weight (`0` when it has none).

## Approaches

An optimal kept set can be taken to
be a forest: dropping edges inside a
component never raises its cost, so
some optimum keeps exactly `n - k`
edges forming `k` tree components
(when `k < n`), and its maximum
component cost is simply its largest
kept edge weight. The problem is
therefore to pick a forest of `n -
k` edges minimizing the largest
picked weight -- the `n - k`
cheapest edges of a minimum spanning
tree. The three arms reach that
answer by unrelated routes, and the
differential's oracle by a fourth.

The star arm is Kruskal's algorithm
stopped early: sort the edges by
weight, union cheapest first with a
union-find (path halving, union by
size), and stop the moment `k`
components remain; the answer is the
weight of the last union made, and
`0` when `k >= n`. No forest of `n -
k` edges can do better, because when
Kruskal makes its last union at
weight `W`, every cheaper edge
already lies inside a component, so
a forest using only edges below `W`
would leave more than `k`
components. The Solution arm binary-
searches the threshold `T`: keeping
only edges of weight at most `T`
achieves maximum cost at most `T`
exactly when that graph already has
at most `k` components, the
predicate is monotone in `T`, and
each test counts components by
depth-first search over an adjacency
list. The brute arm assumes none of
this: it enumerates every subset of
edges to keep and computes each
subset's components and per-
component costs literally, taking
the smallest maximum cost over
subsets with at most `k` components.
The differential checks all three
against an independent oracle that
grows a minimum spanning forest by
Prim's algorithm and reads the
answer off its sorted weights.

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | Kruskal stopped at `k` components: sort edges by weight (`sort_by_key`), union cheapest first with a union-find (path halving, union by size), answer is the last union's weight, `0` if `k >= n`; `O(m log m)` time, `O(n + m)` space |
| `min_cost_solution.kara` | the Solution template's arm: binary search the smallest threshold `T` in `[0, max weight]` whose edges of weight at most `T` leave at most `k` components, counted by DFS over an adjacency list, stopping once the count passes `k`; `O((n + m) log max weight)` time, `O(n + m)` space |
| `min_cost_brute.kara` | the statement literally: enumerate every subset of edges to keep (bitmask), union the kept edges, count components, take each component's cost as its largest kept edge weight, and minimize the maximum cost over subsets with at most `k` components; `O(2^m (n + m))`, small cases only |
| `differential.kara` | the three arms against an independent oracle (Prim's algorithm growing a minimum spanning forest, answer read from its sorted weights -- no edge sort or union-find, no binary search, no subset enumeration), twenty-one properties in all, plus the structured harness cases, degenerate inputs, long paths, and the 200 big-case graphs |

Idiomatic probing notes.
`sort_by_key` is std and was probed
both ways with `karac check` and a
run: `Vec[Vec[i64]].sort_by_key(|e|
e[2])` and `Vec[(i64, i64,
i64)].sort_by_key(|e| e.2)` both
check and sort as written, so the
star arm sorts the LeetCode-shaped
edge list directly by its third
element. Union-find over a
`Vec[i64]` parent array with path
halving, `Vec.filled(n, 1)` sizes,
adjacency as `Vec[Vec[(i64, i64)]]`,
subset enumeration by `for mask in
0..(1 << m)` with `mask & (1 << e)
!= 0` bit tests, and answers printed
through `f"{ans}"` collected into a
`Vec[String]` and joined all checked
and ran as written. No gaps found
(classification: none).

All three arms print the same 3
lines. The first line is the answers
of the two examples above (`4`, `5`)
plus extras, in order: a lone node
(`0`), a single edge at `k = 2` and
`k = 1` (`0`, `7`), a triangle of
weights `1`, `100`, `50` at `k = 2`
and `k = 1` (`1`, `50`), a triangle
of weight `5` throughout at `k = 2`
and `k = 3` (`5`, `0`), a path of
weights `1`, `2`, `3` at `k = 2, 3,
4, 1` (`2`, `1`, `0`, `3`), a star
with arms `5`, `4`, `3`, `2` at `k =
3, 2, 5` (`3`, `4`, `0`), a 4-cycle
of weight `4` with a diagonal of
weight `9` at `k = 2` and `k = 1`
(`4`, `4`), a path at the weight
ceiling, `1000000` and `999999`, at
`k = 2` and `k = 1` (`999999`,
`1000000`), two triangles of weights
`8` and `2` joined by a bridge of
weight `5` at `k = 2, 3, 4, 6` (`8`,
`5`, `2`, `0`), parallel edges of
weights `3` and `9` at `k = 1`
(`3`), the example graph again at `k
= 1, 3, 5` (`6`, `3`, `0`), a path
of weight `7` throughout at `k = 2`
and `k = 4` (`7`, `0`), a triangle
of weight `2` throughout at `k = 2`
(`2`), and a path alternating `10`
and `1` at `k = 3` and `k = 5`
(`10`, `1`): `4 5 0 0 7 1 50 5 0 2 1 0 3 3 4 0 4 4 999999 1000000 8 5 2 0 3 6 3 0 7 0 2 10 1`; a big case
folding the answers of 200 connected
graphs on 9 nodes from the LCG (seed
`3613` -- a random spanning tree
plus `0..4` extra edges, weights
uniform in `1..1000000`, `k` uniform
in `1..9`) (`big case: checksum
510514923`); and 1000 random cases
from the LCG (seed `3613`: the same
construction with `n` uniform in
`1..9` and weights uniform in
`1..10`, so equal weights are
common; at most 12 edges, so the
brute arm enumerates at most 4096
subsets a case) (`1000 random cases:
checksum 961788792`). Every checksum
folds an answer as `check = (check *
131 + ans + 1) % 1000000007`.
`min_cost.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it grows a
minimum spanning forest by Prim's
algorithm -- repeatedly adding the
cheapest edge from the grown tree to
a node outside it, restarting at
each unreached node -- with no edge
sort and no union-find as in the
star arm, no binary search or
threshold component count as in the
Solution arm, and no subset
enumeration as in the brute arm. It
then sorts only the forest's own
edge weights and answers the `(n -
k)`-th smallest (a minimum spanning
forest's sorted weights are
componentwise minimal, so no kept
set can beat it), or the largest
edge weight when the forest itself
has more than `k` components. Cases
are 1000 random cases from the LCG
(seed `3613`, the same generation as
the harness), the 200 big-case
graphs, the structured harness
cases, degenerate inputs, and long
paths of 2000 nodes (star and
Solution arms only).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `4` and `5`, on the star arm |
| P6 | the answer is `0` or an edge weight, never above the largest |
| P7 | edges of weight at most the answer leave at most `k` components, and edges below a positive answer leave more than `k` |
| P8 | allowing one more component never raises the answer |
| P9 | `k = n` removes every edge, answer `0` |
| P10 | `k = 1` costs at least the answer and agrees with the oracle there |
| P11 | reversing the edge order leaves the answer unchanged |
| P12 | swapping every edge's endpoints leaves the answer unchanged |
| P13 | duplicating every edge leaves the answer unchanged |
| P14 | a self-loop at the weight ceiling leaves the answer unchanged |
| P15 | one more isolated node, with one more component allowed for it, leaves the answer unchanged |
| P16 | one more edge to choose from never raises the answer |
| P17 | scaling every weight by `3` scales the answer by `3`; shifting every weight up by `5` shifts a positive answer by `5` and leaves a `0` answer at `0` |
| P18 | each generated case is in the valid domain: connected, `n` in `1..9`, at most 12 edges, weights in `1..10`, `k` in `1..n` |
| P19 | the structured harness cases, degenerate inputs (no nodes, `k` below `1`, `k` above `n`, self-loop, out-of-range endpoint, zero-weight edge, disconnected graph), and long paths of 2000 nodes, all arms against the oracle where the brute arm can run |
| P20 | the 200 big-case graphs, star arm against the oracle, folding to the harness big checksum; and the oracle and star checksums over the random cases agree, at the harness random checksum |
| P21 | answers `0` and positive, and `k = 1` and `k = n`, all actually occur among the random cases |

All 18361 checks pass: `1000
cases: checksum 961788792, 18361
checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 100
connected graphs generated in the
loop from the LCG seeded `3613`
(`state = (state * 1103515245 +
12345) % 2147483648`, draw `state /
65536`), continuing across cases.
Each case has `n = 2000` nodes and
`m = 6000` edges: first `k` uniform
in `1..n`, then a random spanning
tree (node `i` joined to a uniform
earlier node), then extra edges with
uniform endpoints until there are
6000, every weight `1 + (draw *
32768 + draw) % 1000000` so weights
reach the `10^6` ceiling. Generation
is inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 +
ans + 1) % 1000000007`. Every
implementation prints `100 cases:
checksum 439364559`; that sink was
verified on the Kara bench source
(`karac check`), the Rust mirror
(`rustc -O`), the C mirror (`clang
-O3`) and the Python mirror. The
Kara bench binary is built and
measured by the coordinator; the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.2, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 87 ms, Rust 112 ms (109 ms overflow-checks), C 121 ms, Python 1320 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
