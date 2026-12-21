# 1430. Check If a String Is a Valid Sequence from Root to Leaves Path in a Binary Tree

Given a binary tree and an array `arr`, return true if `arr` equals
the sequence of node values along some root-to-leaf path, in order.
A sequence that stops at an internal node, or runs past a leaf, is
not valid.

```
tree [0,1,0,0,1,0,null,null,1,0,0], arr = [0,1,0,1]  ->  true
tree [0,1,0,0,1,0,null,null,1,0,0], arr = [0,0,1]    ->  false
tree [0,1,0,0,1,0,null,null,1,0,0], arr = [0,1,1]    ->  false
```

**Constraints:** `1 <= nodes <= 5000`, `0 <= node values <= 9`,
`1 <= arr.length <= 5000`. The harness and bench draw past these
(100000 nodes, 0/1 values) to probe at scale. The tree is passed as
parallel `val` / `left` / `right` arrays (child index or -1).

Each arm is `fn is_valid_sequence(val: Vec[i32], left: Vec[i64],
right: Vec[i64], arr: Vec[i32]) -> bool` (the solution arm as
`Solution.is_valid_sequence`).

## Approaches

| file | mechanism |
|---|---|
| `is_valid_sequence.kara` ★ | DFS with an explicit stack of `(node, index)` tuples; a leaf reached exactly at the last element wins. O(nodes visited) |
| `is_valid_sequence_solution.kara` | the Solution template's arm: BFS with a `VecDeque` of `(node, index)` tuples, level by level. O(nodes visited) |
| `is_valid_sequence_brute.kara` | enumerate every root-to-leaf path and compare each with `arr`. O(leaves * depth) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

All three arms print the same 3 lines: LeetCode's three examples
plus a single-node tree (`true false false true false`); a
100000-node heap tree against its leftmost root-to-leaf path and
that path with the last value flipped (`100000 nodes, path of 17:
true true` — the flipped path also matches some other leaf); and
2000 random heap trees up to 31 nodes against random sequences up
to length 6 (`2000 random cases: 108 valid, checksum 117112719`).
`is_valid_sequence.py` mirrors the ★ arm, and its output is
byte-identical.

One inference gap surfaced: in the brute arm, `stack.pop() ??
(-1, [])` is rejected with `E_EMPTY_PREFIX_LITERAL_NEEDS_ANNOTATION`
even though the stack's element type fixes the empty list as
`Vec[i32]`. The diagnostic suggests `Vec.new()`, which is what the
arm uses; the literal form arguably should infer.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: every leaf's path rebuilt by walking parents up,
compared with `arr`. 1500 random heap trees up to 31 nodes against
random sequences up to length 6. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | a valid sequence is no longer than the tree height |
| P3 | a sequence whose first value is not the root's is invalid |
| P4 | `[root value]` is valid iff the tree is a lone root |
| P5 | a sequence longer than the height is never valid |
| P6 | the ★ arm's answer |

All 13,500 checks pass on every arm: `1500 cases: checksum
700780636, 13500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of a 100000-node heap tree
with 0/1 values against a fixed 17-long sequence, generation
included. Every implementation prints `50 rounds of 100000 nodes:
checksum 427996302`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
