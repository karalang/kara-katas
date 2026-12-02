# 3157. Find the Level of Tree with Minimum Sum

Given the root of a binary tree `root` where each node has a value,
return the level of the tree that has the minimum sum of values among
all the levels (in case of a tie, return the lowest level). The root of
the tree is at level 1, and the level of any other node is its distance
from the root plus 1.

```
root = [50,6,2,30,80,7]         ->  2
root = [36,17,10,null,null,24]  ->  3
root = [5,null,5,null,5]        ->  1
```

**Constraints:** the number of nodes is between 1 and 10^5, and every
`Node.val` is between 1 and 10^9.

## Approaches

Each level's sum is all that matters, and a node's level is one more
than its parent's, so any walk that carries the depth down can sum the
levels; ties go to the level met first, so a later level takes the lead
only with a strictly smaller sum. A level of 10^5 values up to 10^9
needs an `i64` sum.

| file | mechanism |
|---|---|
| `levels.kara` ★ | level by level: each level's values summed while the next level's nodes are gathered into a fresh `Vec`. O(n) |
| `levels_dfs.kara` | a recursive walk adds each value to the running sum of its depth in a list that grows when a new depth is reached; the lightest entry, first of a tie, names the level. O(n) |
| `levels_stack.kara` | the same per-depth sums gathered from an explicit stack of `(node, depth)` pairs; the level is the `position` of the `min`. O(n) |
| `levels_queue.kara` | one `VecDeque` in breadth-first order with each node tagged by its level, a level closed and compared when the next tag appears, and the open one at the end. O(n) |
| `levels_solution.kara` | a Rust solution as LeetCode's Rust users write it: `Rc<RefCell<TreeNode>>`, a `VecDeque` drained a level at a time by its length, `node.borrow()` for the children, an `i64` sum against `i64::MAX`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and five
more (one node; a full tree whose deepest level is lightest; every
level tied; a chain rising by one a level; the root heaviest); then 2000
random trees of 1 to 300 nodes, a quarter grown deep and half with
values of 1 to 3, the levels summed and folded into a checksum; then
three trees of 10^5 nodes, the constraints' most, wide with values to
10^9 and to 10, and grown deep. `levels.py` mirrors the ★ arm, and its
output is byte-identical.

```
[2, 3, 1, 1, 3, 1, 1, 2]
2000 random trees: levels 14043, checksum 195315280
100000 nodes: levels [1, 43, 1]
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a tree is held as a list of nodes, each with its value
and the index of its parent; a node's level is found by climbing its
parents to the root, one level a step, every level's values are summed,
and the lowest-numbered level with the least sum is the answer. Each
case is built into `TreeNode`s for the arms from the same list. It draws
2000 random trees of 1 to 12 nodes, half with values of 1 to 20 and half
of 1 to 3, all before any arm answers.

| | property |
|---|---|
| P1 | the level is the literal reading's |
| P2 | the tree mirrored, every left child made right: the same level |
| P3 | every value tripled: the same level |
| P4 | a new root above, heavier than the whole tree: one level lower |
| P5 | every value made 1: the first level with the fewest nodes |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 trees, level sum 4111: checksum 447413066,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same trees, levels found by climbing parents,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last of tied levels kept | P1 423, P5 1434, P6 423 |
| M2 | ★: the levels counted from 2 | P1 2000, P5 2000, P6 2000 |
| M3 | dfs: the last of tied levels kept | P1 423, P5 1434, P6 423 |
| M4 | dfs: a right child summed on its parent's level | P1 1196, P2 1276, P5 1047, P6 1196 |
| M5 | stack: the heaviest level taken | P1 1764, P4 2000, P5 1444, P6 1764 |
| M6 | stack: a right child put two levels down | P1 1166, P2 1361, P5 861, P6 1166 |
| M7 | queue: the last level never compared | P1 560, P5 181, P6 560 |
| M8 | queue: the sum carried from one level into the next | P1 815, P4 2000, P6 815 |
| M9 | solution: the last of tied levels kept | P1 423, P5 1434, P6 423 |
| M10 | solution: the levels counted two at a time | P1 815, P4 2000, P6 815 |

## Benchmarks

The bench follows kata 1161's: four random trees of 10^5 nodes, the
constraints' most, with values up to 10^9, 1000, 10 and 2, are built
once, and each of 50 rounds hangs one more node on every tree and runs
the ★ arm on it, in all five languages (Rust over LeetCode's own
`Rc<RefCell<TreeNode>>`). Every implementation prints `50 rounds over 4
trees of 10^5 nodes: levels total 2200, checksum 927701590`.

BENCHTAB

## Verification

All five arms print the same output as `levels.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 17 fixes; a second run found nothing left. The three
`use` lines were dropped and `struct Solution {}` added;
`Option<Rc<RefCell<TreeNode>>>` became `Option[TreeNode]` (a `shared
struct` is already counted and mutable through every handle);
`VecDeque::new()` became `VecDeque.new()`; `i64::MAX` became `i64.MAX`;
`!q.is_empty()` became `not q.is_empty()`; the `let node =
node.borrow();` line was dropped and `node.val as i64` lost its cast;
and in the glue `Solution::` became `Solution.` and the `as i64` on the
result was dropped. The `root.unwrap()` and the `.clone()` on each child
were kept as written.
