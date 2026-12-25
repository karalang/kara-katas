# 3590. Kth Smallest Path XOR Sum

You are given a tree of `n` nodes rooted at
`0`, as a parent array `par` with `par[0] =
-1`, and an array `vals`. The path XOR sum
of a node `u` is the XOR of `vals` on the
path from the root to `u`, inclusive. For
each query `[u, k]`, return the `k`-th
smallest **distinct** path XOR sum among
the nodes in the subtree of `u`, or `-1` if
that subtree has fewer than `k` distinct
path XOR sums.

```
par = [-1,0,0], vals = [1,1,1],
queries = [[0,1],[0,2],[0,3]] -> [0,1,-1]
par = [-1,0,1], vals = [5,2,7],
queries = [[0,1],[1,2],[1,3],[2,1]]
    -> [0,7,-1,0]
```

In the first example the path XORs are `1`
at the root and `0` at both children, so
the root's subtree holds the distinct
values `{0, 1}`: `k = 1` answers `0`, `k =
2` answers `1`, and `k = 3` answers `-1`.
In the second the path XORs are `5`, `7`,
`0` down the chain; the root's subtree
holds `{0, 5, 7}`, node `1`'s holds `{0,
7}` (so its `k = 2` answers `7` and `k = 3`
answers `-1`), and the leaf's holds `{0}`.

**Constraints:** `1 <= n, q <= 5 * 10^4`,
`0 <= vals[i] <= 10^5`, `0 <= u < n`, and
`1 <= k <= n`. Each arm is `fn
kth_smallest_path_xor_sum(par: ref Vec[i64],
vals: ref Vec[i64], queries: ref
Vec[Vec[i64]]) -> Vec[i64]` (the solution
arm as `Solution.kth_smallest_path_xor_sum`;
the brute arm as
`kth_smallest_path_xor_sum_brute`). Path
XORs of values below `2^17` stay below
`2^17`, so answers fit easily in `i64`, and
a genuine `0` answer is distinct from the
`-1` "not enough distinct values" answer.

## Approaches

Write `pref[u]` for the path XOR of `u`;
then a query asks for the `k`-th smallest
distinct `pref` value in a subtree. The
star arm computes every subtree's distinct
set exactly once, bottom-up, by
small-to-large merging: a node takes its
largest child's `SortedSet` over wholesale,
inserts its own `pref`, and inserts every
element of each smaller child's set, so
each distinct value is re-inserted only
into a set at least twice the size of the
one it came from. Queries are grouped by
node and answered at the moment the node's
set is complete, before it merges upward:
sorted by `k`, they are all answered by one
ascending pass over the set, with `-1` for
any `k` past its size. The Solution arm
instead flattens subtrees to Euler-tour
ranges and answers them offline with Mo's
algorithm, sliding a current range whose
distinct set is maintained under insertions
and removals at its ends. The brute arm
re-derives everything from the parent
pointers per query. All traversals are
explicit-stack, so a chain of `5 * 10^4`
nodes never recurses.

| file | mechanism |
|---|---|
| `kth_smallest_path_xor_sum.kara` ★ | bottom-up small-to-large merging of `SortedSet[i64]` distinct-path-XOR sets: the largest child's set is swapped into the node's slot, the node's own `pref` and every element of each smaller child's set are inserted into it, and the node's queries (grouped by node, sorted by `k`) are answered by one ascending pass over the completed set before it merges upward; `O(n log^2 n + q log q)` time |
| `kth_smallest_path_xor_sum_solution.kara` | the Solution template's arm: an Euler tour flattens each subtree to a contiguous range of path XORs, and Mo's algorithm answers the ranges offline -- queries sorted by block of left end (block size about `sqrt(n)`, right ends ascending in even blocks and descending in odd ones), a current range slid from query to query, its distinct set maintained by a frequency `Map` plus a `SortedSet` under end insertions/removals, each answer read off by an ascending scan to its `k`; no subtree sets are merged |
| `kth_smallest_path_xor_sum_brute.kara` | the statement literally, per query: every node `v` is walked up its parent chain to the root, XOR-ing `vals` and noting whether the walk passed through `u`; the collected path XORs of subtree nodes are sorted, duplicates skipped in one scan, and the `k`-th distinct value taken; no children adjacency, no tour, no merging; `O(q n^2)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (per query, walk down from `u` carrying the path XOR, collect the subtree's path XORs in a plain hash `Set`, then extract the `k`-th smallest by repeatedly scanning for the smallest value above the previous one; no merging, no tour or sliding range, no sorting, no ancestor walks), eighteen properties in all, plus the structured harness cases and the three big trees |

Idiomatic probing notes. Taking over the
largest child's set is `sets.swap(u, big)`
on the `Vec[SortedSet[i64]]`, which moves
the set into the node's slot and leaves the
child's slot empty. Inserting a smaller
child's elements directly while iterating
that child's set -- `for x in
sets[child].iter() { sets[u].insert(*x); }`
-- is rejected even though the slots
differ: `error[E0516]: cannot call
.insert (a method that writes its receiver)
on sets[..] while the for loop over sets[..]
borrows it`, with the diagnostic itself
suggesting collecting first, so the arm
collects the smaller set into a `Vec[i64]`
and then inserts; that copy is the same
order as the insertions it feeds. Building
per-node lists as `(0..n).map(|_| []).collect()`
is rejected with
`E_EMPTY_PREFIX_LITERAL_NEEDS_ANNOTATION`
(the empty literal's element type cannot be
inferred through the closure); `map(|_|
Vec.new())` is the diagnostic's suggested
form and works. `Map` supports
`contains_key` and `get` returning an
optional reference (`*freq.get(v).unwrap()`),
`SortedSet` supports `insert`, `remove`,
`contains`, `len` and ascending `iter`, and
tuples sort lexicographically, which is
what orders both the per-node `(k, index)`
queries and Mo's `(block, signed right end,
index)` query order. No silent workarounds
were needed.

All three arms print the same 3 lines. The
first line is every structured case's
answers flattened in order: the two
examples above, then a single zero-valued
root; a single root at the value ceiling
`100000`; a chain of `5`s whose path XORs
alternate `5, 0, 5, 0` (duplicates collapse,
`k` past the distinct count answers `-1`);
a star with distinct path XORs `8, 9, 10,
11`; an all-zero tree (one distinct value);
two subtrees both reaching path XOR `4`, so
the root sees `{4, 5, 6}` once each; a
chain at the ceiling whose path XORs are
`100000, 0, 1`; the second example's tree
with queries out of order and repeated
(answers follow query order); an unbalanced
tree with a repeated path XOR; and a zero
root with two equal children: `0 1 -1 0 7
-1 0 0 100000 0 5 -1 0 5 0 8 11 9 10 0 -1
4 5 6 5 6 0 1 100000 0 0 7 0 0 1 5 4 4 7
7 -1`. Then a big case: three trees of 64
nodes (a chain, a star, and a binary tree),
`vals[i] = (i * 37 + 11) % 128`, two queries
per node with `k = 1 + (u * 7) % 8` and `k
= 1 + (u * 13) % 32`, every answer folded
into one checksum (`big case: checksum
747418502`). And 1000 random cases from the
LCG (seed `3590`: `n` uniform in `1..12`,
`par[i]` uniform in `0..i`, `vals` uniform
in `0..15`, dense in duplicate path XORs,
`q` uniform in `1..12`, each query's `u`
uniform in `0..n` and `k` uniform in
`1..n`) (`1000 random cases: checksum
501060172`). Every checksum folds each
answer as `check = (check * 131 + (got + 1)
% 1000000007) % 1000000007`, the `+1`
keeping the `-1` answers distinct from a
genuine `0`. `kth_smallest_path_xor_sum.py`
mirrors the ★ arm (plain sets, since Python
has no sorted set; the ascending order is
materialized with `sorted()` only for nodes
that carry queries) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
for each query it walks down from `u`
carrying the path XOR, collects the
subtree's path XORs in a plain hash `Set`,
and extracts the `k`-th smallest by
repeatedly scanning the set for the
smallest value above the previous one. No
small-to-large merging, no Euler tour or
Mo's sliding range, no sorting, and no
per-node ancestor walks. Cases are 1000
random cases from the LCG (seed `3590`, the
same generation as the harness), the
structured harness cases, the three big
trees, and degenerate and ceiling cases,
each checked on all three arms where
applicable.

| | property |
|---|---|
| P1 | the star arm's answers agree with the oracle |
| P2 | the Solution arm's answers agree with the oracle |
| P3 | the brute arm's answers agree with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `[0, 1, -1]` and `[0, 7, -1, 0]`, on the star arm |
| P6 | bounds: every answer is `-1` or a path XOR of values below `16`, hence itself in `0..15` |
| P7 | at the root, answers for `k = 1..n` strictly increase while they exist and are `-1` thereafter |
| P8 | a leaf's `k = 1` answers its own path XOR (walked up the parents) and its `k = 2` answers `-1` |
| P9 | reversing the query order reverses the answers |
| P10 | duplicating every query duplicates every answer |
| P11 | appending a query leaves the earlier answers untouched |
| P12 | doubling every value doubles every non-`-1` answer and keeps `-1` at `-1` |
| P13 | XOR-ing the root's value with `9` (which XORs every path XOR with `9`) still agrees with the oracle |
| P14 | no arm mutates the caller's `par`, `vals`, or `queries` |
| P15 | each generated case is in the valid domain: `n` in `1..12`, `par[0] = -1`, `par[i] < i`, `vals` in `0..15`, `q` in `1..12`, `u` in `0..n`, `k` in `1..n` |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P17 | the structured harness cases and the three big trees, all arms against the oracle |
| P18 | degenerate and ceiling cases answer exactly: single zero root `[0]`, single ceiling root `[100000]`, all-zero tree `[0, -1]`, ceiling chain `[0, 1, 100000]`, alternating chain `[0, 5, -1]`, zero root with equal children `[0, 7, -1]` |

All 15,054 checks pass: `1000 cases:
checksum 501060172, 15054 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 10 cases of
`n = q = 20000` generated in the loop: for
case `c` and node `i >= 1`, `par[i] = ((i *
2654435761 + c * 40503) / 65536) % i`, a
hash-shaped tree about 13 deep on average
so the small-to-large merging moves sets
through many levels; `vals[i] = (i * 37 + c
* 101) % 100001`; and query `i` is `[u, k]`
with `u = (i * 104729 + c * 7919) % 20000`
and `k = 1 + (i * 31 + c) % 8`. Generation
is inside the timed region for every
implementation. The sink folds every answer
as `check = (check * 131 + (got + 1) %
1000000007) % 1000000007`. Every
implementation prints `10 cases: checksum
134588111`; that sink was verified on the
Kara bench source (via `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go mirror
is untested, no Go toolchain. Python and Go
merge plain hash sets and materialize the
ascending order with a sort only for nodes
that carry queries, where Kara and Rust
maintain ordered sets throughout; the C
mirror keeps each subtree's set as a sorted
unique array merged two-pointer style into
a fresh buffer, over flat CSR children and
queries-per-node arrays, so its time is not
like-for-like with the list-of-lists arms.

BENCHTAB

Measured by hand under the build lock (load
about 4.0 before and 3.2 after, sibling work
on the same VM, so medians are soft), one
warmup then medians of 5 whole-process runs
(Python 3): Kara 234 ms, Rust 213 ms (237 ms
overflow-checks), C 40 ms, Python 1276 ms.
Sinks identical across Kara/Rust/C/Python;
Go mirror untested, no Go toolchain.
