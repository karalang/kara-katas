# 3486. Longest Special Path II

You are given an undirected tree rooted at node `0`,
with `n` nodes numbered from `0` to `n - 1`,
represented by a 2D array `edges` of length `n - 1`,
where `edges[i] = [ui, vi, lengthi]` indicates an
edge between nodes `ui` and `vi` with length
`lengthi`. You are also given an integer array
`nums`, where `nums[i]` represents the value at
node `i`. A special path is a downward path from an
ancestor node to a descendant node in which all
node values are distinct, except for at most one
value that may appear twice. Return an array
`result` of size 2, where `result[0]` is the length
of the longest special path, and `result[1]` is the
minimum number of nodes in all possible longest
special paths.

```
edges = [[0,1,1],[1,2,3],[1,3,1],[2,4,6],[4,7,2],
         [3,5,2],[3,6,5],[6,8,3]]
nums  = [1,1,0,3,1,2,1,1,0]   ->  [9, 3]
edges = [[1,0,3],[0,2,4],[0,3,5]], nums = [1,1,0,2]
                               ->  [5, 2]
```

In the first example the longest special paths are
`1 -> 2 -> 4` and `1 -> 3 -> 6 -> 8`, both of
length 9, and the minimum number of nodes across
them is 3. In the second, the longest path is
`0 -> 3`, 2 nodes with length 5.

**Constraints:** `2 <= n <= 5 * 10^4`;
`edges.length == n - 1`; `edges[i].length == 3`;
`0 <= ui, vi < n`; `1 <= lengthi <= 10^3`;
`nums.length == n`; `0 <= nums[i] <= 5 * 10^4`;
the input is generated such that `edges` represents
a valid tree. Each arm is
`fn longest_special_path_ii(edges: Vec[Vec[i64]],
nums: Vec[i64]) -> Vec[i64]` (the solution arm as
`Solution.longest_special_path_ii`; the brute arm as
`longest_special_path_ii_brute`), keeping LeetCode's
own method name (`longestSpecialPath`) for the
question and returning the two-element
`[length, nodes]`. The arms also handle the empty
tree (`[0, 0]`) and a single node (`[0, 1]`) outside
the constraints, and lengths far beyond them in
i64 -- the harness checks a chain of two `1000000`
edges whose ends repeat a value, answering
`[2000000, 3]`. Positive lengths are load-bearing
for the two window arms: for a fixed descendant
endpoint, the highest legal ancestor gives both the
longest path ending there and, among equal lengths,
that same start, so scoring one window per node
finds the optimum and its node count.

The whole problem is where the top of the window on
the root path sits. For a node at depth `d` on that
path let `prev` be the depth of the previous node
with the same value, or `-1`. A window `[left, d]`
contains a duplicated value for every node in it
whose `prev` is at least `left` (that `prev` is the
first copy), and a value three times exactly when
two such nodes share the value, which already
contributes two `prev`s at least `left`. So the
window is special exactly when at most one `prev`
on the path reaches `left` -- when `left` passes
the second-largest `prev`. The arms differ in how
they find that top: keeping the top two `prev`s,
shrinking an explicit frequency window node by
node, or not maintaining a window at all and
scoring every ancestor-descendant pair.

## Approaches

| file | mechanism |
|---|---|
| `longest_special_path_ii.kara` ★ | top-two-prev DFS: `prefix[d]` is the root distance at depth `d`, a `Map` holds each value's deepest depth on the current root path, and the walk keeps only the two largest `prev` depths seen on the path; entering a node folds its own `prev` into that top two and the window top is `second_largest_prev + 1`, so the candidate ending here is `dist - prefix[left]` with `depth - left + 1` nodes, with no shrinking and no frequency table. Iterative enter/exit frames restore the previous last depth and the old top two on backtrack, so a 50000-node chain needs no call stack. O(n) expected time, O(n) space |
| `longest_special_path_ii_solution.kara` | the Solution template's arm: an iterative stack DFS holding the window explicitly -- `path[d]`/`prefix[d]` for the root path and a frequency `Map` counting the values in `path[left..=depth]`, with `dup` the number of values occurring twice and `triples` the number occurring three times. Entering a node bumps its count and evicts from the top one node at a time while `dup > 1` or a triple remains; exit frames carry the evicted values and the old `left` so backtracking restores the parent window exactly. No last-occurrence depths. O(n) expected time, O(n) space |
| `longest_special_path_ii_brute.kara` | every ancestor-descendant pair literally: root the tree, then for each ordered pair `(a, b)` climb from `b` toward the root collecting values in a plain `Vec` and summing edge lengths, counting the pair only if the climb reaches `a`; its values are checked by counting occurrences per position with a nested scan (no `Map` or `Set`), rejecting any value counted three or more times or two distinct values counted twice, and scored directly. O(n^3) worst-case time, O(n) space |
| `differential.kara` | the three arms against a literal all-pairs oracle (climb collects the path, values sorted and scanned in runs, lengths summed), twelve more properties, and fixed example / empty / single-node / large-length cases |

