# 3600. Maximize Spanning Tree Stability with Upgrades

You are given `n` nodes and a list of
edges `[u, v, s, must]`, where `s` is
the edge's strength and `must` is `1`
for an edge that must be in the
spanning tree and `0` for an optional
edge. A spanning tree must contain
every must edge. You may upgrade up to
`k` optional edges of the tree, each at
most once, doubling its strength; must
edges cannot be upgraded. The
stability of a tree is its minimum
edge strength after upgrades. Return
the maximum stability over all
spanning trees and upgrade choices, or
`-1` if no spanning tree contains all
the must edges.

```
n = 3, edges = [[0,1,2,1],[1,2,3,0]], k = 1 -> 2
n = 3, edges = [[0,1,4,0],[1,2,3,0],[0,2,1,0]], k = 2 -> 6
n = 3, edges = [[0,1,1,1],[1,2,1,1],[2,0,1,1]], k = 0 -> -1
```

In the first example the must edge of
strength `2` is in every tree and
cannot be upgraded, so it caps the
stability at `2` however the optional
edge is treated. In the second, take
the optional edges of strength `4` and
`3` and upgrade both, to `8` and `6`,
for stability `6`. In the third, the
must edges already form a cycle, so no
spanning tree can contain them all and
the answer is `-1`; a disconnected
graph answers `-1` for the same reason.

**Constraints:** `2 <= n <= 10^5`,
`1 <= m <= 10^5` edges, `1 <= s <=
10^5`, `must` is `0` or `1`, `0 <= k <=
n`, no duplicate edges, and `u != v`.
Each arm is `fn max_stability(n: i64,
edges: ref Vec[Vec[i64]], k: i64) ->
i64` (the solution arm as
`Solution.max_stability`; the brute arm
as `max_stability_brute`). The answer
never exceeds twice the strength
ceiling, so doubling an edge cannot
overflow. Inputs below the constraint
floor (`n < 2`, `k < 0`, or no edges)
answer `-1` in every arm.

## Approaches

For a threshold `lim`, stability at
least `lim` is reachable exactly when
the must edges are all at least `lim`
and acyclic, and the components they
leave can be joined using optional
edges of strength at least `lim` for
free plus at most `k` optional edges
with `s < lim <= 2s` upgraded. That
test is monotone in `lim`, which is
the star arm: binary-search `lim` and
decide each test with union-find in
three passes -- must edges first (a
weak must edge or a must cycle is
infeasible at every `lim`), then free
optional edges, then upgradeable ones,
spending an upgrade only on a merge.
A maximal forest of the remaining
components always spends the same
number of upgrades, so greedy merging
spends the fewest possible. The search
is capped by the weakest must strength
when a must edge exists, else by twice
the strongest optional strength.

The Solution arm never searches a
threshold. After contracting the must
edges it runs Kruskal strongest-first
over the optional edges. The maximum
spanning tree's sorted strengths are
componentwise at least those of any
other spanning tree, so it maximizes
the weakest edge, the second-weakest,
and so on at once. Spending the `k`
upgrades on the `k` weakest selected
edges is then optimal, and the answer
is the minimum of the must cap, the
weakest selected edge left undoubled,
and twice the weakest selected edge.
The brute arm assumes none of this: it
enumerates every optional-edge subset
of the size a tree still needs and
every upgrade subset of at most `k` of
the chosen edges, checks the result
really is a spanning tree by walking
it, and keeps the best weakest edge.
The differential checks all three
against an independent oracle that
enumerates candidate thresholds in
descending order and tests each by
breadth-first component labeling.

| file | mechanism |
|---|---|
| `max_stability.kara` ★ | binary search the threshold `lim` (capped by the weakest must strength, else twice the strongest optional strength); each test is union-find in three passes -- must edges first (weak or cyclic must edges are infeasible), free optional edges with `s >= lim`, then upgradeable optional edges with `s < lim <= 2s` spending one upgrade per merge, at most `k` merges; `O((n + m) log S)` time |
| `max_stability_solution.kara` | the Solution template's arm: contract the must edges (a must cycle answers `-1`), Kruskal maximum spanning tree over the optional edges strongest-first, then allocate the `k` upgrades to the `k` weakest selected edges; the answer is the minimum of the must cap, the weakest selected edge left undoubled, and twice the weakest selected edge -- no threshold is searched; `O(m log m)` time |
| `max_stability_brute.kara` | the statement literally: enumerate every optional-edge subset of size `n - 1` minus the must count as a bitmask, keep those that with all must edges connect all `n` nodes (stack walk over the chosen adjacency, so must cycles and disconnected choices fail), enumerate every upgrade subset of at most `k` chosen edges as submasks, and keep the best weakest edge after doubling; exponential, small graphs only |
| `differential.kara` | the three arms against an independent oracle (candidate thresholds -- every `s` and every doubled optional `2s` -- in descending order, each tested by breadth-first component labeling of must-plus-free edges and then of the upgradeable-edge component graph; no binary search, no Kruskal, no subset enumeration), twenty properties in all, plus the structured harness cases, the 200 big-case graphs, degenerate inputs, and strength-ceiling chains |

