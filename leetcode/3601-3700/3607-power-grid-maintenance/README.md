# 3607. Power Grid Maintenance

There are `c` stations numbered
`1..c`, joined by undirected
`connections`. Each connected
component is a power grid, and
the grids never change. Every
station starts online. A query
`[1, x]` answers `x` itself when
`x` is online, otherwise the
smallest online station id in
`x`'s grid, or `-1` when the
whole grid is offline. A query
`[2, x]` takes station `x`
offline. Return the type-1
answers in order.

```
c = 5, connections = [[1,2],[2,3],[3,4],[4,5]],
queries = [[1,3],[2,1],[1,1],[2,2],[1,2]] -> [3,2,3]
c = 3, connections = [],
queries = [[1,1],[2,1],[1,1]] -> [1,-1]
```

In the first example all five
stations form one grid: `3`
answers itself while online,
then `1` goes offline so a query
for `1` falls back to `2`, the
smallest online station, and
once `2` is offline too a query
for `2` falls back to `3`. In
the second every station is its
own grid: `1` answers itself,
goes offline, and then has no
online gridmate, so `-1`. Note
the first rule carefully: an
online station answers itself
even when a smaller station in
its grid is also online -- the
smallest-online fallback is only
for an offline station.

**Constraints:** `1 <= c <=
10^5`, `0 <= connections.length
<= 10^5`, `1 <= queries.length
<= 2 * 10^5`. Each arm is `fn
process_queries(c: i64,
connections: ref Vec[Vec[i64]],
queries: ref Vec[Vec[i64]]) ->
Vec[i64]` (the solution arm as
`Solution.process_queries`; the
brute arm as
`process_queries_brute`). A
negative `c` is treated as `0`,
a connection or query naming a
station outside `1..c` joins
nothing and is ignored (a type-1
query there answers `-1`), a row
too short to read is ignored, a
row's entries past the first two
are ignored, and an unknown
query type is ignored, in every
arm.

## Approaches

The grids are static and a
station only ever goes offline,
never back online, and those two
facts are the whole problem.
The star arm spends both: union-
find over the connections (union
by size, find with path
compression) gives the grids
once, up front; each root then
collects its members by scanning
stations in increasing id order,
so every member list is sorted
for free; and each root keeps a
pointer into its list. A type-1
query for an online `x` answers
`x`; for an offline `x` it
lazily advances the grid's
pointer past offline entries and
answers the entry it lands on,
or `-1` past the end. The
pointer never moves back and
each station is skipped at most
once, so queries cost almost
`O(1)` amortised apiece after
`O(c + connections)` setup.

The Solution arm labels the
grids instead of unioning them:
adjacency lists, then an
explicit-stack DFS per grid
(the stack walked by a head
index, doubling as the visit
order), with each grid's online
stations held in a `SortedSet`.
Every station is inserted as it
is labelled, removed when a
type-2 query takes it offline,
and a type-1 query for an
offline `x` reads the set's
minimum, or `-1` when the set
is empty. The set does the
ordering work the star arm's
sorted member list and lazy
pointer do by hand, at
`O(log size)` per removal. The
brute arm assumes none of this:
nothing is precomputed, and a
type-1 query for an offline `x`
walks `x`'s grid from scratch
over the raw connection list --
every station reached rescans
every connection for an
unvisited neighbour -- keeping
the smallest online id seen.
The differential checks all
three against an independent
oracle that finds the grids by
label propagation (labels
relaxed along the connections
to the smaller end until stable)
and answers by scanning every
station in id order for the
first online one with the same
label.

| file | mechanism |
|---|---|
| `process_queries.kara` ★ | union-find over the connections (union by size, path compression); each root's members collected in increasing id order, hence sorted, with a per-grid pointer lazily skipping offline entries on a type-1 query for an offline station; `O(c + connections + queries)` amortised time, `O(c)` space |
| `process_queries_solution.kara` | the Solution template's arm: adjacency lists and explicit-stack DFS component labelling, one `SortedSet` of online stations per grid (insert on labelling, `remove(x)` on type-2, `min()` for the fallback answer, empty set answering `-1`); `O(c + connections + queries log c)` time, `O(c + connections)` space |
| `process_queries_brute.kara` | the statement literally: no precomputation; a type-1 query for an offline station walks its grid from scratch over the raw connection list, rescanning every connection from every station reached, and keeps the smallest online id seen (or `-1`); `O(c * connections)` per such query, small grids only |
| `differential.kara` | the three arms against an independent oracle (label propagation to a fixed point, then a full id-order scan for the first online station sharing the label -- no union-find, no DFS labelling with a SortedSet, no per-query walk over the connections), twenty-one properties in all, plus the structured harness cases, the 200 big-case grids, degenerate inputs, and grids of 2000 stations |

