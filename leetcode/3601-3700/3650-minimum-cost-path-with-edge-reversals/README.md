# 3650. Minimum Cost Path with Edge Reversals


You are given a directed, weighted graph
with `n` nodes labelled `0` to `n - 1`
and an array `edges` where `edges[i] =
[u, v, w]` is a directed edge from `u`
to `v` with cost `w`. Each node has a
switch that can be used at most once:
when you arrive at a node whose switch
is unused, you may activate it on one of
its incoming edges `x -> u`, reverse
that edge to `u -> x`, and immediately
traverse it. The reversal is valid only
for that single move, and traversing a
reversed edge costs `2 * w`. Return the
minimum total cost to travel from node
`0` to node `n - 1`, or `-1` if it is
not possible.

```
n = 4, edges = [[0,1,3],[3,1,1],[2,3,4],[0,2,2]] -> 5
n = 4, edges = [[0,2,1],[2,1,1],[1,3,1],[2,3,3]] -> 3
```

In the first example, ride `0 -> 1` for
3, then at node 1 reverse the incoming
edge `3 -> 1` and traverse it as `1 ->
3` for `2 * 1 = 2`, totalling 5. In the
second, no reversal is needed: `0 -> 2
-> 1 -> 3` costs `1 + 1 + 1 = 3`.

**Constraints:** `2 <= n <= 5 * 10^4`,
`1 <= edges.length <= 10^5`, `0 <= u, v
<= n - 1`, `1 <= w <= 1000`. The dearest
simple path is `(n - 1)` hops at 2000
each, under `10^8`, so answers and
labels fit comfortably in an `i64`. Each
arm is `fn min_cost(n: i64, edges: ref
Vec[Vec[i64]]) -> i64` (the solution arm
as `Solution.min_cost`; the brute arm as
`min_cost_brute`). The arms also answer
the degenerate cases outside the
constraints: `n = 1` is already the
destination (0) and `n < 1` answers -1.

The key observation is that the switch
never actually binds. Augment every
original edge `u -> v` of weight `w`
with both traversals: `u -> v` at cost
`w`, and `v -> u` at cost `2 * w` by
reversing it at `v`. Any legal walk is a
walk in the augmented graph of the same
cost. Conversely, some optimal walk is a
simple path -- all costs are positive,
so deleting a cycle from a walk makes it
strictly cheaper and can only drop
switch uses -- and a simple path departs
each node at most once, so it reverses
at each node at most once and is a legal
walk, switch rule included. The answer
is therefore the ordinary shortest path
in the augmented graph. The start node's
switch starts unused, so a reversal may
be the very first move: with the single
edge `[1, 0, 7]` the answer is 14, not
-1.

## Approaches


The star arm runs Dijkstra's algorithm
on the augmented graph: adjacency holds
both traversals of every edge, a min-
first priority queue of `(label, node)`
pairs settles labels in order, stale
entries superseded by a better label are
skipped, and the first pop of node `n -
1` is the answer. The Solution arm never
settles a label: a FIFO queue holds the
nodes whose cheapest known cost just
improved, popping a node relaxes every
augmented edge out of it, and improved
neighbours rejoin the queue until the
relaxation fixed point is reached
(SPFA); it pays for never settling by
possibly requeueing a node many times on
adversarial weights. The brute arm is
the statement literally: depth-first
search over simple paths carrying the
visited set and the set of spent
switches, trying every outgoing edge
forward at cost `w` and -- only while
the current node's switch is unused --
every incoming edge reversed at cost `2
* w`, spending the switch for the rest
of the path. It assumes nothing about
augmenting the graph, which is what lets
it validate the other arms' modelling of
the switch. The differential checks all
three against an independent oracle that
builds the all-pairs cost matrix
(cheapest traversal between each pair,
parallel edges taking the minimum) and
runs the Floyd-Warshall triple loop over
intermediate nodes.

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | Dijkstra on the augmented graph (both traversals of every edge in the adjacency), min-first `PriorityQueue[(i64, i64)]`, stale entries skipped, early exit when node `n - 1` is popped; `O((n + m) log n)` |
| `min_cost_solution.kara` | the Solution template's arm: queue-based label correcting (SPFA) on the augmented graph, `VecDeque` of improved nodes with an in-queue flag, no label ever settled, answer read from `dist[n - 1]` when the queue empties |
| `min_cost_brute.kara` | literal definition: DFS over simple paths with visited and switch-spent sets, outgoing edges forward at `w`, incoming edges reversed at `2 * w` only while the node's switch is unused; exponential, small graphs only |
| `differential.kara` | the three arms against an independent oracle (all-pairs cost matrix, Floyd-Warshall triple loop -- no priority queue, no label correcting, no path enumeration), twenty-two properties in all, plus the structured harness cases, degenerate inputs, chains at the `n = 5 * 10^4` ceiling, the 200 big-case graphs, and the 1000 random cases |

