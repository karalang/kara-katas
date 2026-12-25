# 3615. Longest Palindromic Path in Graph

You are given an integer `n` and an
undirected graph with `n` nodes
labeled from `0` to `n - 1` and a 2D
array `edges`, where `edges[i] =
[ui, vi]` indicates an edge between
nodes `ui` and `vi`. You are also
given a string `label` of length
`n`, where `label[i]` is the
character associated with node `i`.
You may start at any node and move
to any adjacent node, visiting each
node at most once. Return the
maximum possible length of a
palindrome that can be formed by
visiting a set of unique nodes along
a valid path.


```
(3, [[0,1],[1,2]], "aba") = 3
(3, [[0,1],[0,2]], "abc") = 1
(4, [[0,2],[0,3],[3,1]], "bbac") = 3
```

In the first example the path `0 ->
1 -> 2` spells `aba`. In the second
every label is distinct, so no path
of length 2 or more is a palindrome
and a single node gives `1`. In the
third the path `0 -> 3 -> 1` spells
`bcb`, and no path of length 4
works.

**Constraints:** `1 <= n <= 14`, `n
- 1 <= edges.length <= n * (n - 1) /
2`, `edges[i] == [ui, vi]`, `0 <=
ui, vi <= n - 1`, `ui != vi`,
`label.length == n`, `label`
consists of lowercase English
letters, and there are no duplicate
edges. Each arm is `fn max_len(n:
i64, edges: Vec[Vec[i64]], label:
String) -> i64` (the solution arm as
`Solution.max_len`; the brute arm as
`max_len_brute`).

## Approaches

With at most 14 nodes the visited
set fits in a bitmask, and a
palindrome is determined from its
centre out. A state `(mask, u, v)`
-- `mask` the visited set, `u <= v`
the two ends -- stands for a simple
path using exactly `mask` whose
labels are a palindrome. The seeds
are every single node (the odd
centre) and every edge whose
endpoints share a label (the even
centre). One step attaches an
unvisited neighbour `a` of `u` and
an unvisited neighbour `b` of `v`,
`a != b`, with equal labels: the
same character lands on both ends,
so the longer path is still a
palindrome, with visited set `mask |
(1 << a) | (1 << b)` and ends `a,
b`. Every palindromic simple path
arises this way by peeling equal-
labelled ends until one node or one
equal edge remains, so the answer is
the largest `popcount(mask)` over
reachable states. The star arm
floods those states through an
explicit queue with a flattened
`seen` table indexed `(mask * n + u)
* n + v` (`2^14 * 14 * 14` entries
at most). The Solution arm instead
recurses top-down: `sol_expand(mask,
u, v)` returns the longest
palindromic path reachable by
growing that state, memoized with
`-1` for unknown, mask gaining two
bits per call so the recursion is
acyclic and at most `n / 2` deep;
the answer is the best value over
the seeds. The brute arm assumes
none of this: it depth-first
enumerates every simple path from
every start and tests the labels
front-to-back against back-to-front
exactly as the definition says,
which is factorial in `n` and only
runs on the small harness and
differential cases. The differential
checks all three against an
independent oracle that, for every
subset of nodes, generates every
ordering of exactly those nodes and
keeps the subset size when some
ordering is a valid path
(consecutive nodes adjacent in a
matrix built straight from the edge
list) spelling a palindrome -- the
statement taken literally, with no
centres and no path walking.


| file | mechanism |
|---|---|
| `max_len.kara` ★ | centre-out state flood: seeds are single nodes and equal-labelled edges, a step attaches equal-labelled unvisited neighbours to both ends; explicit queue over `(mask, u, v)` with `u <= v`, flattened `seen[(mask * n + u) * n + v]`, answer is the largest `popcount(mask)` reached; `O(2^n * n^4)` worst case, `O(2^n * n^2)` space |
| `max_len_solution.kara` | the Solution template's arm: top-down memoized recursion -- `sol_expand(mask, u, v)` returns the longest palindromic path reachable by growing that state, `-1` for unknown in the same flattened indexing, best over the seeds; mask gains two bits per call, depth at most `n / 2` |
| `max_len_brute.kara` | the statement literally: depth-first enumeration of every simple path from every start, labels compared front-to-back against back-to-front at each path; factorial in `n`, small cases only |
| `differential.kara` | the three arms against an independent oracle (every subset, every ordering of it, adjacency from a matrix, palindrome by direct comparison -- no centres, no endpoints, no path walking), twenty-one properties in all, plus the structured harness cases, the 200 constructed big cases (arms against each other; the oracle is factorial at `n = 10`), an exhaustive sweep of every graph on 4 nodes with every labelling over `{a, b}`, a sampled sweep on 5 nodes, and the oracle on random cases with `n <= 6` |

Idiomatic probing notes. Bit
operators (`1 << u`, `mask & bit`,
`mask | bit`), `Vec[bool]` and
`Vec[i64]` from `Vec.filled`,
`Vec[Vec[i64]]` adjacency built by
pushing into `adj[u]`, `a.min(b)` /
`a.max(b)` for the canonical end
order, a queue of `(i64, i64, i64)`
tuples read back as `state.0` / `.1`
/ `.2`, a `mut ref Vec[i64]` memo
threaded through recursion, `mut ref
Vec[i64]` path and `mut ref
Vec[bool]` seen pushed, popped and
restored around recursive calls, a
`mut ref i64` best,
`label.chars().rev().collect()`,
`label.clone() + "z"`, `(c as i64) -
97` for a label's alphabet index,
and `Vec[(i64, Vec[Vec[i64]],
String)]` harness cases cloned field
by field were all probed with `karac
check` and runs and work as written.
One diagnostic was met and is
deliberate, not a gap: cloning a
bare parameter for a call that only
borrows it (`edges.clone()`,
`label.clone()` in the differential)
draws `warning[redundant_clone]`,
since a bare parameter already
borrows; the clones were removed
where the warning fired and kept
only where a value is actually
consumed or moved out of an index.
No other gaps (classification:
none).

