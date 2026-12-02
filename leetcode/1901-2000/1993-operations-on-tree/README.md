# 1993. Operations on Tree

You are given a tree with `n` nodes numbered from `0` to `n - 1` in the
form of a parent array `parent` where `parent[i]` is the parent of the
`i`th node. The root of the tree is node `0`, so `parent[0] = -1` since
it has no parent. You want to design a data structure that allows users
to lock, unlock, and upgrade nodes in the tree. The data structure
should support the following functions: **Lock:** locks the given node
for the given user and prevents other users from locking the same node.
You may only lock a node using this function if the node is unlocked.
**Unlock:** unlocks the given node for the given user. You may only
unlock a node using this function if it is currently locked by the same
user. **Upgrade:** locks the given node for the given user and unlocks
all of its descendants regardless of who locked it. You may only upgrade
a node if all 3 conditions are true: the node is unlocked, it has at
least one locked descendant (by any user), and it does not have any
locked ancestors. Implement the `LockingTree` class: `LockingTree(int[]
parent)` initializes the data structure with the parent array; `lock(int
num, int user)` returns `true` if it is possible for the user with id
`user` to lock the node `num`, or `false` otherwise, and if it is
possible, the node `num` will become locked by the user with id `user`;
`unlock(int num, int user)` returns `true` if it is possible for the
user with id `user` to unlock the node `num`, or `false` otherwise, and
if it is possible, the node `num` will become unlocked; `upgrade(int
num, int user)` returns `true` if it is possible for the user with id
`user` to upgrade the node `num`, or `false` otherwise, and if it is
possible, the node `num` will be upgraded.

```
["LockingTree", "lock", "unlock", "unlock", "lock", "upgrade", "lock"]
[[[-1, 0, 0, 1, 1, 2, 2]], [2, 2], [2, 3], [2, 2], [4, 5], [0, 1], [0, 0]]
  ->  [null, true, false, true, true, true, false]
```

**Constraints:** `n == parent.length`; `2 <= n <= 2000`; `0 <= parent[i]
<= n - 1` for `i != 0`; `parent[0] == -1`; `0 <= num <= n - 1`; `1 <=
user <= 10^4`; `parent` represents a valid tree; at most `2000` calls in
total will be made to `lock`, `unlock`, and `upgrade`.

The arms are a `struct` with `fn new(parent: Vec[i64])` and `fn lock`,
`fn unlock` and `fn upgrade`, each `(mut ref self, num: i64, user: i64)
-> bool`. The harness runs a list of calls on a new tree and prints each
answer as `t` or `f`. The example's last call names user 0, below the
constraints' least user, 1; the arms keep 0 for a node nobody holds, so
the harness makes that call by user 1, and its answer, false, is the
same, as node 0 is held after the upgrade.

## Approaches

