# 3319. K-th Largest Perfect Subtree Size in Binary Tree

You are given the `root` of a binary tree and an integer `k`. Return the
size of the `k`-th largest perfect binary subtree, or -1 if there is no
such subtree. A perfect binary tree is one where every parent has two
children and every leaf is at the same level.

```
root = [5,3,6,5,2,5,7,1,8,null,null,6,8], k = 2  ->  3
root = [1,2,3,4,5,6,7],                   k = 1  ->  7
root = [1,2,3,null,4],                    k = 3  ->  -1
```

**Constraints:** the tree has 1 to 2000 nodes, `1 <= Node.val <= 2000`,
`1 <= k <= 1024`.

## Approaches

| file | mechanism |
|---|---|
| `perfect.kara` ★ | after the children, a node heads a perfect subtree when both children do with the same height; each of height `h` has `2^h - 1` nodes, the sizes pushed onto a `Vec`, sorted falling, and the `k`-th read off. O(n log n) |
| `perfect_order.kara` | without recursion: the nodes listed breadth first with the places of their children, then walked from the end, so children come before parents, the heights in a table. O(n log n) |
| `perfect_counts.kara` | no sort: a tree of 2000 nodes has no perfect subtree taller than 10, so a count for each height, the heights carried as `Option[i64]` and matched in pairs with a guard, and from the tallest down the `k`-th found where the running count reaches `k`. O(n) |
| `perfect_heap.kara` | a subtree of height `h` is perfect exactly when it has `2^h - 1` nodes; each subtree's node count and height come back up as a tuple, the perfect sizes go into a `PriorityQueue.max_first()`, and `k` are popped. O(n log n) |
| `perfect_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `fn dfs` over `Rc<RefCell<TreeNode>>` pushing each perfect height, `sort_unstable_by` falling, and the `k`-th height turned into a size; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one node, a perfect tree of 15 asked for its fifth largest, and a
chain whose only perfect subtree is its leaf), on one line; then two
trees of 2000 nodes, the constraints' most, one with every child
present and one with each child at chance 9 in 10, each asked for `k` =
1, 2, 100 and 1024; then 2000 random trees of 1 to 200 nodes with `k`
from 1 to 40, folded into a sum and a checksum. `perfect.py` mirrors
the ★ arm, and its output is byte-identical.

```
[3, 7, -1, 1, 3, -1]
[1023, 511, 31, 1]; [31, 31, 7, 1]
2000 random trees: sum 5332, checksum 27996178
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every node, its whole subtree walked to see that
each node in it has no child or two and that every leaf lies at the
same depth; the sizes of the subtrees that pass, sorted falling, and
the `k`-th. It draws 2000 random trees of 1 to 60 nodes, each child
present with chance 70 to 99 in 100, and `k` from 1 to 20, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1, or `2^h - 1` for some `h >= 1` and no more than the nodes there are |
| P3 | `k` one larger: no larger an answer, and -1 after a -1 |
| P4 | the tree mirrored, every node's children swapped: the same answer |
| P5 | the tree hung as the only child of a new root: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 trees, sum 2958: checksum 152708093, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same trees, every subtree's leaf depths gathered, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: children of different heights accepted | P1 1327, P2 92, P4 494, P5 399, P6 1327 |
| M2 | ★: a height h counted as 2^h nodes | P1 1398, P2 1398, P6 1398 |
| M3 | order: a left child shorter than the right accepted | P1 143, P4 344, P6 143 |
| M4 | order: the sizes sorted rising | P1 842, P3 82, P6 842 |
| M5 | counts: each perfect subtree counted one height short | P1 1398, P6 1398 |
| M6 | counts: the k-th taken where the running count passes k | P1 215, P6 215 |
| M7 | heap: a subtree one node short of perfect taken too | P1 575, P2 316, P5 6, P6 575 |
| M8 | heap: one size too many popped | P1 215, P6 215 |
| M9 | solution: two children that are both not perfect taken as perfect | P1 64, P2 45, P5 19, P6 64 |
| M10 | solution: the heights left in the order found | P1 746, P3 469, P4 492, P6 746 |

## Benchmarks

The bench runs the ★ arm on 1500 random trees of 2000 nodes, the
constraints' most, each child present with chance 90 to 99 in 100, each
asked for one `k` from 1 to 1024, all drawn before any is answered, in
all five languages. Every implementation prints `1500 trees of 2000
nodes: sum 7634, checksum 489569154`. The Rust bench uses LeetCode's
own `Rc<RefCell<TreeNode>>`, C `malloc`ed nodes, and Go nodes on its
collected heap.

BENCHTAB

## Verification

All five arms print the same output as `perfect.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and heap arms checked clean as written: a recursive function over
`ref Option[TreeNode]` matching `None` and `Some(n)`, `(1 << (left +
1)) - 1`, a function returning a tuple destructured with `let (a, b) =
..`, `PriorityQueue.max_first()` and `pop().unwrap_or(-1)`. The other
two drew one diagnostic each; `let Some(n) = node else { .. }`, a
`match` on a pair of `Option`s with a guard and `(1..12).rev()` passed.
In the order arm `karac fix` turned `.copied()` on an iterator of
references into `.cloned()` (E0236). In the counts arm the call
`tally(root, mut counts);`, whose `Option` result is not needed, drew a
`must_use` warning with no machine fix, and became `let _ = tally(root,
mut counts);` by hand; that is noted for review. The heap arm was first
written with `PriorityQueue.new()`, which pops the smallest first; the
harness caught that, and it became `max_first()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 40 fixes; a second run found nothing left. The nested `fn dfs`
was lifted to the top level; the two `use`s gave way to `struct
Solution {}`; `Option<Rc<RefCell<TreeNode>>>` became
`Option[TreeNode]`; `let node = node.borrow();` was dropped; `&` and
`&mut` before the arguments became nothing and `mut`; `vec![]` became
`Vec.new()`; `k as usize` became `k as i64`; `sort_unstable_by` became
`sort_by`; `||` became `or`; and in the glue `Solution::` became
`Solution.` and the closing `as i64` was dropped.
