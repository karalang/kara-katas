# 1932. Merge BSTs to Create Single BST

You are given `n` BST (binary search tree) root nodes for `n` separate
BSTs stored in an array `trees` (0-indexed). Each BST in `trees` has at
most 3 nodes, and no two roots have the same value. In one operation,
you can select two distinct indices `i` and `j` such that the value
stored at one of the leaves of `trees[i]` is equal to the root value of
`trees[j]`, replace the leaf node in `trees[i]` with `trees[j]`, and
remove `trees[j]` from `trees`. Return the root of the resulting BST if
it is possible to form a valid BST after performing `n - 1` operations,
or null if it is impossible to create a valid BST. A BST is a binary
tree where every node in a node's left subtree has a value strictly less
than the node's value, and every node in its right subtree a value
strictly greater. A leaf is a node that has no children.

```
trees = [[2,1],[3,2,5],[5,4]]  ->  [3,2,5,1,null,4]
trees = [[5,3,8],[3,2,6]]      ->  []
trees = [[5,4],[3]]            ->  []
```

**Constraints:** `n == trees.length`, `1 <= n <= 5 * 10^4`; each tree
has 1 to 3 nodes, and no node has grandchildren; no two roots have the
same value; every tree in the input is a valid BST; `1 <= TreeNode.val
<= 5 * 10^4`.

The arms are `fn can_merge(trees: Vec[TreeNode]) -> Option[TreeNode]`,
over LeetCode's node, a `shared struct TreeNode` with an `i32` value.
The harness writes each answer in LeetCode's level order, `[]` for none.

## Approaches

