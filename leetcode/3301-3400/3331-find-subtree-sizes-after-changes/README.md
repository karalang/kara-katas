# 3331. Find Subtree Sizes After Changes

A tree of `n` nodes is rooted at 0 and given by `parent`, with
`parent[0] = -1`, and node `i` carries the letter `s[i]`. All at once,
every node `x` from 1 to `n - 1` that has an ancestor with its own
letter is moved under the closest such ancestor. Return the size of
each node's subtree in the tree that results.

```
parent = [-1,0,0,1,1,1], s = "abaabc"  ->  [6,3,1,1,1,1]
parent = [-1,0,4,0,1],   s = "abbba"   ->  [5,2,1,1,1]
```

**Constraints:** `1 <= n <= 10^5`, `parent` is a valid tree rooted at
0, `s` is lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `subtree.kara` ★ | one recursive walk keeps, for each letter, the stack of ancestors that carry it, in a `struct` passed down as `mut ref`; a node's new parent is the top of its letter's stack, or its old parent. A second walk over the new tree adds up the sizes. O(n) |
| `subtree_climb.kara` | for each node, a climb up the old parents until one carries its letter; the nodes listed by a queue from the root, and the sizes handed to the new parents from the last listed back. O(n d), d the longest climb |
| `subtree_table.kara` | a table, filled from the root down by a queue, of the nearest ancestor with each letter: a `Vec[Array[i64, 26]]` whose rows are copied from parent to child; sizes by a walk with an explicit stack. O(26 n) |
| `subtree_last.kara` | one walk with an explicit stack of an `enum Step { Enter(i64), Leave(i64, i64) }`, keeping only the last ancestor per letter: entering saves the old entry and writes the node, leaving puts it back; the sizes come up the new parents in the order the walk left the nodes. O(n) |
| `subtree_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `fn dfs` with a `[i32; 26]` of the last ancestor per letter, saved and put back around the children, and a nested `fn sz` with `ans[u] += sz(v, g, ans)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and two more
(one node, and a path of one letter, which stays as it is), one per
line; then trees of 100000 nodes, the constraints' most (a path of the
26 letters in turn, which becomes one path per letter, all from the
root; a path of `a`s under a `b` root, which stays as it is; and a
random tree of three letters), each folded to a sum and a checksum;
then 2000 random trees of 1 to 60 nodes, each node's parent drawn from
the nodes before it, from the first 1 to 4 letters. `subtree.py`
mirrors the ★ arm, and its output is byte-identical.

```
[6, 3, 1, 1, 1, 1]
[5, 2, 1, 1, 1]
[1]
[4, 3, 2, 1]
sum 193607650, checksum 90351718
sum 5000050000, checksum 512016063
sum 598911, checksum 576558767
2000 random trees: sum 218390, checksum 573287730
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each node but the root, its ancestors climbed one
by one for the closest with the same letter, all the new parents
decided before any is changed; then each node's size is the number of
nodes whose climb up the new parents reaches it. It draws 2000 random
trees of 1 to 30 nodes, from the first 1 to 4 letters, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | one size per node, the root's `n`, and each at least 1 |
| P3 | every letter made an `a`: the sizes of the tree as given |
| P4 | the letters renamed, a to c, b to d, c to a, d to b: the same sizes |
| P5 | a new root with a `z` put above node 0, every other number one higher: `n + 1` for it, then the same sizes |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 trees, sum 93810: checksum 494910961, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same trees, the same climbs, gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the farthest ancestor with the letter taken, not the nearest | P1 1541, P3 1811, P6 1541 |
| M2 | ★: a node left on its letter's stack after its subtree | P1 1759, P3 1805, P6 1759 |
| M3 | climb: the climb started at the node itself | P1 1927, P2 1927, P3 1927, P5 2000, P6 1927 |
| M4 | climb: the sizes added from the root down | P1 1787, P2 1787, P3 1811, P5 1927, P6 1787 |
| M5 | table: a node's row not copied from its parent's | P1 1178, P6 1178 |
| M6 | table: a node with no ancestor of its letter hung from the root | P1 1170, P5 1427, P6 1170 |
| M7 | last: the entry saved after the node is written over it | P1 1759, P2 1759, P3 1805, P5 1759, P6 1759 |
| M8 | last: each node giving one to its new parent, not its size | P1 1787, P2 1787, P3 1811, P5 1927, P6 1787 |
| M9 | solution: never moved under the root | P1 954, P5 954, P6 954 |
| M10 | solution: a letter's entry cleared, not put back, after a subtree | P1 970, P6 970 |

## Benchmarks

The bench runs the ★ arm on 22 trees of 100000 nodes, the constraints'
most, all drawn before any is answered, in all five languages: by turns
each node's parent drawn from all the nodes before it, or from the three
just before it, so the tree is deep, with letters from the first 1 to
26. Every implementation prints `22 trees of 100000 nodes: sum
3776187413, checksum 91773348`. Each walks recursively, as the ★ arm
does; Python raises its recursion limit and runs in a thread with a
512 MiB stack.

BENCHTAB

## Verification

All five arms print the same output as `subtree.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and climb arms checked clean as written: `let stack = ref
c.stacks[letter];` read and then the same field pushed through `mut
ref`, `letters[x] - b'a'` as an index, a queue as a `Vec` with a head
index, and `order.iter().rev()`. The other two each took one machine
fix. In the table arm, Rust's array type `Vec[[i64; 26]]` drew E0001,
and `karac fix` made it `Vec[Array[i64, 26]]`; the value `[-1; 26]` and
the row copy `nearest[y] = nearest[x]` passed. In the last arm,
`[Step.Enter(0)].to_vec()` drew E0232, since the literal is already a
`Vec` and its elements have no `clone`, and `karac fix` dropped the
`.to_vec()`. `while let Some(step) = steps.pop()` with a `match` on
`Step.Enter(x)` and `Step.Leave(x, saved)` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 63 fixes; a second run found nothing left. The nested `fn dfs`
and `fn sz` were lifted to the top level, their `usize` parameters
`i64`, `&Vec` and `&[u8]` parameters `ref Vec` and `Slice[u8]`, and
`&mut [i32; 26]` and `&mut Vec<i32>` ones `mut ref Array[i32, 26]` and
`mut ref Vec[i32]`; `struct Solution {}` was added; `vec![vec![]; n]`
and `vec![1; n]` became `Vec.filled(..)`; `(s[u] - b'a') as usize`
became `as i64`; `as usize` on the indexes was dropped; `for &v in
&g[u]` became `for v in ref g[u]`; `&&` became `and`; `as_bytes()`
became `bytes()`; and in the glue `&Vec<i64>` and `&String` became
`ref`, `|&p|` lost its `&`, `Solution::` became `Solution.` and
`s.clone()` was dropped. `let mut last = [-1i32; 26];`, `ans[u] +=
sz(v, g, mut ans)`, and the glue's `.into_iter().map(|x| x as i64)`
passed as written.
