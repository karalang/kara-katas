# 3112. Minimum Time to Visit Disappearing Nodes

There is an undirected graph of `n` nodes. You are given a 2D array
`edges`, where `edges[i] = [u_i, v_i, length_i]` describes an edge
between node `u_i` and node `v_i` with a traversal time of `length_i`
units.

Additionally, you are given an array `disappear`, where `disappear[i]`
denotes the time when node `i` disappears from the graph and you won't
be able to visit it.

The graph might be disconnected and might contain multiple edges.

Return the array `answer`, with `answer[i]` denoting the **minimum**
units of time required to reach node `i` from node 0. If node `i` is
**unreachable** from node 0, then `answer[i]` is -1.

```
n = 3, edges = [[0,1,2],[1,2,1],[0,2,4]], disappear = [1,1,5]  ->  [0,-1,4]
n = 3, edges = [[0,1,2],[1,2,1],[0,2,4]], disappear = [1,3,5]  ->  [0,2,3]
n = 2, edges = [[0,1,1]],                 disappear = [1,1]    ->  [0,-1]
```

**Constraints:** `1 <= n <= 5 * 10^4`; `0 <= edges.length <= 10^5`;
`0 <= u_i, v_i <= n - 1`; `1 <= length_i <= 10^5`; `disappear.length
== n`; `1 <= disappear[i] <= 10^5`.

## Approaches

Arriving earlier never hurts: a node reached before its deadline can
be left at once, so the earliest arrival at every node is a shortest
path in which each step is taken only if it lands before the next
node's deadline.

| file | mechanism |
|---|---|
| `time.kara` ★ | Dijkstra with a smallest-first `PriorityQueue` of (time, node), stale entries skipped, an arrival kept only while it beats `disappear[v]`. O((n + m) log m) |
| `time_scan.kara` | Dijkstra without a heap: each round scans every node for the earliest unsettled one. O(n^2 + m) |
| `time_spfa.kara` | label correcting with a FIFO `VecDeque` (SPFA): a node whose time improves is queued again; times held as `Option[i64]`. O(n m) at worst |
| `time_sorted.kara` | Dijkstra over a `SortedSet` of (time, node): a better arrival removes the node's old entry before inserting the new one. O((n + m) log n) |
| `time_solution.kara` | a Rust solution as LeetCode's Rust users write it: adjacency of `(usize, i32)`, a `BinaryHeap` of `Reverse((i32, usize))`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 3000
nodes with 6000 random edges of lengths 1 to 1000 and deadlines up to
20000; then 5000 random graphs of 1 to 12 nodes and 0 to 20 edges of
lengths 1 to 10 with deadlines 1 to 30, the times summed and a
checksum. The random edges can be loops; a loop never helps, and every
arm and the mirror take it like any edge. `time.py` mirrors the ★ arm,
and its output is byte-identical.

```
[0, -1, 4] [0, 2, 3] [0, -1]
3000 nodes: time sum 4850043, checksum 859533548
5000 random graphs: time sum 49394, checksum 827516850
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every (node, time) a walk from node 0 can stand at is
searched, a step taken only when it arrives before the next node
disappears; each node's answer is the earliest time it is stood at, -1
if never. Times never pass the latest deadline, so the states are
finite. It draws 2000 random graphs of 1 to 7 nodes and 0 to 10 edges
of lengths 1 to 6 with deadlines 1 to 20, all before any arm answers.

| | property |
|---|---|
| P1 | the times are the literal reading's |
| P2 | the edges listed backwards, each with its ends swapped: the same times |
| P3 | every deadline raised to 10^6: no node lost, none later |
| P4 | every length and deadline doubled: every time doubled |
| P5 | a node with no edges added: the same times, then -1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 graphs, time sum 4431: checksum
862355638, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same graphs, the same state
search over a `set`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an arrival at the deadline itself kept | P1 142, P6 142 |
| M2 | ★: every edge one way only | P1 765, P2 1102, P6 765 |
| M3 | scan: the latest node settled first, not the earliest | P1 19, P3 7, P6 19 |
| M4 | scan: the deadline never checked | P1 522, P6 522 |
| M5 | spfa: an improved node queued only if already queued | P1 441, P6 441 |
| M6 | spfa: the first arrival kept, never improved | P1 307, P2 474, P3 68, P6 307 |
| M7 | sorted: the deadline read at the node left, not the node reached | P1 614, P6 614 |
| M8 | sorted: every step one longer | P1 1129, P4 1129, P6 1129 |
| M9 | solution: an entry equal to the known time skipped, the start included | P1 1129, P6 1129 |
| M10 | solution: every edge one way only | P1 765, P2 1102, P6 765 |

## Benchmarks

The bench runs the ★ arm on 4 random graphs of 100000 nodes and 200000
edges of lengths 1 to 1000 with deadlines 1 to 10000, all built first,
in all five languages, every time folded into the checksum; about half
the nodes are reached. Each language uses its own heap: `BinaryHeap`
of `Reverse` in Rust, `container/heap` in Go, `heapq` in Python, and a
hand-written binary heap in C. Every implementation prints `4 graphs
of 100000 nodes and 200000 edges: checksum 721637281`.

BENCHTAB

## Verification

All five arms print the same output as `time.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written. The differential's
literal reading first ended with `position(|s| s).map(|t| t as i64)`;
`karac check` warned the cast is redundant (`position` already gives
an `i64`), and `karac fix` removed the cast but left the identity
`.map(|t| t)`, which was then deleted by hand.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 51 fixes; a second run found nothing left. The two `use
std::...` lines were dropped and `struct Solution {}` added; the heap
idiom was rewritten whole: `BinaryHeap::new()` became
`PriorityQueue.new()` (Kāra's pops the smallest first), and the
`Reverse(..)` wrapping in both pushes and in the `while let` pattern
was dropped, the first push's `(0, 0usize)` becoming `(0i32, 0)`. `usize` became `i64`
throughout, `vec![vec![]; n]` and `vec![-1; n]` became `Vec.filled(n,
Vec.new())` and `Vec.filled(n, -1i32)`, `for e in &edges` and `for
&(v, w) in &g[u]` became `for e in ref edges` and `for (v, w) in ref
g[u]`, `&&` and `||` became `and` and `or`; and in the glue `&Vec<..>`
became `ref Vec[..]`, `|&x|` became `|x|` and `Solution::` became
`Solution.`.