Idiomatic probing notes. The
natural spelling for the
Solution arm's fallback is
`sets[comp[x]].first()`, and it
was probed first: it draws
`error[E0236]: no method 'first'
on type 'SortedSet': Kāra's is
`min()` (library/collections.md)`,
so the arm uses `min()`, which
returns an `Option` matched as
`Some(v)` / `None` for the
answer / `-1`. That is the
intended name with a diagnostic
pointing at it, not a gap
(classification: none). The
rest also checked and ran as
written: a `Vec[SortedSet[i64]]`
indexed and mutated in place
(`sets[comp[x]].remove(x)`,
removing an absent station
being a no-op the arm guards
with its `online` flag anyway),
`Vec.filled(n + 1, [])` for the
member and adjacency rows (each
row distinct), `Vec.filled(n +
1, true)` for `online`, `ref
Vec[Vec[i64]]` parameters read
by direct indexing with no `ref`
marker at call sites, `(c,
connections, queries)` tuple
cases, answer lists printed
through `f"[{ans.join(",")}]"`
(the quotes inside an f-string
interpolation are plain, not
escaped -- `\"` there draws
`error[E0001]` saying exactly
that), nested rows copied with
`.clone()` where a transform
needs its own copy (moving one
out of a borrowed `Vec` draws
`error[E0515]` suggesting
`.clone()`), and whole answer
lists compared with `==` in the
differential. No gaps
(classification: none).

All three arms print the same 3
lines. The first line is the
answers of the two examples
above (`[3,2,3]`, `[1,-1]`) plus
extras, in order: a lone station
queried, taken offline, and
queried twice more (repeated
type-2 is a no-op) (`[1,-1,-1]`);
a lone station taken offline
before any query (`[-1]`); a
pair whose larger station is
offline, then online (`[1,1]` --
the smaller answers, then
itself); two isolated stations
(`[2,-1]`); two pairs and an
isolated station drained one by
one (`[2,4,-1,-1]`); a reversed
chain whose smallest online
station steps up (`[3,4,-1]`); a
star centred on `3`, taken
offline first so the leaves
answer in turn (`[1,2,5,-1]`);
duplicate edges and self-loops
(`[2,3]`); two interleaved grids
`{1,3,6}` and `{2,5}` plus
isolated `4` (`[1,3,2,4]`); a
whole grid taken offline before
querying (`[-1,-1,-1]`); no
queries at all (`[]`); queries
with no type-1 among them
(`[]`); an online station
answering itself though a
smaller station is online, then
falling back once offline
(`[3,2,1]`); `c = 0` (`[-1,-1]`);
station ids outside `1..c`
(`[-1,-1,2]`); an unknown query
type, ignored (`[2]`); three
grids and an isolated station
(`[3,6,8,-1]`); a chain whose
fallback pointer steps
(`[4,5,-1]`); the larger station
of each pair taken offline
(`[1,3]`); a grid `{1,4,6,7}`
answering for offline `7`
(`[1,4,6,2]`, the last for
isolated `2`); the same offline
station queried repeatedly
(`[2,2,-1]`); a grid reached by
a detour (`[2,3,4,-1]`); two
pairs and an isolated station
interleaved (`[5,4,-1,1,3]`);
and a pair answering itself,
itself, the survivor, then `-1`
(`[1,2,2,-1]`): `[3,2,3] [1,-1]
[1,-1,-1] [-1] [1,1] [2,-1]
[2,4,-1,-1] [3,4,-1] [1,2,5,-1]
[2,3] [1,3,2,4] [-1,-1,-1] []
[] [3,2,1] [-1,-1] [-1,-1,2]
[2] [3,6,8,-1] [4,5,-1] [1,3]
[1,4,6,2] [2,2,-1] [2,3,4,-1]
[5,4,-1,1,3] [1,2,2,-1]`; a big
case folding the answers of 200
deterministic grids with `c =
12` -- a path edge `[i, i+1]`
kept when `(3i + t) % 4 != 0`, a
closing edge `[1,12]` when `t %
3 == 0`, a chord `[2,11]` when
`t % 5 == 0`, and 40 queries
whose type is `2` exactly when
`(k + t) % 3 == 2` and whose
station is `1 + (5k + 3t) % 12`,
for `t` in `0..200` (`big case:
checksum 284454123`); and 1000
random cases from the LCG (seed
`3607`: `c` uniform in `1..10`,
up to `2c - 1` connections with
both ends uniform in `1..c`,
self-loops and duplicates
allowed, and `1..30` queries of
uniform type and station, so
self answers, fallbacks, and
`-1` all recur) (`1000 random
cases: checksum 314708261`).
Every checksum folds each answer
as `check = (check * 131 + ans +
1) % 1000000007`, the `+1`
keeping `-1` nonnegative.
`process_queries.py` mirrors the
★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no mechanism with any
arm: it finds the grids by label
propagation -- every station
starts labelled with its own id
and repeated passes over the
connections set both ends of
each edge to the smaller label
until a pass changes nothing, so
two stations share a label
exactly when they are in the
same grid -- and answers a
type-1 query for an offline
station by scanning every
station in id order for the
first online one carrying the
same label. No union-find with
sorted members and a lazy
pointer, no DFS labelling with a
SortedSet per grid, and no
per-query walk over the raw
connection list. Cases are 1000
random cases from the LCG (seed
`3607`, the same generation as
the harness), the 200 big-case
grids, the structured harness
cases, degenerate inputs, and
grids of 2000 stations (star and
Solution arms only -- the brute
arm rescans every connection per
station reached and the oracle
relaxes labels over the whole
grid).

