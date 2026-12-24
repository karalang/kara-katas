# 3532. Path Existence Queries in a Graph I

You are given an integer `n`
representing `n` nodes labeled from
`0` to `n - 1`, and an array `nums`
of length `n` sorted in
non-decreasing order.

An undirected edge exists between
nodes `i` and `j` if
`|nums[i] - nums[j]| <= maxDiff`.

You are also given queries, where
each query is `[u, v]`. For each
query, determine whether there is a
path between nodes `u` and `v`.

Return a boolean array `answer`,
where `answer[i]` is `true` if there
is a path between `u` and `v` in the
`i`-th query, and `false` otherwise.

```
n = 2, nums = [1,3], maxDiff = 1,
  queries = [[0,0],[0,1]]
    -> [true,false]
n = 4, nums = [2,5,6,8], maxDiff = 2,
  queries = [[0,1],[0,2],[1,3],[2,3]]
    -> [false,false,true,true]
```

In the first example `|1 - 3| = 2`
exceeds `maxDiff = 1`, so the nodes
are disconnected, though node `0`
trivially reaches itself. In the
second, the gaps are `3, 1, 2`: the
first gap cuts node `0` off, while
nodes `1, 2, 3` are chained together
by gaps within `maxDiff = 2`, so
`1` reaches `3` through `2` even
though `|5 - 8| = 3` has no direct
edge.

**Constraints:** `n <= 10^5`;
`nums.length == n`, sorted
non-decreasing, `0 <= nums[i] <=
10^5`; `0 <= maxDiff <= 10^5`;
`queries.length <= 10^5`, each query
`[u, v]` with `0 <= u, v < n`. Each
arm is `fn
path_existence_queries_i(n: i64,
nums: ref Vec[i64], max_diff: i64,
queries: ref Vec[Vec[i64]]) ->
Vec[bool]` (the solution arm as
`Solution.path_existence_queries_i`;
the brute arm as
`path_existence_queries_i_brute`).
The arms also handle the
out-of-constraint empty node list
with empty queries and empty queries
on a non-empty graph.

## Approaches

Because `nums` is sorted, the graph's
components are intervals of the node
line: a gap between consecutive nodes
larger than `maxDiff` can be crossed
by no edge at all, and every smaller
gap is itself an edge. The three arms
reach that structure three different
ways; only the star arm reads the
components off in one scan.

