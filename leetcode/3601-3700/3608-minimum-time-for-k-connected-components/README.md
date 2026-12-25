# 3608. Minimum Time for K Connected Components

There are `n` nodes labelled
`0..n-1` and undirected edges
`[u, v, time]`. Removing every
edge with `time <= t` leaves the
edges with `time > t`. Return the
minimum `t` at which the
remaining graph has at least `k`
connected components, or `0` if
it already does at `t = 0`.

```
n = 2, edges = [[0,1,3]], k = 2 -> 3
n = 3, edges = [[0,1,2],[1,2,4]], k = 3 -> 4
n = 3, edges = [[0,2,5]], k = 2 -> 0
```

In the first example the single
edge must go before the two nodes
split, and it goes exactly at
`t = 3`. In the second, isolating
all three nodes needs both edges
gone, so `t` must reach the
larger time, `4`. In the third,
the one edge already leaves two
components -- `{0, 2}` and `{1}`
-- so no waiting is needed.

**Constraints:** `1 <= n <= 10^5`,
`0 <= edges.length <= 10^5`,
`1 <= time <= 10^9`, `1 <= k <=
n`, no duplicate edges. Each arm
is `fn min_time(n: i64, edges:
ref Vec[Vec[i64]], k: i64) ->
i64` (the solution arm as
`Solution.min_time`; the brute
arm as `min_time_brute`). Outside
the constraints every arm agrees
on the degenerate readings:
`k <= 1` answers `0`, `k` above
`n` is treated as `n`, and
self-loops and edges with an
endpoint outside `0..n-1` are
ignored.

## Approaches

The star arm runs time backwards.
Start with no edges at all -- `n`
components, at least `k` -- and
add edges in decreasing `time`,
tracking the component count with
a union-find. Just before the
group of edges with time `T` is
added, the graph holds exactly
the edges with `time > T`, which
is what removing `time <= T`
leaves, and it still has at least
`k` components. Just after the
group is added, the graph holds
the edges with `time >= T`, and
every `t < T` leaves a superset
of that. So the first group whose
addition drops the count below
`k` names the answer: its time
`T` works, and every smaller `t`
leaves the whole group in place
and falls short of `k`. Equal
times are added as one group
before the count is tested,
because removal at `t = T` takes
all of them together -- a drop in
the middle of a group is not a
state any `t` produces. If no
group drops the count below `k`,
even the full graph has at least
`k` components and the answer is
`0`.

The Solution arm searches `t`
forwards instead. The component
count of the surviving graph is
monotone in `t` -- raising `t`
only removes edges, so components
split but never merge -- which
makes "at least `k` components" a
monotone predicate, true at the
largest edge time, where nothing
survives. Binary search `t` over
`[0, max time]`, deciding each
test by counting components with
a depth-first search over an
adjacency list built once,
following only edges with `time >
t` and stopping as soon as the
count reaches `k`. The brute arm
assumes none of this: the answer
is `0` or an edge time, so it
tries `{0}` union the sorted
distinct edge times in increasing
order and counts components by
breadth-first search for each
candidate, exactly as the
statement says, returning the
first candidate that reaches `k`.
The differential checks all three
against an independent oracle
that computes widest paths --
largest bottleneck over all paths
-- by Floyd-Warshall maximin
relaxation, two nodes sharing a
component after removing `time <=
t` exactly when their bottleneck
exceeds `t`.

| file | mechanism |
|---|---|
| `min_time.kara` ★ | reverse union-find: sort edges by decreasing `time`, add them one equal-time group at a time starting from `n` isolated nodes, and answer the time of the first group whose addition drops the component count below `k` (`0` if none does); `O(m log m)` time, `O(n + m)` space |
| `min_time_solution.kara` | the Solution template's arm: binary search `t` in `[0, max time]` on the monotone predicate "at least `k` components", each test counting components by DFS over a once-built adjacency list following only edges with `time > t`, stopping at `k`; `O((n + m) log max time)` time, `O(n + m)` space |
| `min_time_brute.kara` | the statement literally: try each candidate `t` in `{0}` union the sorted distinct edge times, increasing, count components of the edges with `time > t` by adjacency BFS each time, and return the first candidate reaching `k`; `O(m (n + m))` time, small graphs only |
| `differential.kara` | the three arms against an independent oracle (all-pairs widest paths by Floyd-Warshall maximin relaxation over a full matrix; components at `t` counted by scanning the matrix for bottlenecks above `t` -- no union-find, no binary search, no adjacency search), twenty-one properties in all, plus the structured harness cases, the 200 big-case graphs, degenerate inputs, and long paths of length 2000 at the time ceiling |

Idiomatic probing notes. Edges
sort descending by time with
`sorted.sort_by(|a, b|
b[2].cmp(a[2]))` -- the closure
must return an `Ordering`, which
`i64.cmp` supplies (a closure
returning the `i64` difference
`b[2] - a[2]` is a type error,
diagnosed exactly); `sort_by_key`
with a negated key and plain
lexicographic `sort()` on
`Vec[Vec[i64]]` also checked and
ran. The adjacency lists are
`Vec[Vec[(i64, i64)]]` of
`(neighbour, time)` tuples pushed
by index, visited sets are
`Vec.filled(n, false)`, the DFS
stack is a `Vec[i64]` with
`pop()` discarding its result,
harness cases are `(n, edges, k)`
tuples, and answers print through
`f"{ans}"` collected into a
`Vec[String]` and joined. All of
these checked and ran as written.
No gaps (classification: none).

