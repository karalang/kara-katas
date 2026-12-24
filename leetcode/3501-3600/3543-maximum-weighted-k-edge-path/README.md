# 3543. Maximum Weighted K-Edge Path

You are given a directed acyclic graph
with `n` nodes and weighted edges
`[u, v, w]`. Find the maximum total
weight of a path that uses exactly `k`
edges and whose total weight is strictly
less than `t`. Return that maximum, or
`-1` if no such path exists. A path may
start at any node.

```
n = 3, edges = [[0,1,1],[1,2,2]],
    k = 2, t = 4 -> 3
n = 3, edges = [[0,1,2],[0,2,3]],
    k = 1, t = 3 -> 2
n = 3, edges = [[0,1,6],[1,2,8]],
    k = 1, t = 6 -> -1
```

In the first example the only 2-edge
path is `0 -> 1 -> 2` with total 3,
which is below 4. In the second, the
edge of weight 3 does not count, since
3 is not strictly less than 3, so the
answer is the weight-2 edge. In the
third, neither single edge is below 6.
With `k = 0` the empty path always
qualifies (as `t >= 1`), so the answer
is 0.

**Constraints:** `n <= 300`, at most 300
edges, weights `1 <= w <= 10`,
`k <= 300`, `t <= 600`, the graph is a
DAG with no duplicate edges. Each arm
is `fn max_weight(n: i64, edges: ref
Vec[Vec[i64]], k: i64, t: i64) -> i64`
(the solution arm as
`Solution.max_weight`; the brute arm as
`max_weight_brute`), keeping LeetCode's
own method name (`maxWeight`) for the
question. None of the arms needs the DAG
assumption: the exact edge count bounds
every walk they consider.

## Approaches

Two numbers decide everything: how many
edges have been taken, and what they sum
to. The strict bound only ever discards
totals at or past `t`, and since weights
are positive a discarded prefix can
never become acceptable again. The
three arms explore the (node, edges,
total) space three different ways.

| file | mechanism |
|---|---|
| `max_weight.kara` ★ | boolean DP over (node, sum) iterated exactly `k` steps: every node starts reachable at sum 0, each step extends every reachable `(u, s)` along every edge into a fresh table; only `width = min(t, 10k + 1)` sum columns are kept, so landing at or past `width` is exactly the strict rule; O(k * E * width) time, O(n * width) space |
| `max_weight_solution.kara` | the Solution template's arm: memoized DFS over (node, edges_left, budget), where budget is the largest further total still allowed (`t - 1` at each start, so strictness is spent once, up front); results in a `Map` keyed by the state triple, since the full `n * (k + 1) * t` grid is 54 million cells at the maxima while a search visits only the budgets its paths produce |
| `max_weight_brute.kara` | the statement literally: plain recursion enumerates every walk of exactly `k` edges from every start, no memo and no sharing; the only shortcut is not extending a prefix already at or past `t`, which positive weights make hopeless |
| `differential.kara` | the three arms against an independent oracle (adjacency-matrix exact-step reachable sets advanced by a triple loop over from/to/sum), fourteen more properties |

The star arm's width cap leans on the
constraint `w <= 10`: `k` edges sum to
at most `10k`, so columns past `10k`
would stay unreachable anyway. The
differential's scaling property (P9)
therefore asks the Solution arm, whose
budgeted search has no weight cap.

Idiomatic probing notes. Everything
probed worked as written, and no feature
gap was found: `Vec.filled(n,
Vec.filled(t, false))` gives independent
rows (setting one row's cell does not
leak into another), `Map[i64, i64]` with
`Map.new()`, `insert`, and `get`
returning an `Option` matched by
`if let Some(v) = memo.get(key)` (and
`unwrap_or` on the same `Option`),
adjacency as `Vec[Vec[(i64, i64)]]` with
tuple fields `e.0`/`e.1`, `t.min(10 * k
+ 1)` on `i64`, and the harness's
`shown.iter().map(|x| f"{*x}").collect()`.
The arms keep the table flat
(`node * width + s`) rather than nested,
matching the corpus's other DP tables.

