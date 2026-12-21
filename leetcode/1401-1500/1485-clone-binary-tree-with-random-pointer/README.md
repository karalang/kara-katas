# 1485. Clone Binary Tree With Random Pointer

Given a binary tree where each node also has a `random` pointer to
any node in the tree (or null), return a deep copy: new nodes with
the same values and the same left/right/random structure.

The tree is passed as `val`/`left`/`right`/`random` arrays (`-1` for
null, root at index 0), and each arm returns the clone serialized as
`(val, left, right, random)` quadruples in original node order, with
child/random indices naming original positions — so a correct clone
serializes back to the input quadruples, which is what the
differential checks. Examples (arrays, then serialization):

```
val [1,4,7], left [-1,2,-1], right [1,-1,-1], random [-1,2,-1]
  ->  1,-1,1,-1, 4,2,-1,2, 7,-1,-1,-1
val [1,2,3], left [1,-1,-1], right [2,-1,-1], random [1,1,1]
  ->  1,1,2,1, 2,-1,-1,1, 3,-1,-1,1
val [1], left [-1], right [-1], random [0]   (self-random)
  ->  1,-1,-1,0
```

**Constraints:** `0 <= number of nodes <= 1000`.

Each arm is `fn clone_tree(val: Vec[i64], left: Vec[i64], right:
Vec[i64], random: Vec[i64]) -> Vec[i64]` (the solution arm as
`Solution.clone_tree`).

Probing note: a `shared struct Node { val: i64, mut left:
Option[Node], mut right: Option[Node], mut random: Option[Node] }`
graph with a random cycle builds and mutates as written in Kāra;
`Option[Box[Node]]` is rejected with a clear diagnostic (no `Box`).
No gap filed.

## Approaches

| file | mechanism |
|---|---|
| `clone_tree.kara` ★ | DFS preorder creation, `Map` original index -> clone index, then a wiring pass. O(n) |
| `clone_tree_solution.kara` | the Solution template's arm: BFS creation order, same Map. O(n) |
| `clone_tree_brute.kara` | recursive creation over tree edges, original->clone by linear search. O(n^2) |
| `differential.kara` | the three arms against the statement read literally (clone serializes to the input), five more properties |

The ★ and solution arms print the same 3 lines: the examples above;
a 100000-node heap-shaped tree with LCG values and random targets
(`100000 nodes: checksum 562021289`); and 2000 random cases
(`2000 random cases: checksum 455709828`). The brute arm's big line
runs the first 2000 nodes. `clone_tree.py` mirrors the ★ arm,
byte-identical.

## Differential

1500 random heap-shaped trees, 1..30 nodes, random target uniform in
`-1..n-1` (self and cycles included).

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | one quadruple per node |
| P3 | random targets preserved |
| P4 | values preserved in order |
| P5 | no random pointers still clones correctly |
| P6 | the ★ arm's answer |

All 12,000 checks pass: `1500 cases: checksum 192186888, 12000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of a 100000-node heap-shaped
tree with LCG values and random targets. Every implementation prints
`200 rounds of 100000 nodes: checksum 45805676`. (The C mirror uses a
direct-index array instead of a hash map, since indices are dense;
noted in its source.)

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet. The Go mirror is written but untested
(no Go toolchain in the authoring sandbox).
