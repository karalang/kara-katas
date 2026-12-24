# 3419. Minimize the Maximum Edge Weight of Graph

Given a directed graph of `n` nodes and weighted
edges `[a, b, w]` (`a -> b` with weight `w`), remove
edges so that node 0 is reachable from every node
and each node keeps at most `threshold` outgoing
edges. Return the smallest possible value of the
largest remaining edge weight, or -1 when no such
removal exists.

```
n = 5, edges = [[1,0,1],[2,0,2],[3,0,1],[4,3,1],[2,1,1]], threshold = 2  ->  1
n = 5, edges = [[0,1,1],[0,2,2],[0,3,1],[0,4,1],[1,2,1],[1,4,1]], threshold = 1  ->  -1
n = 5, edges = [[1,2,1],[1,3,3],[1,4,5],[2,3,2],[3,4,2],[4,0,1]], threshold = 1  ->  2
```

In the first example keeping `1->0`, `3->0`, `4->3`
and `2->1` (all weight 1) reaches 0 from everywhere.
In the second, no edge points back towards 0 at all.
The third keeps `1->2`, `2->3`, `3->4`, `4->0`, whose
largest weight is 2; dropping the `[3,4,2]` edge
from it makes node 3 a dead end that 1 and 2 both
lead into, and the answer becomes -1.

**Constraints:** `n, edges.length <= 10^5`;
`1 <= w <= 10^6`; `1 <= threshold`. Each arm is
`fn min_max_weight(n: i64, edges: Vec[Vec[i64]],
threshold: i64) -> i64` (the solution arm as
`Solution.min_max_weight`; the brute arm as
`min_max_weight_brute`). The arms also handle the
edges of the statement the constraints exclude:
`n <= 1` answers 0 (nothing has to move), and
`threshold == 0` with `n > 1` answers -1.

The threshold is the trap that is not one: it never
binds when it is at least 1. If 0 is reachable from
every node within some cap, keep for each node other
than 0 a single outgoing edge on one of its paths to
0; the kept edges form a spanning arborescence
directed at the root, every node keeps at most one
outgoing edge, and no kept edge exceeds the cap. So
the problem is exactly: the smallest cap `C` such
that every node reaches 0 using only edges of weight
at most `C` -- equivalently, the maximum over nodes
of the minimax path weight to 0. All three arms
compute that, in three different shapes, and the
differential's oracle enforces the threshold
literally to keep the arborescence argument honest.

## Approaches

| file | mechanism |
|---|---|
| `minimize_the_maximum_edge_weight_of_graph.kara` ★ | binary search the cap over `[0, max weight]`, testing each cap by DFS from 0 on the reversed graph over edges of weight at most cap ("0 reachable from all" reversed is "all reachable from 0"). Feasibility is monotone in the cap. O((n + E) log W) time, O(n + E) space |
| `minimize_the_maximum_edge_weight_of_graph_solution.kara` | the Solution template's arm: minimax Dijkstra on the reversed graph. `dist[v]` is the smallest cap under which `v` reaches 0; stepping over an edge of weight `w` costs `max(dist, w)` instead of `dist + w`, and the usual greedy extraction order still works because that cost is monotone. A smallest-first `PriorityQueue[(i64, i64)]` of `(dist, node)` drives it, stale entries skipped on pop; the answer is the largest `dist`, or -1 if one stays infinite. O(E log n) |
| `minimize_the_maximum_edge_weight_of_graph_brute.kara` | try every distinct edge weight as the cap, smallest first, testing each literally: mark 0, then rescan the whole edge list again and again marking any node with an edge within cap into a marked node, until a scan marks nothing. No adjacency, no search. O(distinct weights · n · E) worst case; the harness graphs stay small |
| `differential.kara` | the three arms against a subset-enumeration oracle (every subset of edges scored against the literal statement, threshold included), ten more properties, and two 5000-node chains on the two fast arms |

