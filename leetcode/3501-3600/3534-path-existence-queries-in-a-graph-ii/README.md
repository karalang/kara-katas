# 3534. Path Existence Queries in a Graph II

You are given an integer `n`
representing the number of nodes in
a graph, labeled from `0` to `n - 1`.

You are also given an integer array
`nums` of length `n` and an integer
`maxDiff`. Note that `nums` is
**not** sorted.

An undirected edge exists between
nodes `i` and `j` if the absolute
difference between `nums[i]` and
`nums[j]` is at most `maxDiff`
(that is, `|nums[i] - nums[j]| <=
maxDiff`).

You are also given a 2D integer
array `queries`. For each query
`queries[i] = [u_i, v_i]`, find the
**minimum** number of edges on a
path between nodes `u_i` and `v_i`.
If no path exists, the answer for
that query is `-1`.

Return an array `answer`, where
`answer[i]` is the result of the
`i`-th query.

```
n = 5, nums = [1,8,3,4,2], maxDiff = 3,
  queries = [[0,3],[2,4]]   -> [1,1]
n = 5, nums = [5,3,1,9,10], maxDiff = 2,
  queries = [[0,1],[0,2],[2,3],[4,3]]
                            -> [1,2,-1,1]
n = 3, nums = [3,6,1], maxDiff = 1,
  queries = [[0,0],[0,1],[1,2]]
                            -> [0,-1,-1]
```

In the first example `|1 - 4| = 3`
and `|3 - 2| = 1`, so both queries
are single edges. In the second,
`5` reaches `1` in two edges via
`3`, nothing reaches `9` or `10`
from the `{5, 3, 1}` side, and
`|10 - 9| = 1`. In the third the
self query is `0` and no two
distinct values are within `1`, so
the other queries are `-1`.

**Constraints:** `n <= 10^5`;
`queries.length <= 10^5`;
`0 <= nums[i], maxDiff <= 10^5`;
each query's endpoints are node
labels in `0..n`. Each arm is
`fn path_existence_queries_ii(n: i64,
nums: ref Vec[i64], max_diff: i64,
queries: ref Vec[Vec[i64]]) ->
Vec[i64]` (the solution arm as
`Solution.path_existence_queries_ii`;
the brute arm as
`path_existence_queries_ii_brute`).
The arms also handle the
out-of-constraint empty graph and
empty query list (both answer `[]`).

## Approaches

Sorting the nodes by value turns
every edge into a jump along the
sorted order: from sorted position
`p` one edge reaches any position
whose value is at most `vals[p] +
max_diff`. A shortest path always
jumps as far as possible -- landing
farther along can only help, since
every node reachable from a nearer
landing is also within `max_diff`
of the farther one or past it -- so
the distance between two sorted
positions is the number of
farthest-reach jumps needed to cover
the gap. Wherever a sorted gap
exceeds `max_diff` no edge crosses
it, and the positions on either side
lie in different components. The
three arms use that picture three
different ways; only the brute arm
materializes the graph itself.

| file | mechanism |
|---|---|
| `path_existence_queries_ii.kara` ★ | sort `(value, index)` pairs, record each node's sorted position, split components at sorted gaps over `max_diff`, compute every position's farthest reach with a two-pointer sweep, build the binary-lifting table `up[k][p]` (where `2^k` farthest jumps from `p` land), and count each query's jumps by lifting while the jump lands short of the target, plus one last edge; O((n + queries) log n) time, O(n log n) space |
| `path_existence_queries_ii_solution.kara` | the Solution template's arm: the same sort and positions, but no reach array, no components and no lifting table -- each query repeats the greedy farthest jump, locating every jump by binary search over the sorted values, and a jump that cannot move means a gap over `max_diff` blocks the way (`-1`); O(n log n + total jumps * log n) time, O(n) space |
| `path_existence_queries_ii_brute.kara` | the statement literally: build the explicit adjacency list (an edge for every pair within `max_diff`), then answer each query with a plain breadth-first search from its first node; no sorting, no jumps, no components; O(n^2 + queries * (n + edges)) time, O(n + edges) space |
| `differential.kara` | the three arms against an independent oracle (Floyd-Warshall all-pairs relaxation over the full distance matrix -- no sorting or jumps, no adjacency list or BFS), fifteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written:
sorting a `Vec[(i64, i64)]` of
`(value, index)` pairs with
`pairs.sort()` (lexicographic, so
equal values keep index order),
building the lifting table as a
`Vec[Vec[i64]]` and reading it back
as `up[k - 1][up[k - 1][p]]` and
`up[k][cur]`, the four-tuple return
`(i64, Vec[i64], i64, Vec[Vec[i64]])`
from the harness's `random_case`
destructured as `let (n, nums,
max_diff, queries) = ...`, nested
`Vec[Vec[Vec[i64]]]` query-case
literals, `answers.iter().map(|v|
f"{*v}").collect()` with
`f"[{parts.join(",")}]"` to print
each answer list, and the brute
arm's `Vec[Vec[i64]]` adjacency list
searched with a `Vec[i64]` queue and
a head index. No diagnostic was hit
in any arm, the differential, or the
bench, and no feature gap was hit
and no silent workaround is hidden
anywhere.