Idiomatic probing notes. Everything probed worked as
written: `Map[i64, i64]` with
`last.get(v).cloned().unwrap_or(-1)`, `insert` and
`remove` on the last-occurrence and frequency maps,
tuple adjacency `Vec[Vec[(i64, i64)]]` built with
`Vec.filled(n, Vec.new())`, nested literals
`[[0, 1, 1], ...]` for `Vec[Vec[i64]]`, a frame
`struct` carrying a `Vec[i64]` field (the solution
arm's evicted-values list) pushed and popped on a
`Vec` stack, `sorted_nums.sort()` on a cloned
`Vec[i64]` in the oracle and the bounds property,
the oracle's `ref Vec[Vec[i64]]` / `ref Vec[i64]`
parameters called bare as `oracle(edges, nums,
true)`, and a `mut ref Tally` parameter called as
`check_fixed(mut t, ...)` in the differential, with
`edges` and `nums` reused across the arm calls in
that helper since the arms' bare parameters borrow.
No feature gap found; nothing here needs a ledger
row.

All three arms print the same 3 lines: the examples
above plus a single node, the empty tree, a
two-node tree whose values repeat (the one allowed
duplicate, `[5, 2]`), a triple on a chain forcing
the window below the first copy, two duplicated
values on a chain, a duplicate closing a distinct
chain, a tie broken by node count (`[9, 2]` over the
three-node path of the same length), the
`1,2,1,2` chain, an all-equal chain, a distinct
chain, a huge edge reachable only by dropping the
first of two duplicated values, the `1000000`-edge
chain, a star with tied longest edges, a fork whose
best downward path cannot turn at the root,
shuffled edge order, and a triple whose middle
copy starts the best path
(`9,3 5,2 0,1 0,0 5,2 6,2 30,4 12,4 9,2 10,3 4,2
10,5 104,4 2000000,3 7,2 10,2 10,3 51,3`); a big
case, one 240-node tree from the LCG (seed 1234567,
each node attached to a uniform earlier parent with
length 1..10, values in 0..5), sized so the brute
arm's all-pairs climb still finishes while the star
and solution arms are linear at the constraint
maximum, which answers `big case: checksum 5246`;
and 2000 random trees from the LCG (seed 3486: `n`
in `1..12`, uniform earlier parents, lengths 1..10,
values in 0..3 so one duplicated value, a triple
and two duplicated values are all common) (`2000
random cases: checksum 686319457`). The checksums
fold in both answer components, length first, then
nodes, as `check = (check * 131 + got) %
1000000007`. `longest_special_path_ii.py` mirrors
the ★ arm (iterative DFS, last-occurrence dict,
exit frames) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal all-pairs oracle: root the tree, then
for every ordered pair `(a, b)` climb from `b` to
the root collecting the nodes; the pair counts only
when the climb reaches `a`, its values are sorted
and scanned in runs (a run of three or more, or two
runs of two, disqualifies it), and its edge lengths
are summed. No arm searches this way: the star
jumps `left` past the second-largest `prev`, the
solution shrinks a frequency window node by node,
and the brute counts occurrences per position with
a nested scan. 1200 random trees from the LCG (seed
3486: `n` in `1..12`, uniform earlier parents,
lengths 1..10, values in 0..3), plus fixed example,
empty, single-node and `[2000000, 3]` large-length
cases on all three arms and the oracle before the
loop.

| | property |
|---|---|
| P1 | the three arms equal the all-pairs oracle |
| P2 | bounds: length within `[0, total edge length]`; nodes within `[1, n]` and the distinct-value count plus the one allowed duplicate; with an edge present, at least 2 nodes; zero length means one node |
| P3 | scaling every edge length by 3 scales the answer length by 3, same nodes |
| P4 | translating every value by 1000 changes nothing |
| P5 | negating every value changes nothing |
| P6 | reversing the edge list changes nothing |
| P7 | swapping every edge's endpoints changes nothing |
| P8 | all values equal: only a single edge can be special, so the longest edge wins with 2 nodes (`[0, 1]` for a single node) |
| P9 | a fresh-valued leaf under the root with an edge longer than the answer wins as `[length + 1000, 2]` |
| P10 | relabelling values all-distinct can only lengthen the best path, and the star still matches the oracle there |
| P11 | two-node trees exactly: equal values still take the whole edge, the one allowed duplicate |
| P12 | dropping the duplicate allowance (the distinct-only oracle) can only shorten the best path |
| P13 | the arms agree |

All 19,220 checks pass: `1200 cases: checksum
25727442, 19220 checks over 3 arms: 0 failures`.
The checksum folds in both oracle answer components
as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 trees from the LCG
(seed 3486), each 20000 nodes -- node `i > 0`
attached to a uniform earlier parent with length
1..10, `nums[i]` in 0..63 -- folding both answer
components into the checksum. Every implementation
prints `50 random cases: checksum 353187993`; that
sink was verified identical across the Kara, Rust, C
and Python mirrors, and `bench.sh` checks the
compiled Kara sink against the mirrors before
timing. Generation is inside the timed region for
every implementation. The C mirror specialises
where the bench lets it: values in 0..63 make the
last-occurrence table a direct-indexed array
instead of a hash map, and adjacency is flat
head/next arrays instead of a vector of vectors,
which is most of its lead. The Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 329 ms, Rust 230 ms (225 ms overflow-checks), C 53 ms, Python 2.93 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
