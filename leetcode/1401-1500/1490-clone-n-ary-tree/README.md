# 1490. Clone N-ary Tree

Given a root of an N-ary tree, return a deep copy (clone) of the
tree. Each node in the tree contains a value (`int`) and a list of
children (`List[Node]`).

N-ary tree input serialization is represented in their level order
traversal, each group of children is separated by the null value.

```
[1,null,3,2,4,null,5,6]                                  ->  same
[1,null,2,3,4,5,null,null,6,7,null,8,null,9,10,null,null,
 11,null,12,null,13,null,null,14]                         ->  same
[]                                                       ->  []
```

**Constraints:** the depth of the tree is less than or equal to
1000, the total number of nodes is between 0 and 10^4. The harness
and bench draw past the node constraint (100000 nodes, arity-3
heap shape, depth about 11) to probe at scale; values stay in
0..999 there and 0..99 in the random cases.

Here the tree is given as index arrays — `val: Vec[i64]` and
`children: Vec[Vec[i64]]`, node 0 the root, `children[i]` the
indices of node `i`'s children — and each arm returns the clone
serialized back in LeetCode's level-order format with `-1` for
null (values are non-negative, so the sentinel is unambiguous) and
trailing separators trimmed. Each arm is
`fn clone_tree(val: Vec[i64], children: Vec[Vec[i64]]) -> Vec[i64]`
(the solution arm as `Solution.clone_tree`, taking `own` arrays).

## Approaches

| file | mechanism |
|---|---|
| `clone_tree.kara` ★ | recursive `struct Node { val, children: Vec[Node] }` built from the arrays, deep-cloned recursively into fresh `Node`s, serialized by levels over `Vec[ref Node]`. O(n) |
| `clone_tree_solution.kara` | the Solution template's arm: BFS queue clone into fresh val/children index arrays (clone nodes numbered in level order), then serialize the clone arrays. O(n) |
| `clone_tree_brute.kara` | recursive index-array rebuild: originals appended to fresh val/children arrays in preorder (an arena), clone root found by linear search, then serialize. O(n) |
| `differential.kara` | the three arms against the original serialized literally, clone/original independence under mutation, three more properties |

The recursive struct type needs no workaround: `struct Node { val:
i64, children: Vec[Node] }` checks, builds, clones and mutates as
written, and `#[derive(Clone)]` on it also works (the differential
checks the derived clone agrees). One ownership note: a `Node`
cannot be moved out of a `Vec[Node]` by index (`queue[head]` is a
`ref Node` and `Node` is not `Copy`), so the ★ serializer walks
levels of `Vec[ref Node]` instead of a queue of owned nodes —
borrowing each level while collecting the next.

All three arms print the same 3 lines: LeetCode's three examples
plus a single node (`[1,null,3,2,4,null,5,6] |
[1,null,2,3,4,5,null,null,6,7,null,8,null,9,10,null,null,11,null,12,null,13,null,null,14]
| [] | [7]`); a 100000-node arity-3 heap tree (`100000 nodes:
checksum 96647985`); and 2000 random trees of 0 to 30 nodes
(parent of node `i` drawn from `0..i`) (`2000 random cases:
checksum 416697816`). `clone_tree.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
original tree serialized literally from the index arrays. 1500
random trees of 0 to 25 nodes. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | every arm's clone serialization = the original's |
| P2 | same token count as the original serialization |
| P3 | one value token per node |
| P4 | mutating the clone (root value, extra child) leaves the original unchanged |
| P5 | the mutation is visible in the clone's serialization |
| P6 | the derived `Clone` serialization agrees with the original |

P4–P6 run on the ★ arm's `Node` values directly. All 11,838
checks pass: `1500 cases: checksum 220109869, 11838 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 rounds of a 100000-node arity-3
heap-shaped tree (values drawn from 0 to 999): build, deep clone,
serialize. Every implementation prints `20 rounds of 100000 nodes:
checksum 262204936`. Rust and Go mirror the recursive `Node`
struct; Python uses nested `[val, children]` lists; C clones into
a fresh arena value array (children implicit in the heap shape)
and serializes over a queue of clone indices.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
