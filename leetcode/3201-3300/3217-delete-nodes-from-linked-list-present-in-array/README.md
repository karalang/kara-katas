# 3217. Delete Nodes From Linked List Present in Array

You are given an array of integers `nums` and the `head` of a linked
list. Return the `head` of the modified linked list after **removing**
all nodes from the linked list that have a value that exists in `nums`.

```
nums = [1, 2, 3],  head = [1, 2, 3, 4, 5]     ->  [4, 5]
nums = [1],        head = [1, 2, 1, 2, 1, 2]  ->  [2, 2, 2]
nums = [5],        head = [1, 2, 3, 4]        ->  [1, 2, 3, 4]
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`,
all `nums[i]` are unique, the list has `1` to `10^5` nodes, `1 <=
Node.val <= 10^5`, and at least one node does not have a value in
`nums`.

## Approaches

A node goes when its value is in `nums`, so the arms need a fast
membership test and a way to unlink. They differ in both, and in
whether they unlink at all. The four arms of my own use a `shared
struct ListNode` with `mut` fields, as the linked-list katas here do;
each arm carries its own `build` and `values_of`, which the harness
uses to make the list and read it back.

| file | mechanism |
|---|---|
| `list.kara` ★ | the values in a `Set`, and a dummy node in front of the head so the head is spliced out like any other; a trailing node's `next` is moved past each deleted node. O(n + m) |
| `list_rebuild.kara` | the kept values read off the list into a `Vec` by `filter` against a `Set`, and a fresh list built from them back to front. O(n + m) |
| `list_table.kara` | the values marked in a `Vec[bool]` of 10^5 + 1, the head first moved past any deleted run, then each kept node's `next` moved past the deleted nodes after it. O(n + m + 10^5) |
| `list_relink.kara` | the kept nodes themselves gathered into a `Vec` of handles, then each linked to the one after it and the last to nothing; no node is made or copied. O(n + m) |
| `list_solution.kara` | a Rust solution as LeetCode's Rust users write it: LeetCode's `Option<Box<ListNode>>`, a `HashSet<i32>` collected from `nums.into_iter()`, a boxed dummy, and `while let Some(next) = cur.next.take()` either dropping the node or putting it back and stepping with `cur = cur.next.as_mut().unwrap()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's three examples and two
more (the head deleted along with a run after it, and the last node
alone kept); 10^5 nodes and up to 10^5 values to delete, the
constraints' most (1 to 10^5 with every even value deleted, and every
node but the last deleted), each as how many nodes are kept, their sum,
and for the second its only value; then 3000 random lists of 1 to 50
nodes valued 1 to 2, 10 or 30000 with 1 to 20 distinct values to
delete, never the head's, folded into a checksum. `list.py` mirrors the
★ arm, and its output is byte-identical.

```
[4, 5] [2, 2, 2] [1, 2, 3, 4]
[3, 4] [9]
[50000, 2500000000, 1, 100000]
3000 random lists: kept sum 51445, checksum 543076017
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each node's value looked for in `nums` by walking it,
and the node kept when it is not there. It draws 2000 random lists of 1
to 12 nodes valued 1 up to 2, 5 or 30, with 1 to 6 distinct values to
delete, all before any arm answers. The four arms of my own share one
`ListNode`; the solution arm's is renamed `BoxNode` in the copy.

| | property |
|---|---|
| P1 | the kept values are the literal reading's |
| P2 | `nums` reversed: the same values |
| P3 | a value no node holds added to `nums`: the same values |
| P4 | `nums` split in two and applied one half after the other: the same values |
| P5 | the list followed by a copy of itself: the kept values twice |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, kept sum 6671: checksum 182855348,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same lists gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the kept nodes spliced out, the deleted kept | P1 2000, P4 1536, P6 2000 |
| M2 | ★: the trailing node moved onto a deleted one | P1 970, P4 548, P5 423, P6 970 |
| M3 | rebuild: only the deleted values kept | P1 2000, P4 1536, P6 2000 |
| M4 | rebuild: the fresh list built front to back | P1 909, P4 909, P6 909 |
| M5 | table: the head never checked | P1 998, P5 998, P6 998 |
| M6 | table: one deleted node skipped per kept node | P1 359, P4 402, P5 219, P6 359 |
| M7 | relink: only the deleted nodes gathered | P1 2000, P4 1536, P6 2000 |
| M8 | relink: the last kept node keeps its old next | P1 378, P4 296, P5 378, P6 378 |
| M9 | solution: the kept values taken out | P1 2000, P4 1536, P6 2000 |
| M10 | solution: the first value of nums never passed on | P1 1184, P2 1121, P4 920, P6 1184 |

## Benchmarks

The bench runs the ★ arm on 100000 nodes, the constraints' most, valued
1 to 30000, with 20000 values to delete drawn from the same range; each
round builds the list afresh, deletes from it and reads it back, 120
rounds, in all five languages. The Rust twin uses LeetCode's
`Option<Box<ListNode>>` and a `HashSet`, the C twin `malloc`ed nodes
and an open-addressed hash set, the Go twin pointers and a `map`.
Every implementation prints `100000 nodes, 20000 values to delete, 120
rounds: kept sum 5997840, checksum 473428376`.

BENCHTAB

## Verification

All five arms print the same output as `list.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean once one slip was put right: I
wrote Rust's `nums.iter().copied()`, which is E0236 with the advice
that Kāra's iterators copy out with `.cloned()`, and wrote that. The
rest passed as written: `while let Some(node) = prev.next` over shared
nodes with `prev.next = node.next` and `prev = node`, a `Vec` of node
handles relinked with `kept[i].next = Some(kept[i + 1])`, and
`kept.first().cloned()` for the head.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 63 fixes; a second run found nothing left. Every
`Option<Box<ListNode>>` became `Option[ListNode]` and every
`Box::new(..)` was dropped; `use std::collections::HashSet;` gave way
to `struct Solution {}` and `HashSet<i32>` became `Set[i32]`; the
parameters `nums: Vec<i32>` and `head`, which the body consumes, became
`own`; `&mut dummy` became `mut ref dummy` and the harness's `&head`
and `&node.next` became `ref head` and `ref node.next`;
`set.contains(&next.val)` lost its `&`; `ListNode::new` and
`Vec::new()` became `ListNode.new` and `Vec.new()`; and `for &v`,
`|&x|`, `&Vec<i64>` and `Solution::` took their Kāra forms. The
`#[derive(PartialEq, Eq, Clone, Debug)]` and `#[inline]` of LeetCode's
`ListNode`, `cur.next.take()` and `cur.next.as_mut().unwrap()` passed
as written.
