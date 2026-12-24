# 3435. Frequencies of Shortest Supersequences

Given a list of unique two-letter lowercase
`words`, with at most 16 distinct letters across
them, consider the shortest strings that have
every word as a subsequence (a shortest common
supersequence). Return the frequency vector of
each such string -- a length-26 vector counting
how often each letter `a`..`z` occurs -- with
duplicate vectors removed. The problem allows
the vectors in any order; here they are sorted
lexicographically so the output is deterministic.

```
words = ["ab", "ba"]       -> [[1,2,0,...], [2,1,0,...]]
words = ["aa", "ac"]       -> [[2,0,1,0,...]]
words = ["aa", "bb", "cc"] -> [[2,2,2,0,...]]
```

In the first example `aba` and `bab` are the
shortest supersequences, of length 3, with
frequency vectors `[1,2,0,...]` and `[2,1,0,...]`
(sorted order puts `[1,2,...]` first). In the
second, `aac` works and nothing shorter does:
`aa` forces two `a`s and `ac` forces a `c` after
an `a`. In the third every letter is forced to
appear twice.

**Constraints:** `1 <= words.length <= 256`;
each word has length 2 and consists of lowercase
letters; at most 16 distinct letters occur. Each
arm is `fn frequencies_of_shortest_supersequences(
words: Vec[String]) -> Vec[Vec[i64]]` (the
solution arm as
`Solution.frequencies_of_shortest_supersequences`;
the brute arm as
`frequencies_of_shortest_supersequences_brute`).
The empty list (outside the constraints) answers
one all-zero vector on all three arms. Duplicate
words are also outside the stated uniqueness,
but the arms dedup edges in their masks and agree
there anyway, which the harness generation relies
on; words of length other than 2 are outside the
defined problem.

The key observation is that a shortest
supersequence uses each distinct letter once or
twice: at least once by definition, and a third
copy could always be dropped (removing a middle
copy of `x` keeps a first `x` for words `x -> v`,
a last `x` for words `u -> x`, and two copies for
`xx`). So an answer is a set `D` of doubled
letters, with self words `aa` forcing `a` into
`D`. Call the other letters singles. `D` is
feasible exactly when the subgraph induced on the
singles -- an edge `u -> v` for each word `uv`
with `u != v` -- is acyclic. Necessity: the
singles occur once each, in an order respecting
every edge between them. Sufficiency: put the
first copies of the doubled letters first, then
the singles in topological order, then the second
copies; every word `uv` is then a subsequence
(`u` doubled: its first copy precedes everything;
`v` doubled: its second copy follows everything;
both single: the topological order). So the
problem is a minimum feedback vertex set --
minimise `|D|` subject to the forced doubles and
an acyclic singles subgraph -- and the three arms
are three ways of searching it: enumerate doubled
sets by increasing size and Kahn-check the
singles, branch on a directed cycle among the
singles, or enumerate count vectors and construct
an explicit supersequence for each.

## Approaches