All three arms print the same 3 lines:
the three examples above plus `k = 0`
with no edges and with an edge present,
no edges and a single node at `k = 1`, a
unit edge against `t = 1` and `t = 2`, a
2-edge chain asked for `k = 3`, a heavy
route of total 20 against a light route
of total 2 at `t = 15` and `t = 21`, the
best edge in a disconnected component, a
3-edge chain of 5s beside a direct edge
of 10 at `k = 3` and `k = 1`, two 10s
against `t = 20` and `t = 21`, and a
unit edge at `t = 600`, in order: `3 2
-1 0 0 -1 -1 -1 1 -1 2 20 9 15 10 -1 20
1`; a big case (`n = 24`, a backbone
chain plus LCG edges, seed `1234567`,
`k = 8`, sweeping `t` over `1..=81` and
folding every answer, so the strict
boundary is crossed at every reachable
total) (`big case: checksum 420336749`);
and 1000 random cases from the LCG
(seed `3543`: `n` in `2..=10`, an edge
`i -> j` for `i < j` whenever the draw
is even, weight `1..=10` from the next
draw, then `k` in `0..=5` and `t` in
`1..=60`, so the graph is a DAG with no
duplicate edges and the brute arm's
enumeration stays feasible) (`1000
random cases: checksum 809247944`).
Every checksum folds as `check = (check
* 131 + got + 1) % 1000000007`; the `+1`
keeps a `-1` answer from folding in as
a negative term. `max_weight.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
the edges are first written into an
adjacency matrix (0 for no edge, since
weights are at least 1), then exact-step
reachable (node, sum) sets are advanced
by a triple loop over (from, to, sum)
reading weights out of the matrix. No
edge-list scan (the star arm), no
budgeted recursion (the Solution arm),
no walk enumeration (the brute arm).
1000 random cases from the LCG (seed
`3543`, the same generation as the
harness).

| | property |
|---|---|
| P1 | the three arms equal the matrix oracle |
| P2 | the answer is `-1`, or lies in `0 <= ans < t` and `ans <= 10k` |
| P3 | `k = 0` answers 0 whatever the graph |
| P4 | at `t = 1` only `k = 0` answers anything but `-1` |
| P5 | loosening `t` by 5 never lowers the answer |
| P6 | at `t = 10k + 1` the answer is the heaviest `k`-edge walk outright, kept by tightening to one past it |
| P7 | relabelling `i -> n - 1 - i` and flipping every edge changes nothing |
| P8 | an extra isolated node changes nothing |
| P9 | doubling every weight at bound `2t - 1` doubles the answer (asked of the Solution arm; see the width-cap note) |
| P10 | with no edges, only the empty walk exists |
| P11 | `k > n - 1` answers `-1` on a DAG |
| P12 | the three examples, on every arm |
| P13 | at `k = 1` the answer is the heaviest single edge below `t`, read off the edge list |
| P14 | the arms agree |
| P15 | tightening `t` to one past the answer keeps the answer |

All 26,000 checks pass: `1000 cases:
checksum 809247944, 26000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 80 DAGs
generated in the loop from the LCG
(seed `3543`). Each case has `n = 100`:
a backbone chain `i -> i + 1` whose
weights are drawn first, so 20-edge
walks certainly exist (a sparse random
DAG on 100 nodes rarely has one), then
for each pair `j >= i + 2` one draw, an
edge `i -> j` when the draw is 0 mod
24, weight from the next draw — about
300 edges, no duplicates. The arm is
asked `k = 20`, `t = 600`, so its table
is `width = min(600, 201) = 201` columns
and each case is about `20 * 300 * 201`
boolean transitions. Generation is
inside the timed region for every
implementation. The Python mirror keeps
each table row as an `int` bitmask of
reachable sums, so extending along an
edge is a shift and an or; the other
mirrors keep the flat boolean table.
Every implementation prints `80 cases:
checksum 574795266`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror, the
C mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go mirrors
before timing. The workload is sized so
the compiled mirrors run in the low
hundreds of milliseconds.

BENCHTAB

Measured by hand under the build lock (load about 2.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 127 ms, Rust 101 ms (107 ms overflow-checks), C 99 ms, Python 234 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
