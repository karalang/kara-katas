# 3604. Minimum Time to Reach Destination in Directed Graph

You are given `n` nodes and a list of
directed edges `[u, v, start, end]`.
An edge can be traversed only by
departing `u` at an integer time `t`
with `start <= t <= end`, the
traversal takes one unit of time, and
waiting at a node is allowed. Starting
at node `0` at time `0`, return the
minimum arrival time at node `n - 1`,
or `-1` if no schedule of departures
inside their windows reaches it.

```
n = 3, edges = [[0,1,0,1],[1,2,2,5]] -> 3
n = 4, edges = [[0,1,0,3],[1,3,7,8],
                [0,2,1,5],[2,3,4,7]] -> 5
n = 3, edges = [[1,0,1,3],[1,2,3,5]] -> -1
```

In the first example, depart node `0`
at time `0`, arrive at node `1` at
time `1`, wait there until the second
window opens at time `2`, and arrive
at node `2` at time `3`. In the
second, the route through node `1`
arrives at time `1` but its onward
window does not open until `7`, for
arrival `8`; the route through node
`2` departs at `1` and at `4` and
arrives at `5`. In the third, no edge
leaves node `0`, so the destination is
unreachable and the answer is `-1`; a
window that has already closed by the
time the traveller arrives is just as
unusable.

**Constraints:** `1 <= n <= 10^5`, at
most `10^5` edges, `0 <= start <= end
<= 10^9`, and `u != v`. Each arm is
`fn min_time(n: i64, edges: ref
Vec[Vec[i64]]) -> i64` (the solution
arm as `Solution.min_time`; the brute
arm as `min_time_brute`). Node `0` is
already the destination when `n = 1`,
answering `0` with or without edges;
`n < 1` answers `-1` in every arm. A
feasible answer never exceeds `10^9 +
1`, one past the latest possible
departure.

## Approaches

Waiting is what makes this a shortest-
path problem. Departing an edge `[u,
v, start, end]` after arriving at `u`
at time `t` means departing at `max(t,
start)` -- waiting for the window if
it has not opened -- and arriving at
`max(t, start) + 1`, provided the
departure is at most `end`. That
arrival is a non-decreasing function
of `t`: arriving earlier at a node can
never hurt, because the earlier
traveller can wait and copy any later
traveller's schedule. Earliest-arrival
labels therefore settle in increasing
order exactly as in Dijkstra, which is
the star arm: a min-first priority
queue of `(arrival, node)` labels,
stale entries skipped against the
recorded distance, and the first pop
of node `n - 1` is the answer.

The Solution arm never settles a
label. It runs queue-based label
correcting (SPFA): a FIFO queue holds
the nodes whose earliest known arrival
just improved, popping a node relaxes
its outgoing edges, and any neighbour
whose label improves joins the queue
so the improvement propagates. Labels
only decrease and are bounded below,
and a labelling that no edge can
improve is the earliest-arrival fixed
point, so the queue empties with the
answer in the destination's label --
at the price of possibly requeueing a
node many times on adversarial
windows, where the star arm settles
each node once. The brute arm assumes
none of this: it enumerates every
simple path out of node `0` by depth-
first search (waiting dominates any
cycle, so simple paths lose nothing),
computes each path's schedule
literally hop by hop, abandoning a
path whose next window has closed, and
keeps the best arrival at the
destination. The differential checks
all three against an independent
oracle that simulates the traveller
second by second, carrying the set of
nodes reachable by each integer time
forward.

| file | mechanism |
|---|---|
| `min_time.kara` ★ | Dijkstra over earliest-arrival labels: adjacency of `(v, start, end)` triples, min-first `PriorityQueue[(i64, i64)]` of `(arrival, node)`, stale pops skipped against `dist`, relax by departing at `max(t, start)` when that is at most `end`; first pop of node `n - 1` returns; `O((n + m) log n)` time |
| `min_time_solution.kara` | the Solution template's arm: queue-based label correcting (SPFA) -- a FIFO `VecDeque` of nodes whose label just improved, an `in_queue` flag against duplicates, relax every outgoing edge on pop and requeue improved neighbours until the queue empties; no label is ever settled |
| `min_time_brute.kara` | the statement literally: depth-first enumeration of every simple path from node `0` (visited set, since waiting dominates any cycle), each path's schedule computed hop by hop -- depart at `max(arrival, start)`, abandon the path past `end` -- keeping the best arrival at node `n - 1`; exponential, small graphs only |
| `differential.kara` | the three arms against an independent oracle (second-by-second frontier simulation: the set of nodes reachable by time `t`, carried forward by waiting and extended across edges whose window contains `t`; no priority queue, no label correcting, no path enumeration), twenty properties in all, plus the structured harness cases, the 200 big-case graphs, degenerate inputs, and long chains |

