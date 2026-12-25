# 3547. Maximum Sum of Edge Values in a Graph

You are given a connected undirected
graph with `n` nodes where each node
is connected to at most two other
nodes. Assign a unique value from `1`
to `n` to each node. The value of an
edge is the product of the values
assigned to its two endpoints, and
the score is the sum of the values of
all edges. Return the maximum score
you can achieve.

```
n = 4, edges = [[0,1],[1,2],[2,3]] -> 23
n = 6, edges = [[0,3],[4,5],[2,0],
    [1,3],[2,4],[1,5]] -> 82
```

In the first example the path takes
the values 1, 3, 4, 2 in order
(products 3 + 12 + 8 = 23). In the
second the graph is a single 6-cycle;
the arrangement 1, 2, 4, 6, 5, 3
around the cycle gives 2 + 8 + 24 +
30 + 15 + 3 = 82.

**Constraints:** `1 <= n <= 5 * 10^4`,
`1 <= m <= n` edges, the graph is
connected, no repeated edges, each
node connected to at most two other
nodes. Each arm is `fn max_score(n:
i64, edges: ref Vec[Vec[i64]]) -> i64`
(the solution arm as
`Solution.max_score`; the brute arm as
`max_score_brute`), keeping LeetCode's
own method name (`maxScore`) for the
question. The answer fits in `i64`:
it is below the square sum
`1^2 + ... + n^2`, about `4.2 * 10^13`
at the maximum `n`. The arms also
handle the degenerate `n = 1` (no
edges, score 0) and `n = 2` (one edge,
score 2) as a generality.

## Approaches

Connected with degree at most two
means the graph is a single path
(`m = n - 1`) or a single cycle
(`m = n`, `n >= 3`) -- there are no
separate components to allocate values
between. With `Q = 1^2 + ... + n^2 =
n(n + 1)(2n + 1) / 6` the maximum score
is `Q - (2n - 1)` on a path and
`Q - (2n - 3)` on a cycle. The pendulum
arrangement `1, 3, 5, ..., 6, 4, 2`
along the path -- smallest values at
the two ends, growing towards the
middle, so the largest values sit
adjacent in the centre -- makes the
edge products `x * (x + 2)` for
`x = 1..n - 2` plus `(n - 1) * n`,
which sums to `Q - (2n - 1)`; closing
the cycle joins the two smallest
values for `1 * 2 = 2` more. The
differential validates the formula
against permutation brute force on
every connected shape with at most 8
nodes (P15), as well as on 1000 random
relabelled paths and cycles.

| file | mechanism |
|---|---|
| `max_score.kara` ★ | closed form: `Q = n(n + 1)(2n + 1) / 6`, answer `Q - (2n - 1)` on a path and `Q - (2n - 3)` on a cycle (`m == n`); only `n` and the edge count are read, O(1) time and space |
| `max_score_solution.kara` | the Solution template's arm: constructive pendulum assignment -- the path or cycle is walked in order (from an endpoint for a path), values `1..n` are filled in from both ends of that order, and the answer is read off literally as the sum over edges of endpoint products; no closed form, O(n + m) |
| `max_score_brute.kara` | the statement literally: plain recursion assigns values `1..n` to nodes `0..n - 1` in every permutation, accumulating each edge's product when its second endpoint is placed; no path-or-cycle or pendulum reasoning, O(n!) |
| `differential.kara` | the three arms against an independent permutation oracle (lexicographic next-permutation, each assignment scored directly over the edge list), fourteen more properties, and an exhaustive sweep of all connected shapes with at most 8 nodes |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: the star arm
needs only `edges.len()` beside `n`;
the Solution arm builds adjacency as
`Vec.filled(n, [])`, walks the path or
cycle with plain index arithmetic, and
fills the pendulum from both ends of
the walked order. The differential's
oracle mutates a `Vec[i64]` in place
through next-permutation with plain
index arithmetic and swaps.

All three arms print the same 3
lines: the two examples above plus a
single node (0), a single edge (2), a
path and a triangle on three nodes
(9, 11), a 4-cycle (25), a path and a
cycle on five nodes (46, 48), a path
on six nodes (80), a path and a cycle
on seven nodes (127, 129), a path and
a cycle on eight nodes (189, 191), a
relabelled 5-path (46) and a
relabelled 4-path (23), in order:
`23 82 0 2 9 11 25 46 48 80 127 129
189 191 46 23`; a big case sweeping
every connected shape with at most 8
nodes (path and cycle on 1..=8 nodes,
each with identity, reversed and
rotated labels, folding every answer)
(`big case: checksum 759733150`); and
1000 random cases from the LCG (seed
`3547`: `n` in `1..=8`, a cycle when
`n >= 3` and the kind draw is 0 mod 3
and a path otherwise, the node order
relabelled by a Fisher-Yates shuffle
driven by the same LCG, so the brute
arm's enumeration stays feasible)
(`1000 random cases: checksum
758312768`). Every checksum folds as
`check = (check * 131 + got + 1) %
1000000007`. `max_score.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: the values `[1..n]` are
stepped through every permutation in
lexicographic order and each complete
assignment is scored directly over the
edge list. No closed form (the star
arm), no pendulum assignment (the
Solution arm), no recursive placement
with partial scores (the brute arm).
1000 random cases from the LCG (seed
`3547`, the same generation as the
harness), plus every connected shape
-- path and cycle on 1..=8 nodes under
identity, reversed and rotated labels
-- each checked against the oracle on
all three arms.

| | property |
|---|---|
| P1 | the three arms equal the permutation oracle |
| P2 | the answer is 0 exactly for the single node, and never negative |
| P3 | the answer is at most the square sum `1^2 + ... + n^2` |
| P4 | the answer beats the identity and reversed assignments |
| P5 | relabelling `i -> n - 1 - i` changes nothing |
| P6 | rotating labels by one changes nothing |
| P7 | reversing the edge list and swapping endpoints changes nothing |
| P8 | the pendulum score by the defining loop (no closed form) gives the answer |
| P9 | the two examples, on every arm |
| P10 | a path on `n` nodes scores `Q - (2n - 1)` |
| P11 | closing that path into a cycle adds exactly 2, giving `Q - (2n - 3)` |
| P12 | each generated case is in the connected domain: `m` is `n - 1` or `n`, degrees at most 2, all nodes reached from node 0 |
| P13 | the arms agree with each other |
| P14 | no edge contributes more than `n * (n - 1)` |
| P15 | every connected shape with at most 8 nodes, all arms against the oracle |

All 22,670 checks pass: `1000 cases:
checksum 758312768, 22,670 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 200
connected graphs generated in the loop
from the LCG (seed `3547`). Each graph
has `n = 10000` nodes in a single
path, or a single cycle when its kind
draw is 0 mod 3, with the node order
along the path or cycle relabelled by
a Fisher-Yates shuffle driven by the
same LCG. The arm itself is O(1) --
it reads only `n` and the edge count
-- so the workload is sized by the
generation: 2 million nodes and about
as many edges per run, generation
inside the timed region for every
implementation. Every implementation
prints `200 cases: checksum 351747107`;
that sink was verified on the compiled
Kara bench binary, the Rust mirror
(plain and overflow-checks), the C
mirror and the Python mirror, and
`bench.sh` checks
the compiled Kara sink against the
Rust, C and Go mirrors before timing.

BENCHTAB

Measured by hand under the build lock (load about 2.6-2.9, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 112 ms, Rust 37 ms (39 ms overflow-checks), C 11 ms, Python 1451 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
