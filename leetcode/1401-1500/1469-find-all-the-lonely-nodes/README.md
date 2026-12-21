# 1469. Find All The Lonely Nodes

Given the root of a binary tree, return the values of all lonely
nodes: a node is lonely if it is the only child of its parent.
The root is not lonely. Any order is accepted; the harness sorts.

```
[1,2,3,null,4]                                        ->  [4]
[7,1,4,6,null,5,3,null,null,null,null,null,2]         ->  [2,6] sorted
[11,99,88,77,null,null,66,55,null,null,44,33,null,null,22]
                                                      ->  [22,33,44,55,66,77] sorted
```

**Constraints:** `1 <= number of nodes <= 1000`, `1 <= Node.val <= 10^6`.

The tree is passed as `val`/`left`/`right` arrays (`-1` for a missing
child, root at index 0). Each arm is
`fn lonely_nodes(val: Vec[i64], left: Vec[i64], right: Vec[i64]) -> Vec[i64]`
(the solution arm as `Solution.lonely_nodes`), returning sorted values.

## Approaches

| file | mechanism |
|---|---|
| `lonely_nodes.kara` ★ | DFS stack; a node with exactly one child makes that child lonely. O(n) |
| `lonely_nodes_solution.kara` | the Solution template's arm: BFS with `VecDeque`. O(n) |
| `lonely_nodes_brute.kara` | reachable set, then a parent scan for every node. O(n^2) |
| `differential.kara` | the three arms against the statement read literally (parent of each reachable node), five more properties |

The ★ and solution arms print the same 3 lines: the examples above
plus a single node (`4 | 2,6 | 22,33,44,55,66,77 | `); a 100000-node
heap-shaped tree (`100000 nodes: 1 lonely, sum 999`); and 2000 random
cases (heap-shaped, each child dropped with probability 1/4, so some
subtrees are unreachable) (`2000 random cases: 3801 lonely in all,
checksum 17502278`). The brute arm's big line runs the first 2000
nodes. `lonely_nodes.py` mirrors the ★ arm, byte-identical.

## Differential

1500 random cases of the same shape as the harness random line.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | no more lonely nodes than nodes |
| P3 | output sorted |
| P4 | mirror image (left/right swapped) gives the same values |
| P5 | adding 7 to every value shifts the answer by 7 |
| P6 | the ★ arm's answer |

All 12,000 checks pass: `1500 cases: checksum 323732968, 12000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of a 100000-node heap-shaped
tree with LCG values. Every implementation prints
`200 rounds of 100000 nodes: checksum 710002077`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet. The Go mirror is written but untested
(no Go toolchain in the authoring sandbox).