All three arms print the same 3
lines. The first line is the
answers of the three examples
above (`3`, `4`, `0`) plus
extras, in order: a lone node
(`0`), two nodes with no edges
(`0`), `k = 1` (`0`), a triangle
whose edges all share time `5` at
`k = 2` and `k = 3` (`5`, `5` --
equal times go together), a path
of times `1, 2, 3` at `k = 2, 3,
4` (`1`, `2`, `3`), two disjoint
edges of times `10` and `1` at
`k = 2, 3, 4` (`0`, `1`, `10`), a
4-cycle of time `4` with a
diagonal of time `9` at `k = 2,
3, 4` (`4`, `4`, `9` -- removing
the cycle leaves the diagonal
pair plus two singletons), a star
with times `5, 4, 3, 2` at `k =
3` (`3`), a path at the time
ceiling at `k = 2` and `k = 3`
(`999999999`, `1000000000`), a
triangle with an isolated node,
times `6, 6, 1`, at `k = 2` and
`k = 3` (`0`, `6`), two triangles
of times `8` and `2` joined by a
bridge of time `5` at `k = 2, 4,
6` (`2`, `5`, `8`), a triangle of
times `1, 100, 50` at `k = 2` and
`k = 3` (`50`, `100` -- removing
the cheap edge alone splits
nothing), a single edge of time
`1` (`1`), five nodes with no
edges at `k = 5` (`0`), a path
whose four edges all share time
`7` at `k = 2` and `k = 5` (`7`,
`7`), and two disjoint edges at
`k = 3`, equal times `3` and `3`
(`3` -- both go at once, jumping
from two components to four) and
times `3` and `4` (`3`): `3 4 0 0
0 0 5 5 1 2 3 0 1 10 4 4 9 3
999999999 1000000000 0 6 2 5 8 50
100 1 0 7 7 3 3`; a big case
folding the answers of 200
deterministic graphs on `9` nodes
-- an edge `i-j` whenever `(i*i +
3j + t) % 3 != 0`, with time `1 +
(7i + 11j + 5t) % 20`, and `k = 1
+ t % 9`, for `t` in `0..200`
(`big case: checksum 196697565`);
and 1000 random cases from the
LCG (seed `3608`: `n` uniform in
`1..9`, each pair present with
probability one half and time
uniform in `1..10`, so equal
times are common, and `k` uniform
in `1..n`) (`1000 random cases:
checksum 361943668`). Every
checksum folds an answer as
`check = (check * 131 + ans) %
1000000007`. `min_time.py`
mirrors the ★ arm and its output
is byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no mechanism with any arm:
it computes `best[i][j]`, the
largest bottleneck (smallest edge
time along the path) over all
`i`-`j` paths, by Floyd-Warshall
maximin relaxation over a full
matrix, so `i` and `j` share a
component after removing `time <=
t` exactly when `best[i][j] > t`.
Components at each candidate `t`
(`0` and the distinct edge times,
increasing) are counted by
scanning the matrix. No descending
union-find, no binary search, and
no adjacency search of any kind.
Cases are 1000 random cases from
the LCG (seed `3608`, the same
generation as the harness), the
200 big-case graphs, the
structured harness cases,
degenerate inputs, and long paths
of length 2000 at the time ceiling
(star and Solution arms only --
the brute arm tries every
candidate and the oracle is
cubic).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `3`, `4` and `0`, on the star arm |
| P6 | the answer is `0` or an edge time, never above the largest edge time |
| P7 | at `t` equal to the answer the oracle counts at least `k` components, and one step below a positive answer it counts fewer |
| P8 | asking for one more component never lowers the answer |
| P9 | with `k = 1` the answer is `0` |
| P10 | with `k = n` the answer is the largest edge time (`0` when there are none) |
| P11 | reversing the edge order leaves the answer unchanged |
| P12 | swapping every edge's endpoints leaves the answer unchanged |
| P13 | duplicating every edge leaves the answer unchanged |
| P14 | adding a self-loop at the time ceiling leaves the answer unchanged |
| P15 | adding an isolated node never raises the answer |
| P16 | dropping an edge never raises the answer |
| P17 | scaling every time by `3` scales the answer by `3`; shifting every time up by `5` shifts a positive answer by `5` and leaves a `0` answer at `0` |
| P18 | each generated case is in the valid domain: `n` in `1..9`, `k` in `1..n`, endpoints `u < v` in range, times in `1..10` |
| P19 | the structured harness cases and degenerate inputs (no nodes, `k` below `1`, `k` above `n`, a self-loop, an out-of-range endpoint, a zero-time edge), all arms against the oracle; long paths of length 2000 (edge times `1..1999` answering `1`, `999`, `1999` at `k = 2, 1000, 2000`, all edges at the time ceiling answering `1000000000`, no edges answering `0`) on the star and Solution arms |
| P20 | the 200 big-case graphs, star arm against the oracle, folding to the harness big checksum; the oracle and star checksums over the random cases agree at the harness random checksum |
| P21 | answers `0`, positive, and equal to the largest edge time all actually occur among the random cases |

All 18,350 checks pass: `1000
cases: checksum 361943668, 18350
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 8
cases generated in the loop. Each
case has `n = 20000` nodes and
`m = 30000` edges drawn from the
LCG seeded `3608` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state /
65536`), continuing across cases.
First `k` is drawn uniform in
`1..n`. Then each edge draws `u`
and `v` uniform in `0..n-1` and a
time `1 + (draw * 32768 + draw) %
1000000000`, two draws, so times
lie in `1..1000000000`.
Generation is inside the timed
region for every implementation.
The sink folds every answer as
`check = (check * 131 + ans) %
1000000007`. Every implementation
prints `8 cases: checksum
538086972`; that sink was verified
on the Kara bench source
(`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`, and the
overflow-checks twin), the C
mirror (`clang -O3`) and the
Python mirror. The Kara bench
binary is built and measured by
the coordinator; the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 58 ms, Rust 75 ms (76 ms overflow-checks), C 70 ms, Python 808 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
