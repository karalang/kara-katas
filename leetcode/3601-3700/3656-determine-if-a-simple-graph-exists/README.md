# 3656. Determine if a Simple Graph Exists


**Premium problem -- statement not
directly readable.** LeetCode 3656 is
premium, so the official statement,
examples, and constraints could not be
read from LeetCode itself. What public
mirrors verify is the shape: a Medium
graph problem whose C++ signature is
`bool simpleGraphExists(vector<int>&
degrees)`, solved in the mirror by the
Erdos-Gallai theorem with sorting,
prefix sums, and two pointers, and
described as asking whether an array of
vertex degrees can describe a simple
undirected graph with no loops or
duplicate edges. The statement below is
that verified shape in this kata's own
words; the examples are illustrative,
chosen and checked here (complete graph,
odd sum), not quoted LeetCode examples;
and no numeric constraints are claimed,
since none could be verified -- the arms
are written for general `i64` degree
sequences and tested at length 100000 as
this kata's own ceiling check, not as a
quoted bound.

You are given an integer array
`degrees`. Return `true` if there exists
a simple undirected graph -- no
self-loops, no parallel edges -- whose
vertices have exactly these degrees, and
`false` otherwise. Such a sequence is
called graphical.

```
degrees = [3,3,3,3] -> true
degrees = [1,1,1] -> false
```

In the first illustrative example the
complete graph K4 gives every vertex
degree 3. In the second the degree sum
is 3, odd, but every edge contributes 2
to the sum, so no graph exists.

**Constraints:** not verified (premium;
see the flag above) -- none are quoted
here rather than fabricated. Each arm is
`fn simple_graph_exists(degrees: ref
Vec[i64]) -> bool` (the solution arm as
`Solution.simple_graph_exists`; the
brute arm as
`simple_graph_exists_brute`). The arms
also answer degenerate cases outside any
plausible constraints: the empty
sequence is the empty graph (`true`),
and a negative degree answers `false`.
Degree sums and the Erdos-Gallai
right-hand sides fit comfortably in an
`i64` at any tested scale (at length
100000 the largest term, `k(k - 1)`, is
about `10^10`).

Two classical theorems decide
graphicality. Erdos-Gallai: with the
degrees sorted descending, `d1 >= d2 >=
... >= dn`, the sequence is graphical
exactly when the sum is even and for
every `k`, `sum_{i<=k} d_i <= k(k - 1) +
sum_{j>k} min(d_j, k)` -- the `k`
largest degrees can spend at most `k(k -
1)` stubs among themselves and at most
`k` stubs into each remaining vertex.
Havel-Hakimi: a largest-degree vertex
can always be joined to the other
largest-degree vertices, so spending its
degree against them and recursing on the
residual sequence preserves
graphicality. Either theorem also
subsumes the obvious necessary
conditions -- even sum, no degree
reaching `n` -- which the differential
checks separately as properties.

## Approaches


The star arm is Erdos-Gallai with the
tail sum maintained by two pointers.
After copying and sorting descending, it
scans `k` from 1 to `n` keeping `lhs`,
the sum of the `k` largest degrees, and
splits the tail contribution `sum_{j>k}
min(d_j, k)` into the part already known
to sit below `k` (counted whole,
`suffix2`, accumulated by a pointer
walking in from the small end) and the
tail vertices still at or above `k`
(counted at `k` apiece); when that
second group is empty the remaining tail
total `suffix1` is the whole
contribution. One sort and one linear
scan decide every inequality. The
Solution arm is Havel-Hakimi instead:
repeatedly sort descending, spend the
largest degree `v` against the next `v`
entries, zero it, and repeat, failing if
any entry goes negative or `v` reaches
the vertex count. It constructs the
graph edge by edge where the star arm
only checks inequalities, and pays a
re-sort per vertex for it. The brute arm
is the statement literally: vertices are
settled in order, and when vertex `v` is
reached its residual degree is exactly
how many neighbours it still needs among
later vertices, so the search tries
every choice of that many later vertices
with residual degree to spare,
decrementing both ends of each chosen
edge and backtracking. It assumes
neither theorem, which is what lets it
validate them. The differential checks
all three against an independent oracle
that states Erdos-Gallai directly,
recomputing each inequality's whole
right side by scanning the tail -- no
two-pointer maintenance, no reduction,
no adjacency search.

| file | mechanism |
|---|---|
| `simple_graph_exists.kara` ★ | Erdos-Gallai: copy, sort descending, one scan maintaining `lhs` and the tail sum `sum min(d_j, k)` with a second pointer from the small end; `O(n log n)` time, `O(n)` space |
| `simple_graph_exists_solution.kara` | the Solution template's arm: Havel-Hakimi reduction, each round sorting descending and spending the largest degree against the next-largest entries; `O(n^2 log n)` time, `O(n)` space |
| `simple_graph_exists_brute.kara` | literal definition: backtracking adjacency construction, vertex by vertex, choosing each vertex's remaining neighbours among later vertices; exponential, small sequences only |
| `differential.kara` | the three arms against an independent oracle (Erdos-Gallai stated directly, each right side recomputed by scanning the tail -- no two-pointer suffixes, no Havel-Hakimi rounds, no adjacency search), twenty properties in all, plus the structured harness cases, degenerate inputs, length-100000 ceiling cases on the star arm, the 200 big-case arrays, and the 1000 random cases |

