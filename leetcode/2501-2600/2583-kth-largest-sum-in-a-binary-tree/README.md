# 2583. Kth Largest Sum in a Binary Tree

You are given the `root` of a binary tree and a positive integer `k`.
The level sum in the tree is the sum of the values of the nodes that are
on the same level. Return the `k`-th largest level sum in the tree (not
necessarily distinct). If there are fewer than `k` levels in the tree,
return `-1`. Two nodes are on the same level if they have the same
distance from the root.

```
root = [5,8,9,2,1,3,7,4,6], k = 2  ->  13
root = [1,2,null,3], k = 1         ->  3
```

**Constraints:** the tree has `n` nodes, `2 <= n <= 10^5`;
`1 <= Node.val <= 10^6`; `1 <= k <= n`.

## Approaches

| file | mechanism |
|---|---|
| `sums.kara` ★ | the tree walked level by level, each level a `Vec` of nodes whose values are summed while the next level is gathered from their children; the sums sorted from largest with `sort_by`, and the k-th taken, or -1 when there are fewer than k levels. O(n + h log h) |
| `sums_heap.kara` | breadth-first from a `VecDeque`, each level the queue's length when it starts, and the level sums pushed into a min-first `PriorityQueue` cut back to k entries, so its least entry ends as the k-th largest. O(n + h log k) |
| `sums_naive.kara` | every level summed by its own walk of the whole tree, until a depth holds no node; then the largest sum taken out k - 1 times and the largest left returned. O(n h + k h) |
| `sums_rec.kara` | recursion: one depth-first walk adds each node's value into the sum for its depth, opening a depth when it first goes that deep; the sums sorted and read k from the top. As deep as the tree |
| `sums_iter.kara` | iterators: each level `map`ped to its values and `sum`med, the next level `flat_map`ped from the children with the empty ones dropped by `filter_map`, and the k-th from the top taken with `rev().nth(k - 1).unwrap_or(-1)`. O(n + h log h) |
| `sums_solution.kara` | LeetCode's Rust template: `Option<Rc<RefCell<TreeNode>>>` and an `i32` k in, `i64` out; a `VecDeque` walked level by level through `borrow()`, the children `clone`d into it, and the sums sorted with `sort_unstable_by`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

The harness builds the trees from LeetCode's level-order form with
`TreeNode` as a `shared struct` holding an `i32` value. Every arm prints
the same 10 lines: LeetCode's two examples and five more, then 2000
random trees of 1 to 60 nodes with values to 100 and k from 1 to 8, and
20 of 1 to 2000 nodes with values to 10^6 and k from 1 to 30, each set
as a total of the answers and a checksum, and a chain of 1000 left
children asked for every 50th k from 1 to 1001. The chain stops at 1000
nodes and every 50th k, short of the constraint's 10^5, so that the
naive arm's walk per level finishes under the MIR interpreter (the full
2000-node chain at every k would take hours). `sums.py` mirrors the ★
arm and its output is byte-identical. The mirror was checked against
level sums gathered from each node's depth, on 3000 random trees of 1
to 15 nodes with values to 9, and the two agreed on all of them.

## Check and fix

`check` flagged three of the Kāra arms as first written, and `karac
fix` carried each in one call. In the ★, heap and rec arms it is the
`node.val as i64` added into an `i64` sum: W0310 says the `i32` widens
by itself there, and the fix drops the cast (1 edit each). The iter arm
wrote `flat_map(|n| [n.left, n.right]).flatten()`: `flat_map` wants
its closure to give an `Iterator`, and an array is a collection, so
E0200 names `.into_iter()`; the fix adds it and writes the `flatten()`
of the `Option`s as `filter_map(|v| v)` (2 edits). The naive arm was
clean. A second call finds nothing on any of them.

