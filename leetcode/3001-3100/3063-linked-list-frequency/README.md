# 3063. Linked List Frequency

Given the `head` of a linked list containing `k` **distinct** elements,
return *the head to a linked list of length* `k` *containing the
frequency of each **distinct** element in the given linked list in
**any order**.*

```
head = [1, 1, 2, 1, 2, 3]   ->  [3, 2, 1]
head = [1, 1, 2, 2, 2]      ->  [2, 3]
head = [6, 5, 4, 3, 2, 1]   ->  [1, 1, 1, 1, 1, 1]
```

**Constraints:** the number of nodes is in `[1, 10^5]`; `1 <= Node.val
<= 10^5`.

Each arm brings its own `ListNode` and builds the harness's list from
its values: four arms share a `shared struct ListNode` with `i64`
values, and the solution arm keeps LeetCode's own definition. The
harness reads each answer back and sorts it, since any order is
allowed.

## Approaches

| file | mechanism |
|---|---|
| `freq.kara` ★ | one walk counting each value in a `Map`, then a new list built from the counts in whatever order the map gives them. O(n) |
| `freq_sorted.kara` | the values read into a `Vec` and sorted, so the copies of each value sit together, and each run's length becomes a node. O(n log n) |
| `freq_ordered.kara` | the counts in a `SortedMap`, and the list built by a `fold` over its `values()` reversed, so it runs in the values' order. O(n log k) |
| `freq_inplace.kara` | the counts in a `Map`, then the input's own first k nodes rewritten to hold them and the list cut after the k-th, so no node is allocated. O(n) |
| `freq_solution.kara` | a Rust solution as LeetCode's Rust users write it: LeetCode's `Option<Box<ListNode>>` walked by reference, the counts in a `HashMap<i32, i32>`, the answer built by `into_values().fold(None, ..)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
nodes, LeetCode's most, all distinct, and 100000 nodes holding each
value v from 1 to 100 v times and the rest 1s (count, smallest and
largest of the first; count, smallest, second largest and largest of
the second); then the number of distinct values and a checksum over
5000 random lists of 1 to 200 nodes, values from 1 up to 3, 20 or
100000. `freq.py` mirrors the ★ arm and its output is byte-identical.

```
[1, 2, 3] [2, 3] [1, 1, 1, 1, 1, 1]
100000 1 1 100 2 100 94951
5000 random lists: 198033 distinct values, checksum 375598727
```

## Differential

`differential.kara` holds copies of the five arms, one shared
`ListNode` for the four that use it and the solution arm's own renamed
`BoxNode`, and the statement read literally: for every node whose value
no earlier node holds, the number of nodes holding that value, the
frequencies compared as a sorted list. It draws 2000 random lists of 1
to 12 nodes, values from 1 up to 2, 4 or 50, all before any arm
answers.

| | property |
|---|---|
| P1 | the frequencies are the literal reading's |
| P2 | the list reversed: the same frequencies |
| P3 | every value v made 100001 - v: the same frequencies |
| P4 | the list followed by a copy of itself: every frequency doubled |
| P5 | as many frequencies as distinct values, each at least 1, summing to the number of nodes |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, 7297 distinct values: checksum
523830380, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python count with `Counter` over the same lists
gives the same total and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M8 replaces a mutant that kept a node's old
value when it was larger: its failures depended on the map's walk order,
so the two backends counted them differently.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every count started at 1 | P1 2000, P4 2000, P5 2000, P6 2000 |
| M2 | ★: every count written as 1 | P1 1345, P4 2000, P5 1345, P6 1345 |
| M3 | sorted: a run carried on into larger values | P1 1757, P5 1757, P6 1757 |
| M4 | sorted: the values never sorted | P1 1074, P4 1757, P5 1074, P6 1074 |
| M5 | ordered: the largest value's count left out | P1 2000, P3 950, P5 2000, P6 2000 |
| M6 | ordered: a repeat leaves the count at 1 | P1 1345, P4 2000, P5 1345, P6 1345 |
| M7 | inplace: the list never cut | P1 1345, P2 1015, P3 1345, P4 2000, P5 1345, P6 1345 |
| M8 | inplace: each count written squared | P1 1345, P4 2000, P5 1345, P6 1345 |
| M9 | solution: each node counted twice | P1 2000, P5 2000, P6 2000 |
| M10 | solution: counts above 2 written as 2 | P1 913, P4 1345, P5 913, P6 913 |

## Benchmarks

The bench builds 10000 lists of 100 nodes, values from 1 up to 10, 100
or 100000, all first, then answers each 20 times by the ★ arm in all
five languages: a hash map of counts (an open-addressed table of 256
slots in C) and a new list of them. Each answer folds to the sum of its
counts' squares plus 1000 a node, which no order changes, so the five
maps' different orders give one checksum. The Kāra twin hands the
function a clone of each head, a reference count's bump, and the Rust
twin a reference. Every implementation prints `10000 lists of 100
nodes, 20 rounds: checksum 967793948`.

BENCHTAB

## Verification

All five arms print the same output as `freq.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `*counts.entry(v)
.or_insert(0) += 1`, a `for (_, count) in counts.iter()` building the
list head first, a `fold(None, |rest, count| ..)` over a `SortedMap`'s
`values().rev()`, and a walk that writes `node.val` and cuts
`node.next` on shared nodes.

The differential first compared an arm's answer with
`g.iter().map(..).collect()`. The check refused it (E0238): an `==`
does not fix what `collect` builds, and the message named the cure,
`Vec[i64].from_iter(..)`, which is what it now says. A helper written
`fn sorted(mut v: Vec[i64])` was refused too (E0002), with the advice
to write `v: own Vec[i64]` and `let mut v = v;`.

LeetCode's Rust template took 56 `karac fix` edits in one run, the
glue included: `Option<Box<ListNode>>` became `Option[ListNode]` and
`Box::new(..)` dropped away, `ListNode::new` became `ListNode.new`;
`use std::collections::HashMap` gave way to `struct Solution {}` for
the `impl`, and `HashMap<i32, i32>` became `Map[i32, i32]`; `let mut
cur = &head` and `cur = &node.next` became `ref head` and `ref
node.next`; `for &v in` lost its `&`, and the `&Vec<i64>` parameter
became `ref Vec[i64]`. The `#[derive(..)]`, `#[inline]`, the
`into_values().fold(None, ..)` with a struct-literal shorthand `{ val,
next }`, and `v as i32` passed as written.
