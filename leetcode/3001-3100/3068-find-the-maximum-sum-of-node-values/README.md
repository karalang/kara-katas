# 3068. Find the Maximum Sum of Node Values

There exists an **undirected** tree with `n` nodes numbered `0` to `n -
1`. You are given a **0-indexed** 2D integer array `edges` of length `n
- 1`, where `edges[i] = [ui, vi]` indicates that there is an edge
between nodes `ui` and `vi` in the tree. You are also given a
**positive** integer `k`, and a **0-indexed** array of **non-negative**
integers `nums` of length `n`, where `nums[i]` represents the
**value** of the node numbered `i`.

Alice wants the sum of values of tree nodes to be **maximum**, for
which Alice can perform the following operation **any** number of
times (**including zero**) on the tree:

- Choose any edge `[u, v]` connecting the nodes `u` and `v`, and update
  their values as follows: `nums[u] = nums[u] XOR k` and `nums[v] =
  nums[v] XOR k`.

Return *the **maximum** possible **sum** of the **values** Alice can
achieve by performing the operation **any** number of times*.

```
nums = [1, 2, 1], k = 3, edges = [[0,1],[0,2]]                  ->  6
nums = [2, 3], k = 7, edges = [[0,1]]                           ->  9
nums = [7, 7, 7, 7, 7, 7], k = 3, edges = [[0,1],[0,2],[0,3],[0,4],[0,5]]  ->  42
```

**Constraints:** `2 <= n == nums.length <= 2 * 10^4`; `1 <= k <=
10^9`; `0 <= nums[i] <= 10^9`; `edges.length == n - 1`; the edges
form a valid tree.

The harness also asks trees of one node, which no operation can
change.

## Approaches

Applying the operation along every edge of a path XORs only the path's
two ends, so any even number of nodes can be XORed with k and no odd
number can; four of the arms never read the edges.

| file | mechanism |
|---|---|
| `xor.kara` ★ | each node's gain (v ^ k) - v; every positive gain taken, and if that is an odd number of nodes, the gain smallest in size given up, a taken one dropped or a refused one added. O(n) |
| `xor_parity.kara` | parity DP: the best sum so far with an even and with an odd number of nodes XORed, the answer the even one. O(n) |
| `xor_sorted.kara` | the gains sorted largest first and added two at a time while a pair adds something, through `chunks(2)`. O(n log n) |
| `xor_tree.kara` | a tree DP over the edges themselves: rooted at 0 by a breadth-first order, read leaves first, each node's best subtree sum with its parent edge used or not. O(n) |
| `xor_solution.kara` | a Rust solution as LeetCode's Rust users write it: the parity DP as a pair `(f0, f1)` started at `(0, i64::MIN)`, each value widened to `i64`, the edges ignored, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 20000
nodes, LeetCode's most, values up to 10^9 and k = 10^9, once in a path
and once in a random tree, the same answer twice; then the total and a
checksum over 5000 random trees of 1 to 60 nodes, each joined to an
earlier one, values from 0 up to 7, 1000 or 10^9 and k from 1 to that
top. `xor.py` mirrors the ★ arm and its output is byte-identical.

```
6 9 42
16046569074126 16046569074126
5000 random trees: sum 34657236724499, checksum 329729760
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of edges, each used at most once since a
second use undoes the first, applied to the values, and the best sum
kept. It draws 2000 random trees of 1 to 8 nodes, each joined to an
earlier one, values from 0 up to 7, 29 or 999 and k from 1 to that top,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every node v renamed n - 1 - v, its value moved with it: the same answer |
| P3 | the edges rewired into the path 0 - 1 - ... - n-1: the same answer |
| P4 | at least the plain sum, at most the sum of max(v, v ^ k) |
| P5 | with an even number of nodes, every value XORed with k first: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, sum 1926257: checksum 905685458,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over every edge set of the same trees gives the
same total and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an odd count never put right | P1 1016, P6 1016 |
| M2 | ★: the least gain given up, not the least in size | P1 854, P4 854, P5 267, P6 854 |
| M3 | parity: the odd case accepted at the end | P1 1016, P6 1016 |
| M4 | parity: the odd case open from the start | P1 1016, P6 1016 |
| M5 | sorted: the gains sorted smallest first | P1 529, P6 529 |
| M6 | sorted: only the larger gain of each pair added | P1 1405, P5 856, P6 1405 |
| M7 | tree: the parent edge's use ignored | P1 1345, P2 980, P3 942, P5 966, P6 1345 |
| M8 | tree: a child's two cases swapped | P1 1034, P4 69, P6 1034 |
| M9 | solution: the odd case open from the start | P1 1016, P6 1016 |
| M10 | solution: the odd case returned | P1 2000, P4 243, P6 2000 |

## Benchmarks

The bench builds 100 trees of 20000 nodes, LeetCode's most, values up
to 10^9, all first, then answers each 10 times with a different k by
the ★ arm in all five languages, every answer folded into the
checksum. The edges are built and handed over in every language and
never read. Every implementation prints `100 trees of 20000 nodes, 10
rounds: checksum 913243355`.

BENCHTAB

## Verification

All five arms print the same output as `xor.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `i64.MAX` and
`i64.MIN` as starting points, `gain.abs()`, `sort_by(|a, b|
b.cmp(a))`, `chunks(2)` with the `.into_iter()` its `Vec` of chunks
needs, a `Vec[(i64, i64)]` filled with `Vec.filled(n, (0, 0))` and read
back by `let (plain, used) = best[*u];`, and `best[0].0`. An `edges`
parameter that three of them never read drew no warning.

LeetCode's Rust template took 25 `karac fix` edits in one run, the glue
included: `struct Solution {}` came for the `impl`; `let (mut f0, mut
f1) = (0i64, i64::MIN)` became `let mut (f0, f1) = (0, i64.MIN)`, the
redundant suffix dropped; `x ^ k as i64` became `x ^ k`, the
widening implicit; `Vec<..>` became `Vec[..]`, `&Vec<..>` became `ref
Vec[..]`, `|&x|` became `|x|` and `Solution::` became `Solution.`.
The `for x in nums` over the owned `Vec[i32]` and the shadowing `let x
= x as i64` passed as written.