| file | mechanism |
|---|---|
| `operations_on_tree.kara` ★ | each node's children listed from the parent array and each node's holder kept in a `Vec`, 0 for none; an upgrade walks the parents up for a locked ancestor, then the children down on a stack, freeing each locked descendant it meets, and locks the node only when it met one. O(1) a lock or unlock, O(n) an upgrade |
| `operations_on_tree_map.kara` | the locks held kept in a `Map` from node to user; an upgrade gathers the locked descendants by a recursive walk of the children first, and removes them only once the upgrade is known to go ahead. O(1) a lock or unlock, O(n) an upgrade |
| `operations_on_tree_ancestors.kara` | no list of children at all: one node is below another when the other is among its parents, so an upgrade asks of each locked node whether it is above the node, walking up from the node, and whether the node is above it, walking up from it. O(1) a lock or unlock, O(n h) an upgrade, `h` the tree's height |
| `operations_on_tree_shared.kara` | the tree as `shared struct Node`s, each holding its lock and its children, so that a parent's list and the tree's list hold the same node; an upgrade walks the nodes down from the one upgraded and frees each locked one through the handle the walk holds. O(1) a lock or unlock, O(n) an upgrade |
| `operations_on_tree_solution.kara` | a Rust solution as LeetCode's Rust users write it (children lists of `usize`, the locks in a `Vec<i32>`, an upgrade's descendants walked on a stack), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's example (`tftttf`); five
edges, one node, below the constraints' least of 2 and never upgradable,
an upgrade under a locked ancestor, an upgrade with nothing locked
below, an upgrade that frees two locks held by different users, who then
cannot unlock, and a lock one user cannot free for another (`ftft ttf
ftt tttfft tft`); the constraints' most, 2000 nodes and 2000 calls by
users 1 to 10, on a path, a star and a random tree, each string of
answers folded to one number with its count of trues (`the most:
678:336531937 711:490822995 731:413916445`); and 3000 random cases of 1
to 10 nodes and 1 to 20 calls by users 1 to 3, so that the same users
meet often (`3000 random cases: 9748 calls answered true, checksum
976281276`). `operations_on_tree.py` mirrors the ★ arm, and its output
is byte-identical; Python's literal reading, the locks as a map from
node to user and a node's descendants every node with it among its
ancestors, agrees with it on 1500 random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★ and ancestors arms and the harness check clean as
first written. The map arm's first version compared `self.locks.get(num)
!= Some(user)`, a reference into the map against a value; check refuses
it with E0208, and `karac fix` adds `.cloned()`, 1 fix. The shared arm's
first version declared neither field of `Node` `mut`; check refuses the
assignment `node.locked = user` with E0269, and `karac fix` declares
`mut locked`, 1 fix. Check did not refuse
`nodes[parent[i]].children.push(nodes[i])` on the field `children` it
left without `mut`, though design.md fixes a shared type's fields at
construction unless they are declared `mut`: that is row
B-2026-12-02-228 in the compiler's ledger, and the arm declares `mut
children` as the design asks. The Rust solution takes 34 fixes by `karac
fix`'s count, and its diff is: `Vec<i32>` and `Vec<Vec<usize>>` to
`Vec[i32]` and `Vec[Vec[i64]]`; `parent: Vec<i32>`, which the
constructor stores, to `own Vec[i32]`; `vec![vec![]; n]` and `vec![0;
n]` to `Vec.filled(n, Vec.new())` and `Vec.filled(n, 0)`, and
`vec![num]` to `[num]`; `&mut self` to `mut ref self`; `let num = num as
usize` to `num as i64`, and each `p as usize` index to `p`; `for &c in
&self.children[x]` to `for c in ref self.children[x]`, which goes on
writing `self.locked[c]` while it borrows `self.children`, as Rust
allows for two fields; `!found` to `not found`; and in the adapter,
`|&p|` to `|p|` and `LockingTree::new` to `LockingTree.new`. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms, a trait `Tree` with
one method that makes a call of either kind, implemented for each arm's
struct, and the statement read literally: the locks as a list of node
and user pairs, a node's ancestors its parents walked up and its
descendants every node with it among their ancestors, each condition of
an upgrade asked as written. It runs 2000 random cases of 1 to 8 nodes
and 1 to 16 calls by users 1 to 3. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the nodes other than 0 relabeled by a random shuffle, so that a parent may come after its child, give the same answers |
| P3 | the users renamed give the same answers |
| P4 | each call made twice answers as before, then false |
| P5 | a new leaf that no call names changes no answer |
| P6 | the ★ arm's answers |

As first written, check gave it two errors. One was `flat_map(|ok| [ok,
false])`, which Kāra asks to be an iterator, and `karac fix` adds
`.into_iter()`, 1 fix. The other was the generic `answers[T: Tree]`,
which mapped the calls through a closure, `ops.iter().map(|(kind, num,
user)| t.call(kind, num, user))`, on its own tree `t`: check refused the
closure's call of `t`'s `mut ref self` method with E0517, "reached
through a shared `ref`", a false positive, as the same closure on a
concrete struct, or the same call made outside a closure, checks clean.
That is row B-2026-12-02-231 in the compiler's ledger; `answers` makes
the calls in a `for` loop, as the harness's `run` does. All 60,000
checks pass on every arm: `2000 cases: checksum 112805178, 60000 checks
over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`. Python, over the same cases, gives
the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. An edit
to one arm changes what that arm answers, but not how its answers move
when the calls are relabeled, renamed, doubled or given an extra leaf,
so the edits are caught by P1 and P6 alone. The map arm's first edit was
written against the line as first written, before `karac fix` added
`.cloned()`, and found nothing to change; it was run again against the
fixed line.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the walk up stopped before the root, so a locked root is missed | P1 90, P6 360 |
| M2 | ★: each locked descendant left locked, the node itself cleared in its place | P1 247, P6 988 |
| M3 | map: a lock freed by any user, not only the one holding it | P1 617, P6 617 |
| M4 | map: the locked descendants left locked, the node removed in their place | P1 247, P6 247 |
| M5 | ancestors: the walk for a locked ancestor made from every locked node below instead | P1 500, P6 500 |
| M6 | ancestors: the root counted above every other node, wherever the walk starts | P1 144, P6 144 |
| M7 | shared: each ancestor asked about the node's own lock in place of its own | P1 119, P6 119 |
| M8 | shared: a lock refused only when the same user holds it | P1 892, P6 892 |
| M9 | solution: any locked node freed by anyone | P1 617, P6 617 |
| M10 | solution: only the node's children looked at, not theirs | P1 144, P6 144 |

## Benchmarks

The bench draws ten trees of 2000 nodes once, each node's parent one of
the three before it so that the trees run deep, each with 2000 random
calls by users 1 to 10, and makes 2000 runs, each a new tree of the ★
arm's on the tree the checksum so far picks, its calls made in turn and
their answers folded into the checksum. Each run builds its lists of
children: a `Vec[Vec[i64]]`, a `Vec<Vec<usize>>`, C arrays grown by
`realloc` and freed after it, Go slices and Python lists. Every
implementation prints `2000 runs: checksum 477437730`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.36 s against Rust's 0.34 s (0.42 s with overflow checks
on), C's 0.32 s and Go's 0.59 s; Python takes 4.3 s.