| file | mechanism |
|---|---|
| `path_existence_queries_i.kara` ★ | one scan labels each node with its component number, starting a new label exactly where a consecutive gap exceeds `max_diff`; a query compares the two labels; O(n + queries) time, O(n) space |
| `path_existence_queries_i_solution.kara` | the Solution template's arm: disjoint-set union over adjacent nodes -- every node starts as its own set, consecutive pairs within `max_diff` are unioned, `find_root` follows parent pointers with recursive path compression, and a query compares the two roots; no labels are materialised; O((n + queries) alpha(n)) time, O(n) space |
| `path_existence_queries_i_brute.kara` | the statement literally: the graph is built explicitly by testing every pair of nodes for `\|nums[i] - nums[j]\| <= max_diff` into an adjacency list, ignoring the sorted order, and each query is answered by a fresh depth-first search from `u`; O(n^2 + queries * (n + edges)) time, O(n + edges) space |
| `differential.kara` | the three arms against an independent oracle (the full reachability matrix closed by Warshall's triple loop -- no labels, no union-find, no adjacency search), sixteen more properties |

Idiomatic probing notes. Almost
everything probed worked exactly as
written: a recursive
`find_root(parent: mut ref Vec[i64],
x: i64)` that path-compresses through
the mutable reference,
`(nums[i] - nums[j]).abs()` in the
brute arm and the oracle,
`answer.iter().map(|b| f"{*b}")
.collect()` rendering a `Vec[bool]` as
`[true,false]`, a four-tuple
`(i64, Vec[i64], i64, Vec[Vec[i64]])`
returned from the harness generators
and destructured as `let (n, nums,
max_diff, queries) = ...`, a
`Vec[Vec[bool]]` reachability matrix
in the oracle, and `Vec[bool]`
equality through `ref` parameters in
the differential's tally. One
diagnostic was hit, in the brute
arm's first draft: `let node =
stack.pop();` followed by
`adjacency[node]` drew `error[E0200]:
index must be an integer or range,
found 'Option[i64]'` -- `Vec.pop`
returns an `Option`, so the natural
spelling of the search loop is
`while let Some(node) = stack.pop()`,
which checks and runs as written.
That is the language's design, not a
feature gap, and no silent workaround
is hidden anywhere.

All three arms print the same 3 lines:
the two examples above plus `n = 1,
[0]`, `maxDiff = 0`, `[[0,0]]`; `n =
1, [100000]`, `maxDiff = 0`, the self
query twice; five equal values at
`maxDiff = 0` (all connected); a
chain `[0,2,4,6,8]` at `maxDiff = 2`
(gaps exactly `maxDiff`, so the ends
connect transitively); `[0,2,5,7]` at
`maxDiff = 2` (one cut); distinct
values at `maxDiff = 0` (only self
queries hold); `[0,50000,100000]` at
`maxDiff = 100000`; three pairs
`[0,1,10,11,20,21]` at `maxDiff = 1`;
duplicates with cuts `[0,0,0,5,5,9]`
at `maxDiff = 0`; empty queries; the
empty node list with empty queries
(out of constraint); and `[0,3,4,9]`
at `maxDiff = 3` with reversed and
self queries, in order:
`[true,false] [false,false,true,true]
[true] [true,true] [true,true,true]
[true,true] [true,false,true,false]
[true,false,true,false] [true,true]
[true,false,true,false,true,false]
[true,false,true,false] [] []
[true,true,false,false]`; a big case,
10 cases of `n = 300` with 300
queries each from the LCG (seed
`1234567`: a start in `0..=9`, gaps
in `0..=3`, `maxDiff` in `0..=2`,
then the query endpoints) (`big
case: checksum 247242385`); and 1000
random cases from the LCG (seed
`3532`: `n` in `1..=12` drawn first,
then a start in `0..=5`, gaps in
`0..=4` keeping `nums` sorted,
`maxDiff` in `0..=4`, then `1..=12`
queries with independent endpoints,
the overlapping gap and `maxDiff`
ranges making both answers common)
(`1000 random cases: checksum
650667030`). The checksum folds in
each answer bit, `true` as `1` and
`false` as `0`, as `check = (check *
131 + bit + 1) % 1000000007`.
`path_existence_queries_i.py` mirrors
the ★ arm (component-label scan) with
identical generation, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: the full reachability matrix,
initialised from the statement's edge
rule applied to every pair (plus the
diagonal) and closed under
intermediate nodes by Warshall's
triple loop. No component labels (the
star arm), no union-find (the solution
arm), no adjacency list or search (the
brute arm). 1000 random cases from
the LCG (seed `3532`, the same
generation as the harness: `n` in
`1..=12`, sorted `nums` by gaps in
`0..=4`, `maxDiff` in `0..=4`,
`1..=12` queries), 26 checks per
case, plus 12 fixed edge checks
(empty queries, a single node, and
the empty node list on every arm,
plus the two statement examples).

| | property |
|---|---|
| P1 | the three arms equal the Warshall oracle |
| P2 | every arm answers every query (lengths match) |
| P3 | every node reaches itself |
| P4 | swapping every query's endpoints changes nothing |
| P5 | `maxDiff = 100000` connects everything |
| P6 | out-of-constraint `maxDiff = -1` leaves only self queries true |
| P7 | shifting every value by a constant changes nothing |
| P8 | scaling values and `maxDiff` by 3 changes nothing |
| P9 | reversing the node order (values negated, staying sorted) changes nothing |
| P10 | raising `maxDiff` by one never disconnects a pair |
| P11 | lowering `maxDiff` by one never connects a pair |
| P12 | consecutive nodes connect exactly when their gap fits `maxDiff` |
| P13 | the oracle matrix is reflexive, symmetric, and transitive |
| P14 | the arms agree |
| P15 | the true count is between the self-query count and the query count |
| P16 | duplicating every query exactly doubles the true count |
| P17 | appending a far-away node changes no answer and is unreachable from node 0 |

All 26,012 checks pass: `1000 cases:
checksum 650667030, 26012 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer bit as in
the harness, and matches the arms'
random-case checksum.

## Benchmarks

The bench runs the ★ arm on 100
instances of `n = 50000` with 50000
queries each, folding each instance's
true count into the checksum.
`nums[i] = i + 4 * (i / 100) + start`,
with `start` drawn per instance from
the LCG (seed `3532`, taken mod
1000), so gaps are 1 inside each
block of 100 nodes and 5 across a
block boundary; at `max_diff = 1` the
components are exactly those 500
blocks. Queries take `u = (start + i *
99991) % 50000` -- 99991 is coprime
to 50000, so `u` permutes the nodes
-- and `v = u + offset` with `offset
= (i * 37 + start) % 201 - 100`,
clamped to `0..49999`, so about half
the queries stay inside one block
(24,926 of 50,000 true at `start =
0`). That is 5 million nodes and 5
million queries per run. Every
implementation prints `100 instances:
checksum 609955624`; that sink was
verified on the Kāra bench under
`__mir-run` and on the Rust, C and
Python mirrors, and `bench.sh` checks
the compiled Kara sink against the
Rust, C and Go mirrors (and Python)
before timing. Generation is inside
the timed region for every
implementation; it builds the same 5
million two-coordinate queries the arm
then answers, so generation
(allocation-heavy in Kāra, Rust, Go
and Python; flat arrays in C) is the
same order of work as the arm itself.

BENCHTAB

Measured by hand under the build lock (load about 3.2, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 242 ms, Rust 473 ms (503 ms overflow-checks), C 35 ms, Python 3.81 s. Sinks identical across Kara/Rust/C/Python.
Go mirror untested, no Go toolchain.
