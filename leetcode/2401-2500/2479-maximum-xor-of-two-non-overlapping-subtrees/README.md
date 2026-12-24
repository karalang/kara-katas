# 2479. Maximum XOR of Two Non-Overlapping Subtrees

There is an undirected tree with `n` nodes labeled `0` to
`n - 1`, given by `edges`, rooted at node `0`; `values[i]`
is the value of node `i`. The **subtree** of a node is
that node plus all its descendants. Select two
**non-overlapping** subtrees (no common node); the score
is the bitwise XOR of the sums of values in the two
subtrees. Return the maximum possible score, or `0` if no
two non-overlapping subtrees exist. Constraints:
`2 <= n <= 5 * 10^4`, `edges.length == n - 1`,
`1 <= values[i] <= 10^9`, and `edges` is a valid tree.

```
n = 6, edges = [[0,1],[0,2],[1,3],[1,4],[2,5]],
       values = [2,8,3,6,2,5]  ->  24
n = 3, edges = [[0,1],[1,2]], values = [4,6,1]  ->  0
```

In the first, node 1's subtree sums to `8 + 6 + 2 = 16`
and node 2's to `3 + 5 = 8`, and `16 ^ 8 = 24`. In the
second the tree is a chain: every node's subtree contains
every later node's, so no disjoint pair exists and the
answer is the required `0`. That `0` is overloaded -- it
is also the honest maximum when disjoint pairs exist but
every pair of sums is equal, as in a root with two leaf
children of value `8` each (`8 ^ 8 = 0`). Two subtrees
overlap exactly when one root is an ancestor of the other,
so the root's own subtree, which contains everything, can
never be picked, and the root's own value is irrelevant to
the answer. The best pair need not be two leaves or two
siblings: it can be an internal subtree against a leaf in
another branch (the last shown case, `16 ^ 15 = 31`).
Subtree sums reach `5 * 10^4 * 10^9 < 2^46`, which does
not fit 32 bits; the trie arms walk bits `47..0`. `n < 2`,
outside the stated constraints, answers `0` in all arms so
the harnesses can exercise it.

The exclusion is the whole problem: a binary trie over
all subtree sums would happily pair a subtree with its
own descendant. Each arm excludes overlaps differently --
the star arm by *when* a sum enters the trie (only after
its whole subtree has been queried), the solution arm by
*where* a subtree sits in an Euler tour (only intervals
that have already ended are in the trie), and the brute
arm by writing the node lists out and checking them for
a shared node.

Each arm is `fn max_xor(n: i64, edges: Vec[Vec[i64]],
values: Vec[i64]) -> i64` (the solution arm as
`Solution.max_xor`; the brute arm as `max_xor_brute`).

## Approaches

| file | mechanism |
|---|---|
| `max_xor.kara` ★ | subtree sums folded up the parent chain, then a second explicit-stack walk that queries a 48-bit binary trie for each node's sum before descending and inserts the sum only after all descendants return, so the trie holds exactly the finished subtrees in other branches. O(n * 48) |
| `max_xor_solution.kara` | the Solution template's arm: Euler-tour intervals `[tin, tout]` (a subtree is exactly its interval), nodes bucketed by `tout`, swept in `tin` order into the same binary trie as their intervals end, each node querying before its own interval can be inserted. O(n * 48) |
| `max_xor_brute.kara` | the definition literally: every subtree written out as its node list with its sum, every pair tried, disjoint exactly when the lists share no node. Cubic-ish, harness keeps n <= 10 |
| `differential.kara` | the three arms against an ancestor-climbing oracle (sums built by climbing each value up its parent chain, disjoint exactly when neither root is met climbing from the other), seven more properties |

Probing notes: no language gap turned up and no silent
workaround was needed. Everything idiomatic works as
written: `Vec.filled(n, Vec.new())` for the adjacency
lists and for the solution arm's `tout` buckets,
`[[0, 1].to_vec(), ...].to_vec()` nested literals for the
shown edges, a `(i64, Vec[Vec[i64]], Vec[i64])` tuple
returned from the harness's `random_case` and destructured
at the call site, `values.clone()` for the sums array,
`members[j].contains(node)` for the brute arm's shared-node
check, and `^`, `>>`, `1 << bit` on `i64` sums above
`2^31`. Both trie arms use two flat child arrays (`next0` /
`next1`, `-1` for absent) and three parallel stacks for
(node, parent, state) rather than a struct-of-`Option`
trie or a stack of tuples; those are design choices for
the flat layout, not workarounds -- nothing was probed
that failed. The explicit stacks themselves are there so
a `5 * 10^4` chain does not recurse, in the Python mirror
as much as in Kara.

The three arms print the same 3 lines: the examples above
plus a two-node tree, a single node, two leaves that xor
to 15 and two that cancel to 0, a four-chain, an all-ones
balanced tree, sums at the `10^9` constraint edge, a huge
root value that changes nothing, three leaves, a branch
under a chain, edges given flipped, a `32 ^ 31` pair,
equal leaves beside a smaller one, and two longer cases
(`24 0 0 0 15 0 0 2 1023 31 24 15 15 63 9 0 29 31`);
every rooted tree on 2..6 nodes (every parent sequence)
with every choice of values in `{1, 8}` (`big sweep: 8564
combos, 132778 xor in all, checksum 687074267`); and 2000
random cases from the LCG (2..10 nodes, each node hung on
a uniform earlier parent, values 1..16, so sums stay small
and their xors collide and cancel often) (`2000 random
cases: 55542 xor in all, checksum 941605883`). Every
checksum folds in the answer via
`(check * 131 + got) % 1000000007`. `max_xor.py` mirrors
the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
ancestor-climbing oracle. 1500 random cases from the
harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the ancestor-climbing oracle |
| P2 | the answer is between 0 and the total of all values; a chain answers exactly 0 |
| P3 | scaling every value by 8 scales the answer by 8 |
| P4 | inflating the root's own value changes nothing |
| P5 | reversing the edge list and flipping every edge changes nothing |
| P6 | rotating the non-root labels (0 fixed) changes nothing |
| P7 | hanging the tree under a new root changes nothing |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 267906079,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 24 random cases from the LCG
(500..1999 nodes each, each node hung on a uniform earlier
parent, values `1 + (hi % 30000) * 32768 + lo` from two
LCG draws, so up to about `10^9`). Every implementation
prints `24 random cases: checksum 51857944`.

BENCHTAB

Measured by hand under the build lock (load average about
2.5 from sibling kata work; mins in parentheses), medians
of 5 runs after warmup: Kara 33.5 ms (min 31.0 ms), Rust
38.2 ms (min 37.0 ms; 36.7 ms with overflow checks on), C
25.2 ms (min 24.9 ms; its arrays are fixed buffers where
the others allocate a vector per case, and its adjacency
is CSR), and Python 500 ms (min 494 ms). Generation is
inside the timed region for every implementation, so
these numbers are as much about building ~30k nodes of
adjacency lists and edges as about the 48-bit trie walks
themselves. The Go mirror is written but untested -- no
Go toolchain on this machine.
