# 3593. Minimum Increments to Equalize Leaf Paths

You are given an integer `n` and an
undirected tree rooted at node `0` with
`n` nodes numbered from `0` to `n - 1`,
represented by a 2D array `edges` of
length `n - 1`, where `edges[i] = [ui,
vi]` indicates an edge between nodes
`ui` and `vi`. Each node `i` has an
associated cost `cost[i]`. The score of
a path is the sum of the costs of all
nodes along it. Increase the cost of any
number of nodes by any non-negative
amount so that the scores of all
root-to-leaf paths are equal. Return the
minimum number of nodes whose cost must
be increased.

```
n = 3, edges = [[0,1],[0,2]],
  cost = [2,1,3] -> 1
n = 3, edges = [[0,1],[1,2]],
  cost = [5,1,4] -> 0
n = 5, edges = [[0,4],[0,1],[1,2],[1,3]],
  cost = [3,4,1,1,7] -> 1
```

In the first example the root-to-leaf
paths score `2 + 1 = 3` and `2 + 3 = 5`;
increasing node `1` by `2` equalizes
them at `5`, and one node is increased.
In the second there is a single
root-to-leaf path, scoring `10`, already
trivially equal. In the third the paths
score `3 + 7 = 10`, `3 + 4 + 1 = 8` and
`3 + 4 + 1 = 8`; increasing node `1` by
`2` lifts both short paths at once, so
the answer is `1`, not `2` -- the count
is of nodes increased, not of paths
fixed or total amount added.