Idiomatic probing notes. The edge list
is a `ref Vec[Vec[i64]]` parameter,
read by direct indexing
(`edges[i][2]`) at every call site
with no `ref` marker; adjacency is a
`Vec[Vec[(i64, i64, i64)]]` built by
`Vec.filled(n, [])` and per-node
`push` of `(v, start, end)` tuples.
The star arm's queue is spelled
`PriorityQueue[(i64, i64)] =
PriorityQueue.new()`, which pops
smallest-first (lexicographically, so
`(arrival, node)` settles in arrival
order), destructured as `while let
Some((t, u)) = queue.pop()`; the
Solution arm's FIFO is `VecDeque[i64]
= VecDeque.new()` with `push_back` and
`while let Some(u) =
queue.pop_front()`. Departure is
`t.max(start)`, the brute arm recurses
with `visited: mut ref Vec[bool]` and
`best: mut ref i64` re-passed as `mut
visited` / `mut best` and read through
`*best`, harness cases are `(n,
edges)` tuples, and answers print
through `f"{ans}"` collected into a
`Vec[String]` and joined. All of these
checked and ran as written. No silent
workarounds were needed; gaps: none
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (`3`, `5`, `-1`)
plus extras, in order: already at the
destination (`0`), a window that is
exactly time `0` (`1`), waiting for a
window at time `5` (`6`), a window
missed by arriving at `3` for a
departure by `1` (`-1`), a detour
arriving at `2` beating a direct
window at `10`, a direct window at `3`
beating a detour that waits until `5`
(`4`), departing exactly at a window's
end (`2`) and arriving one unit too
late for it (`-1`), parallel edges
taking the earlier window (`3`), a
cycle back to node `0` that waiting
makes useless (`3`), an isolated
destination (`-1`), an edge pointing
the wrong way (`-1`), the time ceiling
(`1000000001`), waiting at every hop
of a chain (`10`), the earliest first
hop leading to a window at `100` while
another route arrives at `2`, a window
that closed at time `0` before the
traveller could arrive (`-1`), two
disjoint windows on the same pair
taking the earlier (`2`), a chain of
windows exactly on the traveller's
schedule (`4`), and a window that
opened before the traveller arrived
(`4`): `3 5 -1 0 1 6 -1 2 4 2 -1 3 3
-1 -1 1000000001 10 2 -1 2 4 4`; a big
case folding the answers of 200
deterministic graphs on `n = 6` nodes
-- ordered pair `(i, j)` present when
`(3i + 5j + t) % 5 != 0` with window
start `(7i + 11j + 5t) % 9` and end
`start + (i + j + t) % 3`, for `t` in
`0..200` (`big case: checksum
389623486`); and 1000 random cases
from the LCG (seed `3604`: `n` uniform
in `2..7`, each ordered pair present
with probability `30/100`, window
start uniform in `0..7` and end start
plus a uniform `0..3`, so missed
windows and unreachable destinations
recur among the feasible ones) (`1000
random cases: checksum 923545088`).
Every checksum folds an answer as
`check = (check * 131 + ans + 2) %
1000000007`, the `+2` keeping the `-1`
answers positive in the fold.
`min_time.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it simulates the
traveller second by second, carrying
the set of nodes reachable by each
integer time `t` forward -- waiting
keeps a node reachable, and an edge
whose window contains `t` adds its
head to the next second's set -- and
answers the first `t` at which the
destination is reachable, or `-1` once
`t` passes the latest window end. No
priority queue, no label correcting,
and no path enumeration. Cases are
1000 random cases from the LCG (seed
`3604`, the same generation as the
harness), the 200 big-case graphs, the
structured harness cases, degenerate
inputs, and long chains on 2000 nodes
(star and Solution arms only -- the
brute arm enumerates paths). The one
harness case the oracle cannot
simulate -- the window at the time
ceiling, a billion seconds of frontier
-- is checked on the three arms alone.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `3`, `5` and `-1`, on the star arm |
| P6 | the answer is `-1`, or between `1` and one past the latest window end |
| P7 | widening every window's end by `2` never makes a feasible answer worse |
| P8 | adding a direct edge `[0, n-1, 0, 0]` answers exactly `1` |
| P9 | reversing the edge order leaves the answer unchanged |
| P10 | shifting every window `5` units later shifts a feasible answer by exactly `5` and keeps `-1` at `-1` |
| P11 | duplicating every edge leaves the answer unchanged |
| P12 | adding an edge back from the destination to node `0` leaves the answer unchanged |
| P13 | a feasible answer departs its final edge at `ans - 1`, inside that edge's window |
| P14 | the window-ignoring hop distance lower-bounds a feasible answer, and no directed path means `-1` |
| P15 | each generated case is in the valid domain: `n` in `2..7`, no self-loops or duplicate ordered pairs, `0 <= start <= 7`, `start <= end <= 10` |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P17 | the structured harness cases and degenerate inputs, all arms against the oracle; the time-ceiling window on the three arms alone; chains on 2000 nodes (windows exactly on schedule, and waiting at every hop) on the star and Solution arms |
| P18 | the 200 big-case graphs, star arm against the oracle, folding to the harness big checksum |
| P19 | both feasible and infeasible random cases actually occur |
| P20 | opening every window at time `0` never makes a feasible answer worse |

All 15,292 checks pass: `1000 cases:
checksum 923545088, 15292 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 120 cases
generated in the loop. Each case has
`n = 1000` nodes and `m = 6999` edges
drawn from the LCG seeded `3604`
(`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`),
continuing across cases. First a chain
of 999 edges `(i, i + 1)` with window
`[4i, 4i + 3]`, which the traveller
rides arriving at the destination at
`3993`. Then 6000 random edges: `u`
uniform in `0..999`, `v = (u + 1 +
draw % 999) % 1000` so `v != u`,
window start `max(0, 4v - 10 + draw %
8)` and end `start + draw % 64`.
Windows open in node order, a little
before the chain reaches their head,
so earliest arrivals sweep essentially
the whole graph before the destination
settles and the random edges compete
with the chain for every label.
Generation is inside the timed region
for every implementation. The sink
folds every answer as `check = (check
* 131 + ans + 2) % 1000000007`. Every
implementation prints `120 cases:
checksum 859481179`; that sink was
verified on the Kara bench (`karac
check` and `__mir-run`), the Rust
mirror (`rustc -O`, and the overflow-
checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.3-1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 115 ms, Rust 67 ms (65 ms overflow-checks), C 48 ms, Python 2033 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
