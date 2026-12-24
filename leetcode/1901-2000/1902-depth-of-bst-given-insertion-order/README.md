# 1902. Depth of BST Given Insertion Order

`order` is a permutation of distinct values. Insert them one by
one into a binary search tree, each new value going left or
right at every node it meets until it reaches an empty slot.
Return the depth of the finished tree, the root counting as
depth 1.

```
order = [2,1,4,3]  ->  3
order = [2,1,3]    ->  2
order = [1,2,3,4]  ->  4
```

**Constraints:** `1 <= order.length <= 10^5`, the values
distinct. The harness big line uses the full 100000 values as a
shuffled permutation; shuffled, the tree stays shallow enough
that the recursive arms finish easily, where a sorted order
would make it a 100000-deep chain.

Each arm is `fn bst_depth(order: Vec[i64]) -> i64` (the solution
arm as `Solution.bst_depth`, taking `own Vec[i64]`; the brute
arm as `bst_depth_brute`). A new value's parent is always one of
its two neighbours among the values already inserted, and the
deeper of the two, so its depth is one more than that
neighbour's.

## Approaches

| file | mechanism |
|---|---|
| `bst_depth.kara` ★ | every inserted value's depth in a `SortedMap`; predecessor by `floor`, successor as the first entry of `range_from` (there is no `ceil`), new depth one more than the deeper neighbour. O(n log n) |
| `bst_depth_solution.kara` | the Solution template's arm: build the tree as a recursive `shared struct Node`, inserting each value down from the root, then read the height back off it. O(n · depth) |
| `bst_depth_brute.kara` | no tree built: the first value is the root, smaller values recurse left and larger right, each in insertion order. O(n · depth) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

All three arms print the same 3 lines: LeetCode's three
examples, a single value, a descending chain, and a balanced
seven (`3 2 4 1 4 3`); a shuffled permutation of 100000
(`100000 shuffled: 43`); and 2000 random shuffled permutations
of 1 to 12 values (`2000 random cases: 8506 in all, checksum
124651127`). `bst_depth.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
statement read literally: insert each value into arrays of
nodes, walking down from the root to its empty slot, and take
the deepest slot any value lands in. 1500 random shuffled
permutations of 1 to 12 values, each with a scale factor drawn
for P3 and P4. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | shallowest full tree holding n nodes <= answer <= n |
| P3 | relabelling the values in order changes nothing |
| P4 | appending a new extreme adds at most one level |
| P5 | the last insertion adds at most one level over its prefix |
| P6 | the arms agree |

All 12,000 checks pass on every arm: `1500 cases: checksum
163047406, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 40 rounds of a shuffled permutation
of 20000. Every implementation prints `40 rounds of 20000
shuffled: checksum 119920778`. Rust keeps the depths in a
`BTreeMap`; C and Go, having no ordered map, keep them in a
treap keyed by value; the Python version finds the neighbours
with `bisect` over the sorted inserted values.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 4.3
at the start and 6.3 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 361 ms, Rust 319 ms (322 ms with overflow checks on),
C 385 ms, and Python 12.86 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
