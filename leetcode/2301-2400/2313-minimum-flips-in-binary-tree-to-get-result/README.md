# 2313. Minimum Flips in Binary Tree to Get Result

Given the root of a binary tree and a boolean `result`, return
the minimum number of leaf values to flip so that the tree
evaluates to `result`. Node values encode the tree: a leaf
holds `0` or `1`, an internal node holds `2` for OR, `3` for
AND, `4` for XOR (each with two children) or `5` for NOT (with
exactly one child).

```
root = [3,5,4,2,null,1,1,1,0], result = true   ->  2
root = [0], result = false                      ->  0
```

In the first example the tree is
`AND(NOT(OR(1, 0)), XOR(1, 1))`, which evaluates to false.
Making it true needs both sides of the AND true: flip the
`1` under the OR so the NOT side turns true, and flip one leaf
under the XOR, for 2 flips in all.

**Constraints:** the number of nodes is in the range
`[1, 100000]`; `0 <= Node.val <= 5`; leaf nodes hold `0` or
`1`; OR, AND and XOR nodes have two children; NOT nodes have
one child.

Each arm takes the tree as a level-order `Vec[i64]` in heap
indexing -- the children of slot `i` are slots `2i + 1` and
`2i + 2`, `-1` marks an absent node (node values are 0..5, so
the sentinel is unambiguous), and slots under an absent parent
are absent too; so the first example above is
`[3, 5, 4, 2, -1, 1, 1, 1, 0]` here, the null becoming the
`-1` in the NOT node's right slot, and a NOT node's one child
may sit on either side. As with 1973 this adaptation makes a
skewed tree's slot count exponential in its depth, so the
harness trees stay shallow; the star and brute arms only ever
visit present nodes and their children, while the solution
arm scans every slot. The star arm is
`fn minimum_flips(level: Vec[i64], result: bool) -> i64`
(the solution arm as `Solution.minimum_flips`; the brute arm
as `minimum_flips_brute`). Every subtree is summarised by the
pair `(cost0, cost1)`, the fewest flips in it making it
evaluate to false and to true: a leaf holding `v` costs
`(v, 1 - v)`, a NOT swaps its child's pair, and a binary
operator combines the children's pairs over the input
combinations producing each output -- an OR is false only when
both children are and true when at least one is (both true
included, which is where a `min` over only the mixed
combinations would go wrong), and likewise for AND and XOR.

## Approaches

| file | mechanism |
|---|---|
| `minimum_flips.kara` ★ | build a `shared struct Node` tree from the level-order array; post-order walk returning `(cost0, cost1)`, the root's pair read at `result`. O(n) |
| `minimum_flips_solution.kara` | no tree built: children sit at larger heap slots than their parent, so one reverse index scan over the array has every subtree's cost pair ready before its parent needs it, in two extra arrays. O(slots) |
| `minimum_flips_brute.kara` | the statement literally: collect the leaf slots, try every subset of them to flip, evaluate the whole tree under each subset, keep the smallest that reaches `result`. O(2^leaves * n), small trees only |
| `differential.kara` | the three arms against a leaf-branching oracle, seven more properties |

No language gap shaped any arm: the idiomatic
`shared struct Node` with `Option[Node]` children, a `match`
on the node's value with a nested `match` for the binary
operators, `(l1 + r0).min(l0 + r1).min(l1 + r1)` chaining,
`(0..n).rev()` for the solution scan, `1 << leaves` and
`mask.count_ones()` for the brute subsets, and the harness's
recursive `fill` taking the array as `mut ref Vec[i64]` all
work as written. One ownership point, no friction: the star
arm's NOT case matches `n.left` for `Some(_)` and then passes
`n.left` itself down -- a `shared` child copies like a
reference count, so the match does not move it. The absent
child of a NOT node is priced at a sentinel million in the
star arm's post-order, out of every minimum; valid trees
never reach it.

The three arms print the same 3 lines: the examples above
plus `[0]` to true, a NOT with only a right child, a double
NOT, each binary operator needing one flip, an AND of two
ORs of zeroes to true (2), an OR of two ANDs to true (1), and
a NOT over an XOR of ones to true
(`2 0 1 0 0 1 1 1 1 2 1 0`); a big sweep of every leaf
assignment of a complete 15-slot tree (8 leaves, 7 operators
rotating OR/AND/XOR by slot and shift) over the 6 shifts
giving a distinct operator pattern and target
(`big sweep: 1536 combos, 884 flips, checksum 248889522`);
and 2000 random cases from the LCG (depth 2..6, a leaf budget
of 2..12 split between subtrees so the brute arm's subsets
stay bounded, a leaf or a NOT one time in eight each at an
internal slot, the target drawn last)
(`2000 random cases: 1245 flips, checksum 147115271`). Every
checksum folds in the answer via
`(check * 131 + got) % 1000000007`.
`minimum_flips.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
oracle that reads the statement literally, branching on the
leaves one at a time -- each leaf finally 0 or finally 1,
costing a flip when that differs from its starting value --
and evaluating the whole tree once every leaf is decided; no
subset mask and no cost pair anywhere. 1500 random cases from
the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the leaf-branching oracle |
| P2 | zero flips already achieve one target: `min(ans_true, ans_false) == 0`, and the two answers sum to at most the leaf count |
| P3 | mirroring (swapping left/right everywhere) preserves the answer |
| P4 | the tree under a fresh NOT root answers the swapped target |
| P5 | under an AND with a true leaf the true answer is preserved; under an OR with a false leaf the false answer is |
| P6 | the answer is 0 exactly when the tree already evaluates to `result`, and never exceeds the leaf count |
| P7 | flipping the first leaf moves the answer by at most one |
| P8 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 223575548,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100000 random cases from the LCG
(depth 2..6, leaf budget 2..12, target drawn last). Every
implementation prints `100000 random cases: checksum
358147984`.

BENCHTAB

Measured by hand under the build lock (load average about 1.3,
whole-process timings after one warmup run, medians of 5 runs
with mins in parentheses): Kāra 58.1 ms (min 57.3 ms), Rust
58.5 ms (min 57.8 ms), C 55.0 ms (min 53.1 ms; it frees its
tree after each case, where Kāra's is reference counted and
Rust's is `Box`ed), and Python 1210.1 ms (min 1208.4 ms,
median of 3). The Go mirror is written but untested -- no Go
toolchain on this machine.