The template wrote three `use` lines, `Option<Rc<RefCell<TreeNode>>>`,
`Vec<i64>`, `Vec::new`, `VecDeque::new`, `!q.is_empty()`, `0i64`,
`let node = node.borrow();`, `as i64` and `as usize` casts,
`sort_unstable_by`, `struct Solution;` and a `Solution::` call. `check`
reports 10 errors and `karac fix` carries the arm in one call,
reporting 23 edits: the `use` lines go; `Rc<RefCell<TreeNode>>`
becomes the `TreeNode` handle and the `borrow()` line goes with it;
the generic brackets and `::` paths take Kāra's spelling; `!` becomes
`not`; `0i64` and the widening casts go, and `k as usize - 1` becomes
`k as i64 - 1`; `sort_unstable_by` becomes `sort_by`; and the struct
gets its braces. The `node.left.clone()` calls stand. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every node listed with its level by a walk down from the
root, each level's sum taken over the nodes listed at it, and the k-th
largest the sum with fewer than k sums above it and at least k at or
above it, or -1 when there are fewer than k levels. It checks 400
random trees of 1 to 12 nodes with values to 9, so that equal sums are
common, and k from 1 to 6, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the tree mirrored, left and right swapped at every node: the same answer |
| P3 | k + 1: no larger answer |
| P4 | every value doubled: twice the answer, or -1 again |
| P5 | a root of 1000 put on above the tree, the old root its left child: the answer for k + 1 is the old answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 trees, total 2087: checksum 410484759,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: exactly k levels taken as too few | P1 60, P6 60 |
| M4 | ★: each level sum starting at 1 | P1 278, P4 278, P6 278 |
| M6 | ★: the deepest level never summed | P1 135, P6 135 |
| M7 | heap: the heap cut back to k + 1 | P1 181, P6 181 |
| M10 | heap: k - 1 levels taken as enough | P1 54, P6 54 |
| M11 | heap: a left child put at the front of the queue | P1 117, P2 147, P6 117 |
| M12 | naive: depth 1 read as the root | P1 91, P5 205, P6 91 |
| M14 | naive: one largest sum fewer taken out | P1 179, P5 63, P6 179 |
| M15 | naive: the smallest sum taken out | P1 203, P5 278, P6 203 |
| M17 | rec: a right child summed at its parent's level | P1 230, P2 213, P6 230 |
| M18 | rec: each value replacing the level sum | P1 178, P2 125, P6 178 |
| M19 | rec: the sums not sorted | P1 184, P3 83, P5 263, P6 184 |
| M22 | iter: one place too far from the top | P1 241, P6 241 |
| M23 | iter: the k-th smallest taken | P1 227, P3 182, P5 242, P6 227 |
| M24 | iter: the left child taken for both | P1 245, P2 176, P5 160, P6 245 |
| M28 | solution: each level's largest value taken for its sum | P1 144, P6 144 |
| M29 | solution: the right children never queued | P1 240, P2 164, P6 240 |

P1 and P6 kill all seventeen, P5 six, P2 five, P3 two and P4 one. P2
sees only edits that treat the two sides differently, P3 only an order
that is not the largest first, and P4 only a sum that is offset rather
than scaled.

Thirty of the first edits were killed. One was replaced: the heap arm's one
node of each level carried into the next (`1..queue.len()`) never
empties a queue that holds a single node, so it ran until the timeout.
It gave way to M9, each level sum starting at its width, which fails
exactly as M4. None crashed or failed differently under the two
backends.

Fourteen are not kept, and none survives. Nine fail exactly as a kept
edit: the right children never gathered in the ★ arm and the right
side's sum dropped in the naive arm (M1, M16, as M29); the sums sorted
from smallest in the ★ and template arms and the k-th smallest taken in
the rec arm (M2, M27, M21, as M23); the ★ arm's largest sum always
taken (M5, as M15); the heap arm's sum starting at its width (M9, as
M4); the rec arm's exactly k levels taken as too few (M20, as M3); and
the iter arm's sums not sorted (M25, as M19). Five fail alike in pairs
or alone, none as a kept edit: the heap never cut back and the
template's one node a level (M8, M31); too few levels giving 0 in the
iter and template arms (M26, M30); and the naive arm's level ended
where the left side ends (M13).

## Verification

Every arm prints the same output as `sums.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 1.1 s, except the iter arm at 4.2 s and the
naive arm at 41 s, and the differential 1.3 s; under `karac
__mir-llvm-asan` (compile included) the arms take 0.6 to 0.9 s, except
the naive arm at 4.0 s, and the differential 0.8 s.

## Benchmarks

The bench builds 4 trees of 100000 nodes with values to 10^6 once from
its own generator, each node after the first hung below a random
earlier one by a random walk down to a free side, then makes 40 passes.
Each pass sets one node of every tree (picked by the generator) to a
new value, then asks every tree for a k from 1 to 20, starting at an
offset the checksum so far picks, and folds each answer plus the pass
into the checksum. The bench uses the ★ arm in all five languages over
each language's usual tree: a `shared struct` in Kāra,
`Rc<RefCell<TreeNode>>` in Rust, `*TreeNode` in Go, a node pointer in
C and an object in Python, each level a fresh list of nodes, the sums
sorted from largest (C with `qsort`, Go with `sort.Slice`). Every
implementation prints `40 passes over 4 trees of 100000 nodes: checksum
150530889`.

BENCHTAB
