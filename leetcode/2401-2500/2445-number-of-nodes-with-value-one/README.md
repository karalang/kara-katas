# 2445. Number of Nodes With Value One

There is a tree with `n` nodes labelled `1` to `n`, node `1`
the root, and the parent of node `v` is `floor(v / 2)` -- so
the children of `v` are `2v` and `2v + 1` when they are at
most `n`, a complete binary tree in heap order. Every node
starts with value `0`. For each query `queries[i]`, flip
every value in the subtree of that node (0 becomes 1 and
vice versa). Return the total number of nodes with value
`1` after all queries. Constraints: `1 <= n <= 10^5`,
`1 <= queries.length <= 10^5`, `1 <= queries[i] <= n`.

```
n = 5, queries = [1, 2, 5]  ->  3
n = 3, queries = [2, 3, 3]  ->  1
```

In the first, the root query flips all five nodes, the
query on 2 flips 2, 4 and 5 back, and the query on 5 flips
5 again, leaving 1, 3 and 5 at 1. In the second, the two
queries on 3 cancel and only node 2 ends at 1. The empty
query list is outside the stated constraints; the arms
answer `0` for it anyway, so they agree there too and the
harnesses can exercise it.

A query on `q` flips exactly the subtree of `q`, so node
`v` is flipped by precisely the queries sitting on
ancestors of `v` (itself included), and ends at 1 exactly
when that count is odd. Folding the queries into a
difference array on the tree -- `flip[q]` toggled once per
query, so a cancelling pair vanishes before any walking --
and then making one DFS from the root carrying the parity
accumulated so far gives every node's final value on the
way down: entering `v` xors in `flip[v]`, and the running
parity is `v`'s value. No subtree is ever re-walked,
however many queries overlap.

Each arm is `fn number_of_nodes(n: i64, queries: Vec[i64])
-> i64` (the solution arm as `Solution.number_of_nodes`;
the brute arm as `number_of_nodes_brute`).

## Approaches

| file | mechanism |
|---|---|
| `number_of_nodes.kara` ★ | parity to the root: queries fold into a tree difference array `flip[q]`, one DFS carries the accumulated parity, which is each node's final value. O(n + queries) |
| `number_of_nodes_solution.kara` | the Solution template's arm: explicit simulation, a value array and an explicit-stack walk of each query's whole subtree, flipping as it goes. O(n + total subtree sizes) |
| `number_of_nodes_brute.kara` | the definition node by node: for every node, scan every query and climb towards the root checking whether the queried node is an ancestor; odd count means 1. O(n * queries * depth) |
| `differential.kara` | the three arms against a literal oracle (value array; per query, scan every node and flip it exactly when its climb to the root meets the queried node), seven more properties |

Probing notes: everything idiomatic worked as first
written, no gaps found. `flip[q] ^= 1` compound xor
assignment, a recursive helper taking the difference array
as `flip: ref Vec[i64]` and passing it straight down the
recursion, `Vec.filled(n + 1, 0)` for the value and parity
arrays, an explicit stack as a `Vec[i64]` literal with
`stack.pop().unwrap()`, a `struct Case { n, queries }`
returned from the harness generator with its fields moved
out at the call site, `queries.clone()` then `push` for
the differential's appended-query properties, and passing
the same `Vec[i64]` to the oracle and all three arms in
turn. The heap labelling keeps all child and parent
arithmetic in plain `i64` (`2 * v`, `2 * v + 1`, `x / 2`),
so no tree type is needed anywhere.

The three arms print the same 3 lines: the examples above
plus a lone root, the empty query list (the extension), two
child subtrees of a 7-node tree, a root query and a doubled
root query, a cancelling pair around a leaf query, a triple
root query, four leaves, a doubled child beside its
sibling, two subtrees of a 10-node tree, the maximum-size
tree flipped at the root and at its last node, and a
two-level overlap (`3 1 1 0 6 7 0 1 1 4 3 3 6 100000 1 11`);
for `n = 1..10` every subset of nodes queried exactly once
(`big sweep: 2046 combos, 9217 ones in all, checksum
989322135`); and 2000 random cases from the LCG (1..30
nodes, 0..30 queries, repeats frequent so cancelling pairs
abound) (`2000 random cases: 14691 ones in all, checksum
31404261`). Every checksum folds in the answer via
`(check * 131 + got) % 1000000007`. `number_of_nodes.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal oracle. 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between 0 and n |
| P3 | reversing the queries changes nothing |
| P4 | appending the same query twice changes nothing |
| P5 | appending a root query complements the answer to n |
| P6 | running every query twice over answers 0 |
| P7 | rotating the queries changes nothing |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 145327560,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random cases from the LCG
(1..100000 nodes and 1..100000 queries each). Every
implementation prints `200 random cases: checksum
99475049`.

BENCHTAB

Measured by hand under the build lock (load average about
2.7 before timing, rising to about 3.5 during the Python
runs, from sibling work; mins in parentheses), whole-process
medians of 5 runs after warmup: Kāra 23.6 ms (min 23.5 ms),
Rust 23.3 ms (min 23.0 ms), C 26.2 ms (min 25.4 ms; its
query array is a fixed buffer where the others allocate a
vector per case, though its difference array is calloc'd),
and Python 3322 ms (min 2761 ms, median of 3 after warmup,
the spread reflecting the rising load). Generation is
inside the timed region for every implementation, so these
numbers are as much about building a ~10-million-query
workload as about the parity walk itself; at this load the
compiled implementations are close, Kāra and Rust
indistinguishable. The Go mirror is written but untested --
no Go toolchain on this machine.
