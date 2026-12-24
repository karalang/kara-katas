# 1973. Count Nodes Equal to Sum of Descendants

Given the root of a binary tree, return the number of nodes
whose value equals the sum of the values of all its
descendants. A descendant is any node strictly below it; the
node itself is not included, and a leaf's descendant sum is 0.

```
root = [10, 3, 4, 2, 1]       ->  2
root = [2, 3, null, 2, null]  ->  0
root = [0]                    ->  1
```

In the first example the root's descendants sum to
3 + 4 + 2 + 1 = 10 and its left child's to 2 + 1 = 3. In the
third, the single node's descendant sum is 0, which equals its
value.

**Constraints:** the tree has between 1 and 100000 nodes, and
`0 <= Node.val <= 100000`.

Each arm takes the tree as a level-order `Vec[i64]` in heap
indexing -- the children of slot `i` are slots `2i + 1` and
`2i + 2`, `-1` marks an absent node (node values are >= 0, so
the sentinel is unambiguous), and slots under an absent parent
are absent too; so the second example above is
`[2, 3, -1, 2, -1]` here. An empty tree (`[-1]`) answers 0.
The star arm is
`fn count_nodes_descendant_sum(level: Vec[i64]) -> i64`
(the solution arm as `Solution.count_nodes_descendant_sum`,
taking `own Vec[i64]`; the brute arm as
`count_nodes_descendant_sum_brute`).

## Approaches

| file | mechanism |
|---|---|
| `count_nodes_descendant_sum.kara` ★ | build a `shared struct Node` tree from the level-order array; post-order walk returning `(subtree sum, matching count)`, a node matching when its value equals the two child subtree sums. O(n) |
| `count_nodes_descendant_sum_solution.kara` | no tree built: children sit at larger heap slots than their parent, so one reverse index scan over the array has every subtree sum ready before its parent needs it. O(n) |
| `count_nodes_descendant_sum_brute.kara` | the statement literally: for every present node, recompute its descendant sum from scratch by traversing both child subtrees. O(n * height) balanced, O(n^2) skewed |
| `differential.kara` | the three arms against an ancestor-chain oracle (descendant-hood by climbing parent pointers), six more properties |

No language gap shaped any arm: the idiomatic
`shared struct Node` with `Option[Node]` children, recursive
build from the array, and a post-order returning a
`(i64, i64)` tuple destructured at each node all work as
written.

All three arms print the same 3 lines: the examples above plus
`[5]`, `[0, 0, 0]`, `[2, 1, 1]`, `[3, 1, 2, 0, 0]`, `[-1]`,
`[1, -1, 1, -1, -1, -1, 0]`, `[4, 2, 2, 1, 1, 1, 1]`,
`[6, 3, 3, 1, 2, 1, 2]` and `[0, -1, -1]`
(`2 0 1 0 3 1 3 0 2 2 2 1`); a complete tree of 65535 slots
with values in 0..5 from the LCG (`big tree: 65535 slots, 6892
matching` -- only near-leaf nodes can match at these values,
mostly zero leaves); and 2000 random well-formed level-order
trees of 1 to 31 slots (absent under an absent parent,
otherwise absent with probability 1/4 or a value in 0..5)
(`2000 random cases: 1913 matching, checksum 781412300`).
`count_nodes_descendant_sum.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
ancestor-chain oracle: `j` is a descendant of `i` iff climbing
parent pointers `(j - 1) / 2` from `j` reaches `i`, and each
node's descendant sum is added up pair by pair with no subtree
traversal anywhere. 1500 random trees from the harness recipe
(1 to 31 slots, values in 0..5).

| | property |
|---|---|
| P1 | the three arms equal the ancestor-chain oracle |
| P2 | the all-zero copy answers the present-node count |
| P3 | the root alone answers 1 iff it is 0 |
| P4 | every node matching implies all values are 0 |
| P5 | mirroring (swapping left/right everywhere) preserves the count |
| P6 | tripling every value preserves the count |
| P7 | the arms agree |

All 15,000 checks pass: `1500 cases: checksum 433365370, 15000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 32767-slot complete
trees with values in 0..5 from the LCG: each round builds the
shared-node tree from the level-order array and walks it
post-order. Every implementation prints `100 rounds of 32767
complete-tree: checksum 342929458`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.6
at the start and 1.6 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 243 ms, Rust 337 ms (352 ms with overflow checks on),
C 146 ms, and Python 4.93 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