Idiomatic probing notes. The edge list
is a `ref Vec[Vec[i64]]` parameter, read
by direct indexing (`edges[i][2]`) at
every call site with no `ref` marker;
the union-find parent array is a
`mut ref Vec[i64]` parameter, re-passed
as `uf_union(mut parent, ...)` and
indexed and assigned in place.
`Vec.filled(n, 0)`, `Vec.filled(n, [])`
and `Vec.filled(n, false)` build the
parent, adjacency and visited tables,
`sort_by` comparators return an
`Ordering` (`b.cmp(a)` on strengths,
`b.0.cmp(a.0)` on `(s, u, v)` tuples),
harness cases are `(n, edges, k)`
tuples, the brute arm walks submasks
with `(sub - 1) & mask`, and answers
print through `f"{ans}"` collected into
a `Vec[String]` and joined. All of
these checked and ran as written. No
silent workarounds were needed; gaps:
none (classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (`2`, `6`, `-1`)
plus extras, in order: a lone optional
edge plain (`5`) and upgraded (`10`), a
lone must edge that `k` cannot upgrade
(`5`), no edges at all (`-1`), a forced
chain with a must `7` and optional `3`
and `4` at `k = 1`, `2`, `0` (`4`, `6`,
`3` -- at `k = 1` upgrading the `3`
beats upgrading the `4`), a square
whose weak edge the tree drops (`100`),
a square of `1`, `2`, `3`, `4` at
`k = 1` (`3`: drop the `1`, upgrade the
`2`), a triangle with an isolated node
(`-1`), a must triangle with an
optional tail (`-1`), two must pairs
bridged by optional `3` or `4` at
`k = 1` and `k = 0` (`8`, the upgraded
`4` meeting the must cap, and `4`), the
second example with `k = n` (still
`6`), the strength ceiling upgraded
(`200000`) and capped by a must edge
(`100000`), a triangle where the two
`5`s beat upgrading the `1` (`5`), and
a forced chain `2`, `3`, `100` at
`k = 1` (`3`: upgrade the `2`, not the
`3`): `2 6 -1 5 10 5 -1 4 6 3 100 3 -1
-1 8 4 6 200000 100000 5 3`; a big case
folding the answers of 200 deterministic
graphs on `n = 6` nodes -- pair `(i, j)`
present when `(i + j + t) % 4 != 0` with
strength `1 + (7i + 11j + 5t) % 9`, must
when `(2i + j + t) % 7 == 0`, and
`k = t % 4`, for `t` in `0..200` (`big
case: checksum 618577460`); and 1000
random cases from the LCG (seed `3600`:
`n` uniform in `2..7`, each pair present
with probability `45/100`, strength
uniform in `1..8`, must with probability
`1/4`, and `k` uniform in `0..n`, so
must cycles and disconnected graphs
recur among the feasible ones) (`1000
random cases: checksum 154400841`).
Every checksum folds an answer as
`check = (check * 131 + ans + 2) %
1000000007`, the `+2` keeping the `-1`
answers positive in the fold.
`max_stability.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it enumerates the candidate
thresholds -- every strength `s` and
every doubled optional strength `2s` --
in descending order and returns the
first feasible one, testing feasibility
by breadth-first component labeling
(must-plus-free components first, then
the component graph of upgradeable
edges, which must be connected with at
most `k` joins needed). A must cycle is
ruled out up front by counting must
edges against the components they form.
No binary search with union-find, no
Kruskal order, and no subset
enumeration. Cases are 1000 random cases
from the LCG (seed `3600`, the same
generation as the harness), the 200
big-case graphs, the structured harness
cases, degenerate inputs, and
strength-ceiling chains on 2000 nodes
(star and Solution arms only -- the
brute arm enumerates subsets and the
oracle enumerates thresholds).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `2`, `6` and `-1`, on the star arm |
| P6 | the answer is `-1`, or between `1` and the bound (the weakest must strength, or twice the strongest optional strength) |
| P7 | one more upgrade never lowers the answer |
| P8 | with `k = 0` the answer is no better, and feasibility is the same |
| P9 | with `k = n` the answer is at least as good, and feasibility is the same |
| P10 | reversing the edge order leaves the answer unchanged |
| P11 | swapping every edge's endpoints leaves the answer unchanged |
| P12 | relabeling node `i` as `n - 1 - i` leaves the answer unchanged |
| P13 | doubling every strength doubles a feasible answer and keeps `-1` at `-1` |
| P14 | a feasible answer is some edge's strength or some optional edge's doubled strength |
| P15 | a must edge caps the answer at the weakest must strength |
| P16 | each generated case is in the valid domain: `n` in `2..7`, `k` in `0..n`, no duplicate pairs, strengths in `1..8`, `must` in `{0, 1}` |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P18 | the structured harness cases and degenerate inputs, all arms against the oracle; strength-ceiling chains on 2000 nodes (optional chain at `100000` with `k = 1`, must chain at `99999` with `k = 2000`) on the star and Solution arms |
| P19 | the 200 big-case graphs, star arm against the oracle, folding to the harness big checksum |
| P20 | both feasible and infeasible random cases actually occur |

All 15,292 checks pass: `1000 cases:
checksum 154400841, 15292 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 80 cases
generated in the loop. Each case has
`n = 600` nodes and `m = 2400` edges
drawn from the LCG seeded `3600`
(`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`),
continuing across cases. First `k` is
drawn uniform in `0..50`. Then a chain
of 599 edges `(i, i + 1)`, each with
strength `1 + draw % 100000` (so
`1..32768`, the draw range) and must
with probability `1/8`, which keeps the
graph connected and the must edges
acyclic. Then 1801 random optional
edges: `u` uniform in `0..599`,
`v = (u + 1 + draw % 599) % 600` so
`v != u`, strength as above. Generation
is inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans +
2) % 1000000007`. Every implementation
prints `80 cases: checksum 149068229`;
that sink was verified on the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror.
The Kara bench binary is built and
measured by the coordinator; the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.0-1.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python
3): Kara 31 ms, Rust 21 ms (22 ms
overflow-checks), C 17 ms, Python 1122
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