| file | mechanism |
|---|---|
| `frequencies_of_shortest_supersequences.kara` ★ | enumerate doubled sets by increasing size: Gosper's hack walks the `k`-bit masks over the non-forced letters for `k = 0, 1, ...`, each candidate `D` is tested by Kahn peeling on the subgraph induced by the singles (adjacency and indegree as bitmasks over the distinct letters), and the frequency vectors of all feasible sets at the first size that has any are collected and sorted. Stops at the minimum size `K`, so `O(sum_{k<=K} C(m,k) * d^2)` for `m` optional and `d` distinct letters, `O(2^d * d^2)` worst case |
| `frequencies_of_shortest_supersequences_solution.kara` | the Solution template's arm: DFS cycle-breaking. Kahn peeling either shows the singles acyclic (record `D` if it ties or beats the best size) or leaves survivors, each with an incoming edge from a survivor, so walking predecessors extracts a directed cycle; some letter of every cycle must be doubled, so the search branches on doubling each cycle letter in turn, pruning branches that cannot beat the best size and exploring each doubled set once via a `Set[i64]` of visited masks. Exponential worst case, but the branching factor is the cycle length rather than `d` |
| `frequencies_of_shortest_supersequences_brute.kara` | every count vector, shortest first (Gosper's hack over `k`-bit doubled masks, no forced set precomputed), tested by construction: split each doubled letter `x` into first-copy node `2x` and last-copy node `2x + 1` (a single is just `2x`), add an edge `first(u) -> last(v)` per word `uv` and `first(x) -> last(x)` per doubled letter, topologically order the split graph into an explicit string, and check every word literally as a subsequence of it. A self word `aa` with a single `a` is a self-loop and never constructs. `O(2^d * (d^2 + words * d))` worst case, stopping at the shortest feasible size |
| `differential.kara` | the three arms against a literal string-enumeration oracle (below), fifteen more properties, and fixed example / empty / triangle / disjoint-cycle cases |

Idiomatic probing notes. `Vec[Vec[i64]]` sorts
lexicographically as written (`[[2,1],[1,2],[1,1]]`
sorts to `[1,1]` first, `[2,1]` last, probed),
and `Vec` equality, `contains` on a vector of
vectors and `clear()` all check as written, so
collecting, deduplicating and sorting answer
vectors needs no hand-rolled comparator.
`Set[i64]` (`insert` / `contains` / `len`) checks
as written and can be threaded through the
solution arm's recursion as a `mut ref` parameter
alongside `mut ref` best-size and results
parameters. `w.bytes()` gives the word's bytes
and `b[0] - 97` widens the `u8` to `i64`
implicitly; spelling it `b[0] as i64 - 97` draws a
`lossless_cast` warning (probed), so the arms omit
the cast. Gosper's hack -- `mask & -mask`,
`(((r ^ mask) >> 2) / c) | r` -- checks as
written and walks exactly the `C(14, k)` masks of
each size (probed); the Python mirror spells the
same enumeration with `itertools.combinations`.
The parse helper returns a tuple
`(letters, adj, indeg, forced)` read back with
`.0`..`.3`. In the harness, `show_one(v.clone())`
over an iterated vector drew a `redundant_clone`
warning -- a bare parameter borrows, so `v` is
passed directly -- while `big_ans[0].clone()`
(indexing, not iterating) drew none and stays.
`karac fmt` leaves all four `.kara` files
unchanged (probed on copies), including the
solution arm's long `dfs_break` signature.

All three arms print the same 3 lines: the
examples above plus `[]`, `["ab"]`, `["aa"]`, a
chain `["ab","bc"]`, a directed triangle
`["ab","bc","ca"]`, two disjoint 2-cycles
`["ab","ba","cd","dc"]`, `["ab","ba","ac","ca"]`
(doubling the shared `a` wins), `["aa","ab","ba"]`,
the complete digraph on three letters, a reversed
chain `["ba","cb"]`, a star `["ab","ac","ad"]` and
`["az","za"]` (which shows the full length-26
vector, zeros and all), each answer printed
compactly -- digits up to the last nonzero entry,
vectors joined by `;`, cases by ` | `; a big case
of 16 letters `a`..`p` with words `i -> i + 1` and
`i -> i + 4` (mod 16), whose shortest
supersequences double four letters, printing only
the vector count, the length and the first and
last vectors; and 2000 random cases from the LCG
(an alphabet of 2..6 letters, 0..11 words drawn
letter by letter, so self words, duplicates and
absent letters occur, small enough for the brute
arm's count-vector enumeration). The checksum
folds in the vector count and then every entry of
every sorted vector, trailing zeros included, as
`check = (check * 131 + x) % 1000000007`.

```
12;21 | 201 | 222 | 0 | 11 | 2 | 111 | 112;121;211 | 1212;1221;2112;2121 | 211 | 21 | 122;212;221 | 111 | 1111 | 10000000000000000000000002;20000000000000000000000001
big case: 80 vectors, length 20, first 1111111111112222, last 2222111111111111
2000 random cases: checksum 345881135
```

`frequencies_of_shortest_supersequences.py`
mirrors the ★ arm (combinations by increasing
size, Kahn check on the singles) and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: candidate
supersequences are built letter by letter,
shortest length first (length `d + budget` for
`budget` = the number of doubled letters,
starting at the count forced by self words), and
the frequency vector of every completed string
containing each word as a subsequence is
recorded. Two prunings keep it small without
changing what it enumerates: a prefix whose
already-seen letters force more doubles than the
budget allows is abandoned (a word `u -> v` still
unsatisfied with `v` already seen forces a second
`v`; likewise the self-word letters and letters
already used twice), and a state (once-mask,
twice-mask, satisfied-words mask) reached by two
different strings is explored once, since the
completions and their frequency vectors depend
only on that state. No arm enumerates strings:
the star enumerates doubled sets, the solution
branches on cycles, and the brute constructs one
string per count vector. 1500 random cases from
the LCG (alphabet 2..6 letters, 0..11 words, the
same generation as the harness), plus fixed
example, empty, triangle and disjoint-cycle cases
on all three arms and the oracle before the loop.
During authoring the doubled-set model was also
checked against the same literal enumeration in
Python over 1500 cases of this generation, with
no mismatch.

| | property |
|---|---|
| P1 | the three arms equal the string-enumeration oracle |
| P2 | shape: length-26 vectors, entries in 0..2, support exactly the distinct letters, equal sums, strictly increasing lexicographically |
| P3 | bounds: shortest length between `d` and `2d`, self-word letters doubled in every vector |
| P4 | duplicating a word changes nothing |
| P5 | reversing the word order changes nothing |
| P6 | adding `zz` on a fresh letter doubles `z` in every vector and changes nothing else |
| P7 | adding `yz` on two fresh letters singles both in every vector |
| P8 | removing every self word cannot lengthen the answer, and changes nothing when there were none |
| P9 | adding the reverse of an existing word cannot shorten the answer |
| P10 | adding any word (`ab`, whose letters may be fresh) cannot shorten the answer |
| P11 | shifting every letter by one shifts every vector by one |
| P12 | every vector is realizable by its canonical string (doubled first copies, singles in topological order, second copies), checked word by word as subsequences |
| P13 | minimality: un-doubling any non-forced doubled letter of any answer vector makes the count vector unconstructible |
| P14 | the arms agree |
| P15 | at most `C(d, doubles)` vectors |

All 26,794 checks pass: `1500 cases: checksum
184983015, 26794 checks over 3 arms: 0 failures`.
The checksum folds in the vector count and every
entry of every oracle vector, as in the harness.

## Benchmarks

The bench runs the ★ arm on 4000 cases from the
LCG, each with 12..14 letters and 36 random
length-2 words drawn letter by letter, folding
the vector count and every entry of every sorted
vector into the checksum. Every implementation
prints `4000 queries: checksum 273029940`; that
sink was verified identical across the Kara, Rust,
C and Python mirrors. Generation is inside the
timed region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.7 with sibling katas running, so
the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
141 ms, Rust 155 ms, C 142 ms, Python 2.38 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