**Constraints:** `2 <= n <= 10^5`,
`edges.length == n - 1`,
`edges[i] == [ui, vi]`,
`0 <= ui, vi < n`, `cost.length == n`,
`1 <= cost[i] <= 10^9`, and `edges`
represents a valid tree. Each arm is
`fn min_increase(n: i64, edges: ref
Vec[Vec[i64]], cost: ref Vec[i64]) ->
i64` (the solution arm as
`Solution.min_increase`; the brute arm
as `min_increase_brute`), matching
LeetCode's `minIncrease(n, edges,
cost)`. Downward path sums reach
`10^5 * 10^9 = 10^14`, inside `i64`. The
single node (below the constraint floor)
has one path and answers `0` in every
arm.

## Approaches

For a node `u` let `down[u]` be the
largest downward path sum from `u` to a
leaf in its subtree. In any equalized
tree, the leaf paths through a child of
`u` share one common sum, which
increments inside that child's subtree
can only raise, so it is at least the
child's `down` value; and every child
must reach the same common sum at `u`.
A child short of the largest sibling
`down` value therefore needs at least
one increased node inside its own
subtree -- increasing `u` itself lifts
all children equally and cannot close a
gap between them -- while a child
attaining the maximum needs none at
this level. One increased node per
short child, placed at the child itself
and raised by exactly the gap, always
suffices, recursively. So the answer is
the sum over all nodes of (children -
children attaining the maximum `down`
value), and the arms differ in how they
establish it: the star arm iteratively,
with an explicit rooting order walked
backwards; the Solution arm by plain
recursion returning each subtree's
maximum; the brute arm by trying every
subset of nodes and actually performing
the increments top-down, so the
differential can check all three against
an independent interval-feasibility
oracle.

| file | mechanism |
|---|---|
| `min_increase.kara` ★ | iterative postorder: build adjacency lists, root the tree with an explicit order list (parents before children), walk it backwards computing `down[u] = cost[u] + max down[child]` and adding the number of children short of that maximum; no recursion, so a `10^5`-node chain is fine; `O(n)` time and space |
| `min_increase_solution.kara` | the Solution template's arm: recursive DFS returning each subtree's largest downward sum, collecting the children's values into a list and adding the short ones to a counter passed by mutable reference; recursion depth is the tree height; `O(n)` time |
| `min_increase_brute.kara` | the statement literally: every subset of nodes is enumerated as a bit mask and the increments are performed greedily top-down against the largest root-to-leaf target (a chosen node rises by the smallest remaining deficit in its subtree, the most it safely can), the smallest feasible subset winning; no sibling maximum is ever counted; `O(2^n * n)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (enumerate every subset and compute, per subtree, the interval of common downward sums achievable with increments inside the subset -- intersection of the children's intervals, unbounded above exactly when the node itself is chosen -- feasible exactly when the root interval is non-empty), eighteen properties in all, and an exhaustive sweep of every parent-choice tree on at most 5 nodes with every cost assignment in `{1,2,3}` plus the structured harness cases |

Idiomatic probing notes.
`Vec.filled(n, [])` builds the adjacency
lists directly and `adj[e[0]].push(e[1])`
fills them; a recursive helper taking
`ans: mut ref i64` accumulates the count
while returning the subtree maximum;
`stack.pop().unwrap()` drives the
explicit stack in the differential's
leaf walk (a bare `pop()` is
`Option[i64]` and does not typecheck as
`i64`); and `Vec[Vec[i64]]` compares
with `==` elementwise, used for the
no-mutation property. A probe of these
idioms checked and ran as written. No
silent workarounds were needed.

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (`1`, `0`, `1`)
plus extras, in order: two nodes, equal
and unequal costs (one leaf, `0` either
way); a root with three leaves, all
equal (`0`), all distinct (`2`), and two
attaining the maximum (`1`); a five-node
chain (`0`); a balanced binary tree with
unit costs (`0`), with one leaf raised
to `5` (`2`), and with one leaf raised
to `2` (still `2`); a chain subtree
against a leaf, one short (`1`) and
exactly equal (`0`); a deeper branching
tree whose heavy leaf forces increments
in two places (`2`); a star at the cost
ceiling, leaves `10^9`, `10^9 - 1` and
`1` (`2`); the single node (below the
constraint floor, `0`); a root with four
chain children, two attaining the
maximum (`2`); an asymmetric tree (`2`);
and equal path sums over different
depths (`0`):
`1 0 1 0 0 0 2 1 0 0 2 2 1 0 2 2 0 2 2 0`;
a big case folding the answer for every
parent-choice tree on 6 nodes (120
trees) with every cost assignment in
`{1,2}^6` (64), 7680 cases in all (`big
case: 7680 cases, checksum 175853116`);
and 1000 random cases from the LCG
(seed `3593`: `n` uniform in `2..8`, node
`0`'s cost uniform in `1..5`, then each
node `i >= 1` choosing a parent uniform
below `i` and a cost uniform in `1..5`)
(`1000 random cases: checksum
343356435`). Every checksum folds an
answer as `check = (check * 131 + ans +
1) % 1000000007`. `min_increase.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it enumerates every subset of
nodes and computes, for each subtree,
the interval of common downward path
sums achievable using increments inside
the subset -- a leaf achieves its cost,
or anything above it if the leaf itself
is chosen; an internal node achieves
the intersection of its children's
intervals shifted by its cost, extended
upward without bound if the node itself
is chosen. The subset is feasible
exactly when the root interval is
non-empty, and the oracle answers the
smallest feasible subset size. No
sibling maximum is counted and no
increment is ever placed. Cases are
1000 random cases from the LCG (seed
`3593`, the same generation as the
harness), an exhaustive sweep of every
parent-choice tree on at most 5 nodes
with every cost assignment in
`{1,2,3}`, the structured harness
cases, degenerate inputs, and the
`n = 100000` ceiling (a star on the star
and Solution arms, a chain on the star
arm only -- the Solution arm recurses to
tree height and the brute arm enumerates
subsets).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `1`, `0` and `1`, on the star arm |
| P6 | bounds: the answer is between `0` and one short of the leaf count, and at most `n - 1` |
| P7 | the answer is `0` exactly when every root-to-leaf path already has the same sum |
| P8 | scaling every cost by 3 leaves the answer unchanged |
| P9 | raising the root's cost by 100 leaves the answer unchanged |
| P10 | relabelling the non-root nodes (`i -> n - i`, root fixed) leaves the answer unchanged |
| P11 | flipping every edge and reversing the edge order leaves the answer unchanged |
| P12 | costs built to equalize by construction (internal nodes 1, each leaf topped up to the deepest leaf's path length) answer `0` |
| P13 | no arm mutates the caller's `edges` or `cost` |
| P14 | each generated case is in the valid domain: `n` in `2..8`, `n - 1` edges joining each node to a smaller parent, costs in `1..5` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every parent-choice tree on at most 5 nodes with every cost assignment in `{1,2,3}`, all arms against the oracle |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | degenerate inputs (single node on every arm, two nodes, unit star, chain) agree with the oracle; at the `n = 100000` ceiling a star with leaves cycling costs `1..7` answers the leaves not attaining `7` on the star and Solution arms, and a varied-cost chain answers `0` on the star arm |

All 32,222 checks pass: `1000 cases:
checksum 343356435, 32222 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 3 cases of
`n = 100000` (the constraint ceiling),
random recursive trees generated in the
loop: for case `c` an LCG seeded
`3593 + c * 1000003` (seed updated as
`(seed * 1103515245 + 12345) %
2147483648`, output `seed / 65536`)
draws node `0`'s cost uniform in
`1..10^9`, then for each node `i >= 1` a
parent uniform below `i` and a cost
uniform in `1..10^9`. Generation is
inside the timed region for every
implementation, so building the edge
list and the adjacency lists is part of
the measured work. The sink folds every
answer as `check = (check * 131 + ans +
1) % 1000000007`. Every implementation
prints `3 cases: checksum 201346791`;
that sink was verified on the Kara bench
source (via `karac __mir-run`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
Go mirror is untested, no Go toolchain.
The C mirror uses fixed-size static
arrays reused across cases, where the
other mirrors allocate a fresh list per
case, so its time is not like-for-like
on allocation.

BENCHTAB

Measured by hand under the build lock
(load about 1.5-2.6, sibling work on the
same VM, so medians are soft -- the
overflow-checks Rust twin measuring
faster than plain Rust is that noise,
not a real effect), one warmup then
medians of 5 whole-process runs (Python
3): Kara 151 ms, Rust 200 ms (121 ms
overflow-checks), C 135 ms, Python 1534
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested,
no Go toolchain.
