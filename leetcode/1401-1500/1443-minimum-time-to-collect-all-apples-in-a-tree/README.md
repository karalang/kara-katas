# 1443. Minimum Time to Collect All Apples in a Tree

Given an undirected tree of `n` nodes (`edges`) and `hasApple[i]`
saying whether node `i` holds an apple, return the minimum time to
walk from node 0 and collect every apple, where traversing an edge
costs 1 in each direction.

```
n = 7, edges = [[0,1],[0,2],[1,4],[1,5],[2,3],[2,6]]
hasApple = [false,false,true,false,true,true,false]   ->  8
hasApple = [false,false,true,false,false,true,false]  ->  6
hasApple = [false,false,false,false,false,false,false] ->  0
```

**Constraints:** `1 <= n <= 10^5`, `edges.length == n - 1`.

Each arm is `fn min_time(n: i32, edges: Vec[Vec[i32]], has_apple:
Vec[bool]) -> i32` (the solution arm as `Solution.min_time`).

## Approaches

| file | mechanism |
|---|---|
| `min_time.kara` ★ | adjacency lists, then recursive post-order DFS; a subtree holding an apple charges 2 for the edge to its parent. O(n) |
| `min_time_solution.kara` | the Solution template's arm: iterative stack order from the root, walked backwards propagating need to parents. O(n) |
| `min_time_brute.kara` | parent pointers found by scanning the edge list, then climb from every apple marking needed edges. O(n^2) |
| `differential.kara` | the three arms against the literal needed-edge marking, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's three
examples, a lone apple at the root, and an apple at the end of a
chain (`8 6 0 0 6`); a heap-shaped tree of 100000 nodes with an
apple at every seventh node (`100000 nodes: 82138`); and 2000 random
trees of 1 to 30 nodes (`2000 random cases: 29996 in all, checksum
328581237`). The brute arm prints the same first and third lines, but
its big line runs the first 2000 nodes (`first 2000 of 100000 nodes:
1638`). `min_time.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the literal
reading: mark every edge on a root-to-apple path, charge 2 per marked
edge. 1500 random trees of 1 to 14 nodes.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the time is always even |
| P3 | no apples, no walk |
| P4 | adding an apple never shortens the walk |
| P5 | never worse than walking every edge |
| P6 | the ★ arm's answer |

All 12,000 checks pass: `1500 cases: checksum 978724753, 12000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 heap-shaped trees of 100000 nodes,
apples drawn with probability 1/7. Every implementation prints
`50 rounds of 100000 nodes: checksum 367860423`. The C version uses
CSR adjacency; the others build adjacency lists.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