Idiomatic probing notes. Copying the
borrowed array with `for x in degrees`,
descending `d.sort_by(|a, b| b.cmp(a))`,
a `while` two-pointer walk,
`d[j].min(k)`, and printing a bool with
`f"{ans}"` in the star arm and oracle;
in-place decrement `d[i] -= 1` in the
Solution arm; and mutual recursion
carrying `mut ref Vec[i64]` residual
degrees with decrement/restore around
the recursive call in the brute arm (its
L0002 mutual-recursion note suppressed
with the
`#[allow(mutual_recursion_note)]` the
diagnostic itself suggests) were all
probed with `karac check` and runs and
work as written. One gap: the Solution
arm's natural first form, a `while true`
loop returning on every path, is
rejected with E0213 (the body can
complete without producing a value) --
karac does not treat `while true` as
diverging. The arm therefore bounds its
rounds by `n`, which the algorithm
guarantees anyway since each round
zeroes one vertex; the gap is recorded
here and in the arm's comments, not
silently routed around (classification:
missing diverging-loop recognition).

All three arms print the same 3 lines.
The first line is the two illustrative
examples (true, false) plus extras, in
order: a triangle (true); a single
isolated vertex (true); a single vertex
asking for a loop (false); two isolated
vertices (true); a single edge (true); a
path on three vertices (true); `[3, 2,
2, 1]` (true); `[3, 3, 3, 1]`, where the
three hubs cannot all be fed (false);
the star K1,4 (true); `[4, 4, 1, 1]`,
whose hubs need the leaves twice over
(false); a path on four vertices (true);
a star K1,3 (true); K6 (true); a 6-cycle
(true); `[1, 2, 3, 4]` at odd sum
(false); `[4, 3, 2, 1, 0]`, where the
degree-4 vertex must touch the isolated
one (false); `[3, 3, 2, 2]` (true); the
star K1,6 (true); an edge beside an
isolated vertex (true); and `[2, 0, 0]`,
a hub with nobody to touch (false):
`true false true true false true true
true true false true false true true
true true false false true true true
false`; a big case folding 200
deterministic arrays of length 10,
`degrees[i] = (3i + 5t + i * t) % 10`
for `t` in `0..200` (`big case: checksum
411802335`); and 1000 random cases from
the LCG (seed `3656`: length uniform in
`1..8`, each degree uniform in `0..n`,
small enough for the brute arm's
adjacency search, with 135 of the 1000
answers true) (`1000 random cases:
checksum 342080455`). Every checksum
folds an answer as `check = (check * 131
+ (ans ? 1 : 0)) % 1000000007`.
`simple_graph_exists.py` mirrors the ★
arm and its output is byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it sorts descending and, for each
`k`, recomputes the Erdos-Gallai right
side `k(k - 1) + sum_{j>k} min(d_j, k)`
by scanning the whole tail. It does
share the theorem with the star arm; the
brute arm, which builds adjacency
choices literally, is what validates
that theorem against the statement, and
the Solution arm's constructive
Havel-Hakimi reduction is a second
independent mechanism, and both agree
with the oracle on every case. Cases are
1000 random cases from the LCG (seed
`3656`, the same generation as the
harness), the 200 deterministic big-case
arrays, the structured harness cases,
degenerate inputs (the empty sequence,
negative degrees, single vertices), and
ceiling cases (length 100000 on the star
arm: a cycle, a perfect matching, the
complete graph, and a hub beside
isolated vertices; length 400 on the
Solution arm, whose re-sorting rounds
make the full ceiling impractical; brute
arm excluded, since its search is for
small sequences). The checksum folds in
each oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal adjacency check) |
| P4 | the arms agree with each other |
| P5 | the illustrative examples, true and false |
| P6 | an odd degree sum is never graphical |
| P7 | a degree of `n` or more is never graphical |
| P8 | reversing the sequence changes nothing |
| P9 | appending an isolated vertex changes nothing |
| P10 | the complement sequence `n - 1 - d_i` is graphical exactly when the original is |
| P11 | the empty graph and the complete graph on `n` vertices always exist |
| P12 | the star arm is deterministic |
| P13 | each generated case is in the valid domain |
| P14 | the structured harness cases, all arms against the oracle |
| P15 | the 200 big-case arrays, all arms against the oracle, folding to the harness big checksum |
| P16 | degenerate inputs against the oracle, and ceiling cases on the star and Solution arms |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P18 | true and false answers both actually occur among the random cases (135 and 865) |
| P19 | a graphical sequence has even sum and maximum degree below `n` |
| P20 | sorting the sequence changes nothing |

All 15,694 checks pass: `1000 cases:
checksum 342080455, 15694 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 60 cases
generated in the loop. Each case has `n
= 20000` degrees drawn from the LCG
seeded `3656` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across
cases, each degree `draw % 1000`. If a
case's degree sum is odd, its first
degree is bumped by one during
generation, so no case exits early on
parity: every case pays the descending
sort and the full Erdos-Gallai scan, and
in fact every case is graphical --
degrees capped at 1000 on 20000 vertices
leave every inequality slack -- so the
sink folds sixty 1s. The sort dominates;
the scan is linear with a small
constant. Generation is inside the timed
region for every implementation. The
sink folds every answer as `check =
(check * 131 + (ans ? 1 : 0)) %
1000000007`. Every implementation prints
`60 cases: checksum 610972133`; that
sink was verified on the Kara bench
source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the
C mirror (`clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5, Python
median of 3; KARAC_AUTO_PAR=0; VM load
~1.1, relative only; sinks identical
kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 37 ms |
| Rust (`rustc -O`) | 66 ms |
| Rust (`rustc -O`, overflow-checks) | 69 ms |
| C (`clang -O3`) | 200 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.39 s |