Idiomatic probing notes. Reversed adjacency as
`Vec[Vec[(i64, i64)]]` built with
`Vec.filled(n, Vec.new())` works as written, and the
filled rows are independent copies: pushing into
`filled[0]` leaves `filled[1]` empty (probed), so no
`(0..n).map(|_i| Vec.new()).collect()` dance is
needed. Tuple entries push and destructure directly
(`rev[e[1]].push((e[0], e[2]))`, `let (a, w) =
rev[u][i]`), the DFS stack is a plain `Vec[i64]`
with `stack.pop().unwrap()`, and `Vec[bool]` seen
sets, `weights.sort()`, `weights.contains(want)` and
`reversed.reverse()` all check as written. The
priority queue's smallest-first spelling is the one
surprise: `PriorityQueue.min_first()` is
`error[E0236]: no associated function 'min_first' on
type 'PriorityQueue'; a queue that pops the smallest
first is 'PriorityQueue.new()' ('new' pops the
smallest first, 'max_first' the largest)`, so the
solution arm uses `PriorityQueue.new()` and relies
on tuple order `(dist, node)` for tie-breaking.
Passing `edges` to the arms borrows it, so the
differential passes it bare; `edges.clone()` at a
call site draws a `warning[redundant_clone]` and the
clones that remain are the ones that mutate their
copy. `karac fmt --check` would collapse the
harness's shown-case list onto fewer lines, exactly
as it would for the neighbouring katas; it stays in
the pattern's one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus the third example without `[3,4,2]`,
`n = 2` with `[[1,0,7]]`, with only `[[0,1,7]]`, and
with parallel `[[1,0,7],[1,0,3]]`, a self-loop case
`[[1,1,1],[2,0,5],[1,0,9]]`, a detour beating the
direct edge `[[1,2,4],[2,0,6],[1,0,10]]`, a cycle
with no route to 0, `n = 1` with no edges,
`threshold = 0`, `threshold = 5`, a chain
`[[1,2,8],[2,3,2],[3,0,5]]`, a diamond through node
3, and a single weight-`10^6` edge
(`1 -1 2 -1 7 -1 3 9 6 -1 0 -1 3 8 4 1000000`); a
big case of `n = 60` where each node `i > 0` links
to `i - 1` with weight `(37i % 50) + 1`, straight to
0 with weight `(53i % 97) + 1`, and sideways to
`(i + 7) % 60` with weight `(29i % 31) + 1`
(`big case: 31`) -- at most 97 distinct weights over
177 edges keeps the brute arm's fixpoint scans
feasible; and 2000 random cases from the LCG (`n` in
2..8, up to 14 edges, weights in 1..10, threshold in
0..2 so the `threshold == 0` dead end is exercised)
(`2000 random cases: checksum 482223041`). Answers
can be -1, so the checksum folds each one in as
`check = ((check * 131 + got) % 1000000007 +
1000000007) % 1000000007`, back into range.
`minimize_the_maximum_edge_weight_of_graph.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a subset-enumeration oracle: every subset of the
edges is checked against the literal statement -- no
node keeps more than `threshold` outgoing edges,
every node reaches 0 through kept edges (fixpoint
marking backwards from 0), cost is the largest kept
weight -- and the cheapest feasible subset wins. No
arm enumerates subsets, and none enforces the
threshold beyond the `threshold == 0` case, so this
is the check that the arborescence argument
(threshold >= 1 never binds) is sound. 1500 random
cases from the LCG (`n` in 2..7, up to 10 edges so
the oracle's 1024 subsets stay feasible, weights in
1..9, threshold in 0..2), plus two 5000-node chains
before the loop -- `i -> i - 1` with weight
`(i % 97) + 1` answering 97, and the same chain with
node 1's only edge removed answering -1 -- on the
two fast arms; the brute arm is not asked, its
distinct-weight fixpoint scans are cubic there.

| | property |
|---|---|
| P1 | the three arms equal the subset-enumeration oracle |
| P2 | bounds: -1, or a weight some edge actually carries, between 1 and the maximum |
| P3 | the threshold never binds above 1: `threshold + 5` answers exactly as `threshold = 1` |
| P4 | scaling every weight by 3 scales the answer by 3, and -1 stays -1 |
| P5 | a weight-1 edge straight to 0 from every node makes the answer 1 |
| P6 | an edge out of 0 is never kept: adding `[0,1,999]` changes nothing |
| P7 | edge order does not matter (reversed list, solution arm) |
| P8 | relabeling the non-root nodes (rotating `1..n-1`) changes nothing (brute arm) |
| P9 | duplicating every edge changes nothing |
| P10 | raising every weight by 5 raises the answer by 5, and -1 stays -1 |
| P11 | the arms agree |

All 22,504 checks pass: `1500 cases: checksum
644776384, 22504 checks over 3 arms: 0 failures`
(15 checks per case, plus the 4 chain checks).

## Benchmarks

The bench runs the ★ arm on 3 graphs from the LCG,
each `n = 20000` with 100000 edges (the constraint
maximum on edges): a chain `i -> i - 1` so the answer
always exists, plus 80001 random edges, threshold 1,
weights `1 + next % 1000000` (at most 32768 from this
LCG, whose `next` tops out at 32767). Every
implementation prints `3 queries: checksum
566445170`; that sink was verified identical across
the Kara, Rust, C and Python mirrors. Generation is
inside the timed region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 0.9-1.4, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 130 ms, Rust 116 ms, C 67 ms, Python 2.56 s. The Go mirror is written but untested -- no Go toolchain on this machine.