All three arms print the same 3
lines. The first line is the answers
of the three examples above (`3`,
`1`, `3`) plus extras, in order: a
single node, the empty graph
(outside the constraints, answering
`0`), an equal-label edge and an
unequal one, equal labels with no
edge between them, paths whose
labels are and are not palindromes
(`abca`, `abba`, `abcba`), complete
graphs where only the label counts
bind (`aabb`, `aaab`, `abcab`), a
star (`baab` around a centre), a
cycle (`abac`), a long palindromic
path (`aaabaaa`), a palindromic
middle inside a longer path
(`abccbx`), two components whose
labels would palindrome only across
the gap (`abba` split in two, then
`aaaa` split in two), a complete
graph one label short of using every
node (`aaaaab`), a path with a
repeated block (`abcddc`,
`abcaabca`), a cycle spelling a
palindrome the long way round
(`aaaba`), triangles (`aab`, `abc`),
a diamond (`abba`), a complete graph
using every node (`aabbccd`), an
all-`a` path, a wider star, and two
more palindromic paths (`baab`,
`ababa`): `3 1 3 1 0 2 1 1 1 4 5 4 3
5 3 3 7 4 1 2 5 4 2 5 3 1 3 7 7 3 4
5`; a big case folding the answers
of 200 cases built by construction
from the LCG (seed `3615` -- `n =
10`, labels over `{a, b, c}` drawn
first, then one draw per pair `i <
j`, an edge when `draw % 100 < 30`)
(`big case: checksum 26210021`); and
1000 random cases from the LCG (seed
`3615`: `n` uniform in `1..8`,
labels over `{a, b, c}`, each pair
an edge with probability `35/100`,
drawn the same way) (`1000 random
cases: checksum 709450584`). Every
checksum folds an answer as `check =
(check * 131 + ans) % 1000000007`.
`max_len.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with the centre-out arms
and does not walk paths the way the
brute arm does: for every subset
`mask` of nodes it generates every
ordering of exactly those nodes, and
keeps `|mask|` when some ordering is
a valid path -- consecutive nodes
adjacent in an adjacency matrix
built straight from the edge list --
whose labels are a palindrome. That
is factorial, so the oracle runs on
the structured cases, the exhaustive
small graphs, and the random cases
with `n <= 6`; the 200 big cases at
`n = 10` check the three arms
against each other and fold to the
harness big checksum. Cases are 1000
random cases from the LCG (seed
`3615`, the same generation as the
harness), the 200 constructed big
cases, the structured harness cases,
an exhaustive sweep of every graph
on 4 nodes (64 edge subsets) with
every labelling over `{a, b}` (16),
and a sampled sweep on 5 nodes (32
graphs spread over the 1024 graph
codes, every labelling over `{a,
b}`).


| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle (random cases with `n <= 6`) |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `3`, `1` and `3`, on the star arm |
| P6 | the answer is between `1` and `n` |
| P7 | the answer is at most the label-count bound `sum (count / 2) * 2 + (1 if any count is odd)` |
| P8 | renaming the alphabet (rotating every label by 5) changes nothing |
| P9 | reversing the edge list and swapping every endpoint changes nothing |
| P10 | relabelling nodes in reverse order (`i -> n - 1 - i`, label reversed) changes nothing |
| P11 | adding an isolated node changes nothing |
| P12 | on a complete graph the label-count bound is exact |
| P13 | all one label on a path uses every node |
| P14 | all distinct labels answer `1` on any graph |
| P15 | the checksum folded from the star arm's answers is the harness random checksum, and oracle and star checksums agree over the `n <= 6` subset |
| P16 | the star arm is deterministic |
| P17 | each generated case is in the valid domain: label length `n`, lowercase, edges `i < j` with no duplicates |
| P18 | the structured harness cases, all arms against the oracle and the star answers against the known list |
| P19 | the 200 constructed big cases, arms against each other, folding to the harness big checksum |
| P20 | exhaustive: every graph on 4 nodes with every labelling over `{a, b}`, plus 32 sampled graphs on 5 nodes with every labelling, all three arms against the oracle |
| P21 | answers of `1` and answers of at least `3` both actually occur among the random cases |

All 20,697 checks pass: `1000 cases:
checksum 709450584, 20697 checks
over 3 arms: 0 failures`. The
checksum folds in each answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 100
queries, each `n = 14` with labels
over `{a, b, c, d}` and each pair an
edge with probability `35/100`,
generated in the loop from the LCG
seeded `3615` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across queries. Labels are drawn
first (`draw % 4`), then one draw
per pair `i < j` in order (an edge
when `draw % 100 < 35`). Generation
is inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 +
ans) % 1000000007`. Every
implementation prints `100 cases:
checksum 972808688`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. The Kara bench binary was built
and measured by the coordinator;
the Go mirror is untested, no Go
toolchain.


BENCHTAB

Measured by hand under the build lock (load about 0.9-1.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 31 ms, Rust 31 ms (31 ms overflow-checks), C 118 ms, Python 298 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
