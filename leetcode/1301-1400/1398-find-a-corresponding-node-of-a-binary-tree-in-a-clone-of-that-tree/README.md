# 1398. Find a Corresponding Node of a Binary Tree in a Clone of That Tree

Given two binary trees `original` and `cloned` and a reference to a
node `target` in the original tree, return a reference to the same
node in the cloned tree. Neither tree nor the target may be changed,
and the answer must be a reference to a node in the cloned tree.

```
tree = [7,4,3,null,null,6,19], target = 3  ->  3
tree = [7], target = 7                     ->  7
tree = [8,null,6,null,5,null,4,null,3,null,2,null,1], target = 4  ->  4
```

**Constraints:** the number of nodes in the tree is in the range
`[1, 10^5]`, the values of the nodes of the tree are unique, and
`target` is a node from the original tree and is not `null`. Follow
up: solve the problem if repeated values on the tree are allowed.

Here each tree is held as left/right child arrays: `left[i]` and
`right[i]` are node `i`'s children in the original, or `-1` for none,
with the root at 0, and `cleft`/`cright` likewise for the clone, whose
node ids are a permutation of the original's, so the answer is the
clone id of the target rather than a value match. Each arm is
`fn get_target_copy(left: Vec[i32], right: Vec[i32], cleft: Vec[i32],
cright: Vec[i32], croot: i64, target: i64) -> i64`, with `croot` the
clone's root id (the solution and brute arms carry their own names).

## Approaches

| file | mechanism |
|---|---|
| `get_target_copy.kara` ★ | original and clone walked in parallel depth-first from the two roots, a stack of (node, clone) pairs; the clone paired with the target is the answer. O(n) |
| `get_target_copy_solution.kara` | the same parallel walk breadth-first, a queue of (node, clone) pairs read by a head index, in a `Solution` impl. O(n) |
| `get_target_copy_brute.kara` | the root-to-target path found by scanning every node's children for each step up, then replayed from the clone's root. O(n^2) worst case |
| `differential.kara` | the three arms against the permutation that built the clone, and the properties below |

The ★ and solution arms print the same 3 lines: a three-node chain
whose target's clone is node 1 and a root target whose clone root is
node 1 (`1 1`); a drawn 100000-node complete tree, the constraints'
most, with permuted clone ids, asked for its last node (`100000
nodes: 19081`); and 2000 random complete trees of 1 to 30 nodes, each
with a drawn target (`2000 random cases: checksum 856390708`). The
brute arm's harness is the same but for its big line, drawn at 2000
nodes for its quadratic path search (`2000 nodes: 1081`); its other
two lines match. `get_target_copy.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and draws 2000
complete trees of 1 to 30 nodes, each clone's ids a drawn permutation
of the original's, with a drawn target; the permutation itself is the
oracle. Seven checks a case:

| | property |
|---|---|
| P1 | each of the three arms' answer is the permutation's image of the target |
| P2 | the ★ arm's answer is in range, `0 <= answer < n` |
| P3 | the root maps to the clone root |
| P5 | the ★ and solution arms agree |
| P6 | the solution and brute arms agree |

All 14,000 checks pass: `2000 cases: checksum 856390708, 14000 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs 200 rounds. Each round draws a 100000-node complete
tree, the constraints' most, and its clone under a fresh permutation
of the node ids, all from one continuing seed, then asks the ★ arm
for the clone of the last node and folds the answer into a checksum.
Every implementation prints `1398 bench checksum 20889016`. The work
a round is building the two trees' child arrays and the permutation,
then the parallel depth-first walk, which visits nodes until it
reaches the target.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements have been taken yet.