| file | mechanism |
|---|---|
| `can_merge.kara` ★ | the trees by their roots' values in a `Map`, the leaves' values in a `Set`, and the one root that is no leaf taken as the top; the tree grown down from it by a recursion, each leaf that is some tree's root taking that tree's children, each value strictly inside the bounds its ancestors set; and every tree must have been used. O(n) |
| `can_merge_inorder.kara` | every graft made first, by a stack from the top down; then every tree must have been used, and the values must rise strictly in order, walked by a second stack. O(n) |
| `can_merge_stack.kara` | the ★ walk with a stack of each node and its bounds in place of the recursion. O(n) |
| `can_merge_array.kara` | lists indexed by value, as the values run to `5 * 10^4`, in place of the map and the set; a tree taken from its slot with `take()`, and the trees used counted. O(n + 5 * 10^4) |
| `can_merge_solution.kara` | a Rust solution as LeetCode's Rust users write it (`Rc<RefCell<TreeNode>>`, a `HashMap` of roots and a `HashSet` of leaves, and a `build` helper on `Self` that grafts and checks bounds), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples
(`[3,2,5,1,null,4] [] []`); five edges, one lone node, one tree of
three, two trees that join on the right, two trees whose leaves are each
other's roots, and three trees of three that make a full tree of seven
(`[7] [2,1,3] [1,null,3,2] [] [5,3,8,2,4,6,9]`); the constraints' most,
the pieces of a search tree of 32767 values shaped as a full heap, 16383
trees, and of a random search tree of 45000 values from 1 to 50000,
29973 trees, each answer's level order folded to one number (`the most:
16383 trees to 528296802, 29973 trees to 192814144`); and 3000 random
cases, search trees of 1 to 8 values from 1 to 12 cut into pieces and
shuffled, and on three draws of six spoiled: a leaf given another value
that keeps its tree a search tree, a piece dropped, or a lone node added
(`3000 random cases: 588 with no merge, checksum 400604171`).
`can_merge.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, every order of the operations tried, agrees
with it on all 3000 random cases. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★ and stack arms check clean as first written; the
harness took two machine fixes, a `.clone()` handed to a borrowing
parameter dropped twice (W0300), and the in-order arm two, an `as i64`
on an `i32` that widens itself dropped twice (W0310). The array arm's
first version read `if let Some(t) = tree_at[v]` and then wrote
`tree_at[v] = None` inside it; check refuses moving the tree out of the
list with E0516, as it should, and the arm takes it with
`tree_at[v].take()`. The harness's first draw of 45000 different values
from 1 to 50000 took each value from one draw, which gives at most
32767, so it could never finish; each value now comes from two draws.
The Rust solution found a compiler bug: `karac check`, and so `karac
fix`, never returned on it. Its `trees.iter().flatten()` over the
`Vec<Option<...>>` is refused, rightly, as `flatten` needs items that
are iterators, but the refusal left the item typed as a projection on
the receiver, `ref Option[TreeNode].Item`, and `let node = t;` then
opened that receiver's rendering as if it were a type parameter, which
renamed it afresh each round, forever. That is B-2026-12-02-222, fixed
in the compiler. With it, the solution takes 94 fixes by `karac fix`'s
count, and its diff is: the `use` lines dropped and `struct Solution {}`
added; `Vec<Option<Rc<RefCell<TreeNode>>>>` and
`Option<Rc<RefCell<TreeNode>>>` to `Vec[Option[TreeNode]]` and
`Option[TreeNode]`, and `HashMap` and `HashSet` to `Map` and `Set` with
`new()` through `.`; each `.flatten()` to `.filter_map(|v| v.as_ref())`;
every `borrow()` dropped and `let mut n = node.borrow_mut()` to `let n =
node`; `if let Some(l) = &node.left` to `if let Some(l) = ref
node.left`; `Rc::clone(t)` to `t`; `roots.remove(&val)` and `&(v as
i32)` to the bare key; the helper's `&Rc<RefCell<TreeNode>>` and `&mut
HashMap<...>` parameters to `TreeNode` and `mut ref Map[...]`, and
`Self::build(&root, ..., &mut roots)` to `Solution.build(root, ..., mut
roots)`; `i64::MIN` and `i64::MAX` to `i64.MIN` and `i64.MAX`; and `!`,
`&&` and `||` to `not`, `and` and `or`. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each tree a list of nodes by place, and every order of the
operations tried, a leaf of one tree that has another tree's root value
replaced by a copy of that tree, which is removed, until one tree is
left; the level orders of those that are valid search trees gathered in
a `Set[String]`, which never holds more than one. It runs 2000 random
cases of 1 to 9 values from 1 to 12, cut and spoiled as the harness
does. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the trees in another order |
| P3 | each tree mirrored, its children swapped and each value `v` made `100 - v`, and the answer mirrored the same way |
| P4 | a merged tree's values rise strictly in order, and it holds every node but the `n - 1` roots joined onto leaves |
| P5 | one more lone tree of a value no tree has leaves no merge |
| P6 | the ★ arm's answer |

As first written, check gave its in-order walk one warning, an `as i64`
on an `i32` that widens itself, and `karac fix` drops it, 1 fix. All
60,000 checks pass on every arm: `2000 cases: checksum 977391958, 60000
checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`. Python, over the same cases,
gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Three
first edits survived as equivalent, and the table holds the second edit
tried in their place: the inorder arm's `starts.len() != 1` as `== 0`,
since with a second unnamed tree that tree is left unmerged and refused
anyway; and the leaf test narrowed to `node.left.is_none()` in the stack
arm, and `and` made `or` in the solution's, since a node with a child is
never one that names another tree's root: only the trees' roots have
children as given, and the start's own root is taken out of the map
before the walk.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a value equal to a bound let through | P1 3, P4 3, P6 12 |
| M2 | ★: the merged tree returned with trees left unmerged | P1 4, P4 4, P5 5, P6 16 |
| M3 | inorder: an equal neighbour in the in-order walk let through | P1 3, P4 3, P6 3 |
| M4 | inorder: a merged tree's left subtree taken from its right | P1 1114, P3 235, P4 114, P6 1114 |
| M5 | stack: a left child's upper bound left at its parent's | P1 8, P3 27, P4 8, P6 8 |
| M6 | stack: a right child's lower bound left at its parent's | P1 19, P3 27, P4 19, P6 19 |
| M7 | array: the root not counted among the trees used | P1 1596, P6 1596 |
| M8 | array: a value equal to the upper bound let through | P1 1, P3 3, P4 1, P6 1 |
| M9 | solution: a merged tree's right subtree taken from its left | P1 1114, P3 235, P4 121, P6 1114 |
| M10 | solution: a right child's lower bound left at its parent's | P1 19, P3 27, P4 19, P6 19 |

## Benchmarks

The bench draws ten sets of pieces of random search trees of 20000
values from 1 to 50000 once, and makes 100 calls of the ★ arm, each
building the trees of the set the checksum so far picks and merging
them, the merged tree walked in level order and folded into the
checksum. Each language uses its own nodes and maps: Rust LeetCode's
`Rc<RefCell<TreeNode>>` with `HashMap` and `HashSet`, C `malloc`'d nodes
freed after each call and open-addressing tables, Go its maps. Every
implementation prints `100 calls: checksum 15660777`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.55 s against Rust's 0.48 s (0.53 s with overflow checks
on), C's 0.25 s and Go's 0.77 s; Python takes 4.6 s.