Idiomatic probing notes. Iterating the
borrowed edge list with `for e in
edges`, destructuring adjacency tuples
with `for (v, w) in adj[u]`, a
`PriorityQueue[(i64, i64)]` ordering by
label then node, `VecDeque[i64]` with
`while let Some(u) = queue.pop_front()`,
recursion carrying `mut ref Vec[bool]`
visited and switch-spent sets beside a
`mut ref i64` best, `Vec.filled(n, [])`
for tuple adjacency, and the oracle's
nested `Vec.filled(n, Vec.filled(n,
4000000000))` cost matrix (each row its
own vector, writes to one row not
aliasing another) were all probed with
`karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines.
The first line is the two examples (5,
3) plus extras, in order: already at the
destination (0); a direct edge (7);
reversing the only edge at the start
node (14); a self-loop alone,
destination unreachable (-1); a reversal
beating a dear direct edge (3); a
forward edge beating a dear reversal
(6); two reversals in a row (5); a
reversal detour losing to a forward edge
(51); parallel forward edges taking the
cheaper (8); parallel incoming edges
taking the cheaper reversal (7); a self-
loop beside a direct edge (6); an
unreachable component (-1); the weight
ceiling forward (1000) and reversed
(2000); a forward chain (8); a chain
ridden entirely by reversals (8); the
cheapest first hop being a trap (4); a
cycle back to the start (6); arriving at
the destination by a reversal (8);
choosing the cheapest incoming edge to
reverse (4); a reversal shortcut beating
a direct edge (8); and a longer mix
where two forward hops and a reversal
win (14): `5 3 0 7 14 -1 3 6 5 51 8 7 6
-1 1000 2000 8 8 4 6 8 4 8 14`; a big
case folding 200 deterministic graphs on
`n = 6` nodes, ordered pair `(i, j)`
present when `(3i + 5j + t) % 5 != 0`
with weight `1 + (7i + 11j + 5t) % 9`
for `t` in `0..200` (`big case: checksum
115686958`); and 1000 random cases from
the LCG (seed `3650`: `n` uniform in
`2..7`, each ordered pair present with
probability `30/100`, weight uniform in
`1..20`, small enough for the brute
arm's enumeration, with 197 of the 1000
destinations unreachable) (`1000 random
cases: checksum 580252682`). Every
checksum folds an answer as `check =
(check * 131 + ans + 2) % 1000000007`,
the `+2` keeping the -1 answers positive
in the fold. `min_cost.py` mirrors the ★
arm and its output is byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it builds the all-pairs cost matrix
-- the cheapest traversal between each
pair of nodes, forward at `w` or
reversed at `2 * w`, parallel edges
taking the minimum -- and runs the
Floyd-Warshall triple loop over
intermediate nodes, answering from the
finished matrix. It does share the
augmented-graph modelling with the star
and Solution arms; the brute arm, which
spends each node's switch literally, is
what validates that modelling against
the statement, and it agrees with the
oracle on every case. Cases are 1000
random cases from the LCG (seed `3650`,
the same generation as the harness), the
200 deterministic big-case graphs, the
structured harness cases, degenerate
inputs (`n = 0`, no edges, self-loops
only), and chains at the node ceiling
(forward at the weight ceiling answering
49999000, and a chain ridden entirely by
reversals answering 199996; star and
Solution arms, since the brute arm's
enumeration is for small graphs). The
checksum folds in each oracle answer as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal switch check) |
| P4 | the arms agree with each other |
| P5 | the examples, 5 and 3 |
| P6 | the answer is -1, or between 1 and `2000 * (n - 1)` |
| P7 | scaling every weight by 3 scales the answer by 3, keeping -1 at -1 |
| P8 | reversing the edge list order changes nothing |
| P9 | duplicating every edge changes nothing |
| P10 | adding a direct edge of weight 1 makes the answer 1 |
| P11 | adding a dear direct edge only rescues an unreachable destination |
| P12 | forbidding reversals can only hurt (forward-only oracle) |
| P13 | the star arm is deterministic |
| P14 | each generated case is in the valid domain |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 200 big-case graphs, all arms against the oracle, folding to the harness big checksum |
| P17 | degenerate inputs against the oracle, and chains at the `n = 5 * 10^4` ceiling on the star and Solution arms |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P19 | reachable and unreachable destinations both actually occur among the random cases (803 and 197) |
| P20 | adding a self-loop at the start changes nothing |
| P21 | raising every weight by 1 never lowers the answer, keeping -1 at -1 |
| P22 | a one-hop route, direct or by reversal, bounds the answer and rules out -1 |

All 16,692 checks pass: `1000 cases:
checksum 580252682, 16692 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 120 cases
generated in the loop. Each case has `n
= 1000` nodes and `m = 6999` edges drawn
from the LCG seeded `3650` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across cases. First a chain
of 999 edges `(i, i + 1)` of weight 10,
which alone would cost 9990. Then 6000
random edges spanning forward: `u`
uniform in `0..949`, span uniform in
`1..50`, `v = u + span`. Half point
forward, `u -> v` with weight `max(1, 10
* span - draw % 30)`; half point
backward, `v -> u` with weight `max(1, 5
* span - draw % 15)`, so the cheap way
along them is the reversal `u -> v` at
twice the weight. Either way a random
edge undercuts the chain over its span
by a little, never by enough to settle
the destination early: labels sweep
essentially the whole graph, forward
traversals and reversals competing for
every label, and answers land near 5900.
Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 +
ans + 2) % 1000000007`. Every
implementation prints `120 cases:
checksum 416421771`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
Kara bench binary is built and measured
by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`,
builds with `karac build --release`);
the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-1.9, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 158 ms |
| Rust (`rustc -O`) | 135 ms |
| Rust (`rustc -O`, overflow-checks) | 132 ms |
| C (`clang -O3`) | 111 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.99 s |