| | property |
|---|---|
| P1 | the star arm's answers agree with the oracle |
| P2 | the Solution arm's answers agree with the oracle |
| P3 | the brute arm's answers agree with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `[3,2,3]` and `[1,-1]`, on the star arm |
| P6 | one answer per type-1 query, each `-1` or a station in `1..c` |
| P7 | simulating who is online: an online station answers itself, a fallback answer is online at that moment and only for an offline station, and `-1` only for an offline station |
| P8 | reversing the connection order leaves the answers unchanged |
| P9 | flipping every connection end for end leaves the answers unchanged |
| P10 | duplicating every connection leaves the answers unchanged |
| P11 | adding a self-loop at every station leaves the answers unchanged |
| P12 | an extra isolated station that is never queried leaves the answers unchanged |
| P13 | adding a connection between stations `1` and `c` never raises an answer: each answer stays, drops to a smaller gridmate, or turns from `-1` into a station |
| P14 | the answers to a prefix of the queries are a prefix of the full answers |
| P15 | appending type-2 for every station, then a type-1 for every station, keeps the original answers and appends `c` copies of `-1` |
| P16 | prepending a type-1 query for every station answers each station itself, then the original answers follow |
| P17 | each generated case is in the valid domain: `c` in `1..10`, fewer than `2c` connections with ends in `1..c`, `1..30` queries of type `1..2` naming a station in `1..c` |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P19 | the structured harness cases and degenerate inputs (no stations, a negative `c`, rows too short to read, rows with extra entries, a station taken offline twice), all arms against the oracle; grids of 2000 stations on the star and Solution arms (a chain drained in id order answering `2, 3, ..., 2000, -1`, 2000 isolated stations answering `[-1,2]`, and two chains of 1000 with the first drained whole answering `[-1,1001,2000,1002]`) |
| P20 | the 200 big-case grids, star arm against the oracle, folding to the harness big checksum |
| P21 | self, fallback, and `-1` answers all actually occur among the random cases |

All 16,309 checks pass: `1000
cases: checksum 314708261, 16309
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 3
cases generated in the loop.
Each case has `c = 20000`
stations, `40000` connections
and `100000` queries drawn from
the LCG seeded `3607` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state /
65536`), continuing across
cases. Each connection is `[1 +
draw % c, 1 + draw % c]` and
each query is `[1 + draw % 2, 1
+ draw % c]`, so about half the
queries take a station offline
and the rest ask. Generation is
inside the timed region for
every implementation. The sink
folds every answer as `check =
(check * 131 + ans + 1) %
1000000007`. Every implementation
prints `3 cases: checksum
58825397`; that sink was verified
on the Kara bench source
(`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`, and the
overflow-checks twin), the C
mirror (`clang -O3`) and the
Python mirror. The Kara bench
binary is built and measured by
the coordinator; the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 48 ms, Rust 55 ms (55 ms overflow-checks), C 16 ms, Python 683 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
