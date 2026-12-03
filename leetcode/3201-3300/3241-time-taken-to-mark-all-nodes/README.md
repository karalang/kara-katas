# 3241. Time Taken to Mark All Nodes

There exists an **undirected** tree with `n` nodes numbered `0` to `n -
1`. You are given a 2D integer array `edges` of length `n - 1`, where
`edges[i] = [u_i, v_i]` indicates that there is an edge between nodes
`u_i` and `v_i` in the tree. Initially, **all** nodes are **unmarked**.
For each node `i`: if `i` is odd, the node will get marked at time `x`
if there is **at least** one node adjacent to it which was marked at
time `x - 1`; if `i` is even, the node will get marked at time `x` if
there is **at least** one node adjacent to it which was marked at time
`x - 2`. Return an array `times` where `times[i]` is the time when all
nodes get marked in the tree, if you mark node `i` at time `t = 0`.
Note that the answer for each `times[i]` is **independent**, i.e. when
you mark node `i` all other nodes are unmarked.

```
edges = [[0, 1], [0, 2]]                  ->  [2, 4, 3]
edges = [[0, 1]]                          ->  [1, 2]
edges = [[2, 4], [0, 1], [2, 3], [0, 2]]  ->  [4, 6, 3, 5, 5]
```

**Constraints:** `2 <= n <= 10^5`, `edges.length == n - 1`,
`edges[i].length == 2`, `0 <= edges[i][0], edges[i][1] <= n - 1`. The
input is generated such that `edges` represents a valid tree.

## Approaches

The marks spread along every path at once, so the time to mark the
whole tree from a start is its longest path out, each node on the path
weighing 1 if odd and 2 if even and the start itself free.

| file | mechanism |
|---|---|
| `marking.kara` ★ | rerooting over a breadth-first order: a sweep up keeps each node's best and second best paths down through different children, and a sweep down hands every child the best path leaving through its parent. O(n) |
| `marking_sweeps.kara` | counted with both ends a path weighs the same either way, the distance between the tips of pendant edges of half a node's weight; the farthest tip from anywhere is an end of a diameter, so two sweeps find the ends and each node's time is its larger path weight to them, less its own weight. O(n) |
| `marking_split.kara` | rerooting by recursion, each child handed the best path through its parent from prefix and suffix maxima over the parent's children. O(n) |
| `marking_multiset.kara` | rerooting with a multiset of the children's paths at each node, a `SortedMap` from path to count, a child's own path taken out to read the best left and put back. O(n log n) |
| `marking_solution.kara` | a Rust solution as LeetCode's Rust users write it: `dfs` and `reroot` declared inside the method over `usize` nodes and a `Vec<(i32, i32, usize)>` of longest, second longest and the child the longest goes through; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (a path of five from an even end, a star of six round node 3, and
the second example with its edge written the other way), one line of
times each; 100000 nodes, the constraints' most (a path, a star round
node 0, and a random tree), each folded to its largest time and a
checksum; then 3000 random trees of 2 to 40 nodes, each node joined to
one of the 1 to 6 nodes before it, folded into a checksum. `marking.py`
mirrors the ★ arm, and its output is byte-identical.

```
[2, 4, 3]
[1, 2]
[4, 6, 3, 5, 5]
[6, 5, 3, 5, 6]
[3, 3, 3, 2, 3, 3]
[1, 2]
(149999, 623240400) (4, 405249945) (83, 366342568)
3000 random trees: largest-time sum 59627, checksum 202145589
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each start, time runs one step at a time from 0,
an odd node is marked at time `x` when a neighbour was marked by time
`x - 1` and an even node when one was marked by time `x - 2`, and the
start's answer is the time the last node is marked. It draws 2000
random trees of 2 to 12 nodes, each node joined to one of the 1 to 4
nodes before it, all before any arm answers.

| | property |
|---|---|
| P1 | the times are the literal reading's |
| P2 | the edges listed backwards, each with its ends swapped: the same times |
| P3 | across every edge `(u, v)`, `u`'s time is at most `v`'s time and `v`'s own weight, and the other way round |
| P4 | a new leaf hung on node 0: no time drops |
| P5 | every time at least 1 and at most `2 (n - 1)` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, time sum 102367: checksum
65968807, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same trees gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the second best path kept only when the best moves down | P1 547, P2 890, P6 547 |
| M2 | ★: a child handed its own path back through its parent | P1 1917, P5 1067, P6 1917 |
| M3 | sweeps: the second sweep started from node 0 again | P1 2000, P3 2000, P5 2000, P6 2000 |
| M4 | sweeps: every start's weight taken as 1 | P1 2000, P3 1576, P6 2000 |
| M5 | split: the suffix taken from the child itself | P1 1917, P5 1067, P6 1917 |
| M6 | split: the prefix not carried forward | P1 96, P2 162, P3 28, P6 96 |
| M7 | multiset: a child's path taken out along with its twins | P1 112, P6 112 |
| M8 | multiset: a child's only path never taken out | P1 1917, P5 1067, P6 1917 |
| M9 | solution: the second longest path kept only when the longest moves down | P1 455, P2 890, P6 455 |
| M10 | solution: every child handed the second longest path | P1 1054, P3 472, P6 1054 |

One mutant of the first draft survived and was replaced: in the
multiset arm, leaving a child's path counted once too often when a
sibling's path of the same length remained changed no answer, and
cannot, since the largest path left is the same either way.

## Benchmarks

The bench runs the ★ arm on 16 random trees of 100000 nodes, the
constraints' most, each node joined to one of the 1 to 1000 nodes
before it, all drawn before any is answered, in all five languages.
Every implementation prints `16 trees of 100000 nodes: largest-time sum
26479, checksum 427280043`.

BENCHTAB

## Verification

All five arms print the same output as `marking.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three of the four arms of my own checked clean as written: `while let
Some(u) = stack.pop()` for a depth-first walk, two recursive functions
100000 deep on the path (run, build and the interpreter all took them),
prefix and suffix maxima filled from both ends in one loop, and a
`Vec[SortedMap[i64, i64]]` indexed `paths[p][own] = ...` to insert. The
multiset arm was not: I read its largest key with Rust's
`last_key_value()`, which `karac check` refused with E0236, naming
Kāra's `last()`; `karac fix` made that one edit.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 53 fixes; a second run found nothing left. The two functions
declared inside the method, `dfs` and `reroot`, were moved out to the
top level. `struct Solution {}` was added; `Vec<..>` became `Vec[..]`;
`vec![vec![]; n]` became `Vec.filled(n, Vec.new())` and `vec![(0, 0, 0);
n]` and `vec![0; n]` became `Vec.filled`s; `for e in &edges` became `for
e in ref edges` and `for &y in &g[x]` became `for y in ref g[x]`;
`&Vec<..>` and `&mut Vec<..>` parameters became `ref` and `mut ref`, and
the calls lost their `&` and `&mut` for `mut` where the parameter
writes; `usize::MAX` became `usize.MAX`; and in the glue `|&v|` lost its
`&` and `Solution::` became `Solution.`. The `usize` nodes, `(y % 2) as
i32`, the tuple `nodes[x] = (max_d, max_d2, my)` and its destructuring,
and the glue's `.into_iter().map(|t| t as i64)` passed as written.