All three arms print the same 3
lines: the three examples above plus
`n = 1, [0], maxDiff = 0, [[0,0]]`
(self only), `[0,5]` at `maxDiff =
5` (boundary, both directions) and
`[0,6]` at `maxDiff = 5` (just past
it), duplicates `[7,7,7,9]` at
`maxDiff = 0`, the unsorted chain
`[40,0,30,10,20]` at `maxDiff = 10`
(4, 3 and 4 edges), `[8,0,5,2,6,3]`
at `maxDiff = 3` (farthest jumps:
3, 2 and 3 edges), a mid gap
`[0,1,10,11]` at `maxDiff = 1`, all
equal `[4,4,4]` at `maxDiff = 0`, an
empty query list, the empty graph
(out of constraint), `[0,100000]` at
`maxDiff = 100000` and at `99999`,
the descending chain
`[60,50,40,30,20,10,0]` at
`maxDiff = 15` (one sorted step per
edge: 6, 6 and 3), `[4,0,2,1,3]` at
`maxDiff = 2` (2 edges, not 4), and
`[0,0,5,5]` at `maxDiff = 4`, in
order: `[1,1] [1,2,-1,1] [0,-1,-1]
[0] [1,1] [-1] [1,-1,0] [4,3,4]
[3,2,3] [-1,1,1] [1,1] [] [] [1]
[-1] [6,6,3] [2] [-1,1,1]`; a big
case, 10 graphs of `n = 400` with
values in `0..2000` and `maxDiff =
25`, 400 queries each, all drawn
from the LCG (seed `1234567`: the
400 values, then the 400 endpoint
pairs) (`big case: checksum
812377228`); and 1000 random cases
from the LCG (seed `3534`: `n` in
`1..=12` drawn first, then `n`
values in `0..=20`, then `maxDiff`
in `0..=6`, then the query count in
`1..=12`, then that many endpoint
pairs, the small value range making
edges, duplicates, gaps and
multi-edge paths all common) (`1000
random cases: checksum 818850357`).
The checksum folds in each answer as
`check = (check * 131 + answer + 2)
% 1000000007`, the `+ 2` keeping
`-1` answers positive in the fold.
`path_existence_queries_ii.py`
mirrors the ★ arm (sort, components,
two-pointer reach, binary lifting)
with identical generation, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: Floyd-Warshall over the full
distance matrix, initialized to `0`
on the diagonal, `1` where the
values differ by at most `maxDiff`,
and infinity elsewhere, then relaxed
through every intermediate node, with
unreached pairs reported as `-1`. No
sorting or jumps (the star and
solution arms), no adjacency list or
BFS (the brute arm). 1000 random
cases from the LCG (seed `3534`:
`n` in `1..=8` drawn first, then `n`
values in `0..=12`, then `maxDiff`
in `0..=4`), with every ordered pair
of nodes queried, so the full
distance matrix is compared.

| | property |
|---|---|
| P1 | the three arms equal the Floyd-Warshall oracle, entry by entry |
| P2 | every self query answers `0` |
| P3 | the distance matrix is symmetric |
| P4 | off-diagonal answers are `-1` or between `1` and `n - 1` |
| P5 | distinct nodes answer `1` exactly when joined by an edge |
| P6 | paths concatenate: reachable via a middle node implies reachable, within the sum |
| P7 | unreachable from a node stays unreachable from anything reaching it |
| P8 | reversing the node order remaps the matrix the same way |
| P9 | shifting all values, and scaling values and `maxDiff` together, change nothing |
| P10 | a larger `maxDiff` never lengthens a path or disconnects a pair |
| P11 | a huge `maxDiff` joins every distinct pair directly |
| P12 | `maxDiff = 0` joins exactly the equal-valued distinct pairs |
| P13 | appending a duplicate node changes no distance among the originals |
| P14 | the arms agree with each other |
| P15 | reversing the query order reverses the answer list |
| P16 | the empty graph and a single node answer `[]` and `[0]` on every arm |

All 512,118 checks pass: `1000
cases: checksum 319092992, 512118
checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 10
rounds of `n = 50000` nodes whose
values are the even numbers
`0..99998` in permuted order --
`nums[i] = ((start + i * 49999) %
50000) * 2`, with `start` drawn per
round from the LCG (seed `3534`);
49999 is coprime to 50000, so the
values are a permutation without any
deduplication work in generation.
With `maxDiff = 7` one edge advances
at most 3 sorted positions, so the
graph is one long chain and distant
queries need up to ~16666 edges --
the lifting table, not a component
shortcut, decides every answer.
Each round then draws 50000 query
endpoint pairs from the same LCG, so
a run sorts 500000 nodes, builds 10
lifting tables of 16 x 50000, and
answers 500000 queries. Every
implementation prints `10 rounds:
checksum 909313074`; that sink was
verified on the Kāra bench under
`__mir-run` and on the Rust, C and
Python mirrors, and `bench.sh`
checks the compiled Kara sink
against the Rust, C and Go mirrors
before timing. Generation is inside
the timed region for every
implementation; it builds the same
500000 values and 500000 two-endpoint
queries the arm then sorts and
answers (flat arrays in C), so
generation is the same order of work
as the sort itself, while the
500000 lifting walks are the part
only this problem has.

BENCHTAB

Measured by hand under the build lock (load about 3.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 250 ms, Rust 249 ms (278 ms overflow-checks), C 147 ms, Python 2.76 s. Sinks identical across Kara/Rust/C/Python. Go mirror untested, no Go toolchain.
