# 3493. Properties Graph

You are given a 2D integer array `properties`
with `n` rows and `m` columns and an integer
`k`. Build an undirected graph with one vertex
per row, where rows `i` and `j` are joined by an
edge exactly when the number of distinct values
appearing in both rows is at least `k`. Return
the number of connected components of the graph.

```
properties = [[1,2],[1,1],[3,4],[4,5],[5,6],[7,7]], k = 1  ->  3
properties = [[1,2,3],[2,3,4],[4,3,5]], k = 2              ->  1
properties = [[1,1],[1,1]], k = 2                           ->  2
```

**Constraints:** `1 <= n <= 100`; `1 <= m <=
100`; `1 <= properties[i][j] <= 100`; `1 <= k <=
m`. Each arm is `fn number_of_components(
properties: Vec[Vec[i64]], k: i64) -> i64` (the
solution arm as `Solution.number_of_components`;
the brute arm as `number_of_components_brute`),
keeping LeetCode's own method name
(`numberOfComponents`) for the question.

## Approaches

Only distinct values count, so duplicates within
a row are noise: what matters per row is its set
of values, and adjacency is a threshold on the
size of the pairwise intersection. The three arms
differ in how they represent the rows, count the
intersection, and extract components from the
edges.

| file | mechanism |
|---|---|
| `properties_graph.kara` ★ | union-find over per-row value sets (`Vec[Set[i64]]`, each row collected into a set so duplicates collapse): every pair is tested by iterating the smaller set and counting members of the larger, stopping as soon as the count reaches `k`; adjacent pairs are unioned with recursive find and path compression, and the answer is `n` minus the successful unions; O(n² · m) set lookups worst case |
| `properties_graph_solution.kara` | the Solution template's arm: build the graph explicitly -- each row becomes a boolean presence row over the value domain (`Vec[Vec[bool]]`, 101 slots indexed by value), adjacency is decided by scanning values `1..=100` for presence in both rows, stopping at `k`, and components are counted by queue-driven BFS over the adjacency lists from every unvisited row; O(n² · 100 + edges) time |
| `properties_graph_brute.kara` | no sets, no presence rows, no union-find, no BFS queue: every row starts with its own component label, each pair's distinct-common count is recomputed from the raw entries by nested loops (an entry counts once, earlier duplicates skipped by scanning back, and only when a linear scan finds it in the other row, stopping at `k`), and an adjacent pair with different labels merges components by relabelling every row bearing one label to the other; the answer is the number of distinct labels left; O(n² · m²) time |
| `differential.kara` | the three arms against a literal oracle (adjacency straight from the definition by scanning the value domain for occurrence in both rows, components from the Warshall reachability closure), twelve more properties |

Idiomatic probing notes. Everything probed worked
as written: collecting a row into a set
(`properties[i].iter().collect()` into
`Set[i64]`, duplicates collapsing), a
`Vec[Set[i64]]` of row sets indexed and iterated
in place (`sets[i].iter()`, `sets[j].contains(v)`,
`sets[i].len()` to pick the smaller side; set
intersection itself also type-checks --
`s.intersection(t).len()` -- but the star counts
by hand so it can stop at `k`), union-find with
recursive find carrying `parent: mut ref
Vec[i64]` and path compression through the
reference, `(0..n).collect()` for the parent and
label vectors, `Vec[Vec[bool]]` presence rows
built with `Vec.filled(101, false)` and indexed
by value, the BFS queue as a `Vec[i64]` with a
head index, `continue` for already-visited rows
and duplicate entries, and nested
`properties.clone()` / `properties[0].clone()`
copies in the differential. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the three
examples above plus a single row, all-disjoint
rows at `k = 1`, all rows sharing a value,
duplicates within a row not inflating the count
(`[[1,1,1],[1,2,2]]` at `k = 2` and `k = 1`), a
threshold above each row's distinct count
(`[[1,1,2],[1,2,2]]` at `k = 3`, `m = 3`), a
chain at `k = 1`, a chain whose links share
exactly two values at `k = 2` and `k = 3`, an
exact-threshold pair at `k = 2` and `k = 3`,
identical duplicate-heavy rows, two disjoint
pairs, an identical pair plus an isolated row,
`m = 1` rows all equal and all different, a hub
row joining two otherwise-disjoint rows, an
identical pair separated by an isolated row, and
three rows pairwise sharing exactly two values
(flattened: `3 1 2 1 3 1 2 1 2 1 1 3 1 2 1 2 2 1
3 1 2 1`); a big case, `n = 100`, `m = 100`,
values in `1..=100` from the LCG (seed 1234567)
with `k` drawn first in `40..=54` (near the
typical distinct-common count of ~40 for rows
this size, so the component count is nontrivial),
which answers `big case: checksum 64` (the answer
is `64`); and 1000 random cases from the LCG
(seed 3493: `n` in `1..=8`, `m` in `1..=6` and
`k` in `1..=m` drawn first, then values in
`1..=5`, so duplicates within a row,
exact-threshold pairs and isolated rows are all
common) (`1000 random cases: checksum
97760599`). The checksums fold in each answer as
`check = (check * 131 + got) % 1000000007`.
`properties_graph.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: rows `i` and `j` are
adjacent when at least `k` values of the domain
`1..=100` occur in both rows, occurrence decided
by scanning the raw entries; components come from
the reachability closure of that adjacency matrix
(Warshall's algorithm), counted as the rows no
earlier row can reach -- no sets, no presence
rows, no union-find, no BFS. 1000 random cases
from the LCG (seed 3493, the same generation as
the harness: `n` in `1..=8`, `m` in `1..=6`, `k`
in `1..=m`, values in `1..=5`).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between `1` and `n` |
| P3 | lowering the threshold to `k = 1` never adds components |
| P4 | raising the threshold by one never removes components |
| P5 | reversing the row order keeps the answer |
| P6 | duplicating the first row keeps the answer when it has at least `k` distinct values, else adds one isolated component |
| P7 | appending a row of a fresh value (`99`) adds exactly one component |
| P8 | relabelling every value by `+10` keeps the answer |
| P9 | reversing the entries within each row keeps the answer |
| P10 | a threshold of `m + 1` leaves all `n` rows isolated |
| P11 | all rows equal to the first: one component, or `n` when its distinct count is below `k` |
| P12 | dropping the last row leaves at least `want - 1` components (its component may split, never merge) |
| P13 | a single row is one component |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases: checksum
97760599, 17000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 50 random instances
of `n = 100`, `m = 100`, values in `1..=100`,
`k = 48` from the LCG (seed 3493), folding each
answer into the checksum. Rows hold ~64 distinct
values and share ~40, so `k = 48` sits above the
typical common count: most pairs scan the whole
smaller set before failing, only a few percent
are edges, and each case ends with a nontrivial
component count (tens of components), so the sink
actually discriminates. Every implementation
prints `50 random cases: checksum 691024549`;
that sink was verified identical across the Kara,
Rust (including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled Kara
sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case it draws 10,000 values
and then runs ~5,000 pair tests of ~64 set
lookups each, so the intersection scans dominate
generation. The C mirror's set is a small
open-addressing hash table (capacity 256); the Go
mirror is written but untested -- no Go toolchain
on this machine.

BENCHTAB

Measured by hand under the build lock (waited 1021s behind bugs-c; load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 697 ms, Rust 399 ms (405 ms overflow-checks), C 360 ms, Python 1.12 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.