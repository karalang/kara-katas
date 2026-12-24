# 2378. Choose Edges to Maximize Score in a Tree

You are given a **weighted** tree consisting of `n` nodes
numbered from `0` to `n - 1`. The tree is **rooted** at node `0`
and represented with a **2D** array `edges` of size `n` where
`edges[i] = [par_i, weight_i]` indicates that node `par_i` is
the **parent** of node `i`, and the edge between them has a
weight equal to `weight_i`. Since the root does not have a
parent, `edges[0] = [-1, -1]`.

Choose some edges from the tree such that no two chosen edges
are **adjacent** (share a common node) and the **sum** of the
weights of the chosen edges is maximized. Return the maximum
sum. Choosing no edges scores `0`.

```
edges = [[-1,-1],[0,5],[0,10],[2,6],[2,4]]  ->  11
edges = [[-1,-1],[0,5],[0,-6],[0,7]]          ->  7
```

The first takes the edges of weight `5` and `6` (`5 + 6 = 11`),
passing over the `10` because it blocks both of them; the
second can take only one of the three edges at the root, so it
takes the `7` and leaves the negative edge alone. This is a
maximum-weight matching on a tree, and two scores per node
settle it. `blocked` is the best score in the subtree when the
node is already matched to its parent, so it takes no child
edge and every child is free. `free` is the best when it is
not: either take no child edge, or take the edge to one child
`c`, gaining `w + blocked[c] - free[c]` over the blocked total
because that child becomes blocked while its siblings stay
free:

```
blocked = sum of free[child]
free    = blocked + max(0, max over children of
                        w + blocked[child] - free[child])
```

Only a positive gain is added, so negative edges are never
taken, and the answer is the root's `free` score. Note the gain
is not the edge weight alone: taking a heavy edge into a child
whose own subtree scores well when free can lose money, which
is exactly what the `10` does in the first example.

Each arm is `fn max_score(edges: Vec[Vec[i64]]) -> i64` (the
solution arm as `Solution.max_score`; the brute arm as
`max_score_brute`). The empty array, outside the stated
constraints, returns 0 in all three arms so they agree on it
too. No arm assumes a parent precedes its child in the array;
only the harness generation builds trees that way.

## Approaches

| file | mechanism |
|---|---|
| `max_score.kara` ★ | recursive DP returning `(blocked, free)` per node over a `Vec[Vec[(i64, i64)]]` children table, best positive child-edge gain added. O(n) |
| `max_score_solution.kara` | the Solution template's arm: the same DP computed bottom-up with an explicit `(node, expanded)` stack and `blocked`/`free` arrays, so a deep chain cannot overflow a call stack. O(n) |
| `max_score_brute.kara` | enumerate every subset of the `n - 1` edges, reject subsets whose chosen edges share an endpoint, keep the best total; no recurrence assumed. Exponential, harness keeps n <= 9 |
| `differential.kara` | the three arms against a literal include/exclude oracle over the edge list, seven more properties |

Probing notes: the idiomatic forms all work as written -- a
tuple return destructured at the call site
(`let (child_blocked, child_free) = dfs(child, children)`),
children as `Vec[Vec[(i64, i64)]]` built with
`Vec.filled(n, Vec.new())` (each node gets its own list),
iterating `for (child, w) in children[node].iter()`, nested
literals like `[[-1, -1], [0, 5]]` passed straight where a
`Vec[Vec[i64]]` is expected, an explicit stack of
`(i64, bool)` pairs walked with `pop().unwrap()`, and subset
enumeration with `1 << m` / `mask & (1 << k)`. The one
structural caution is the star arm's recursion depth, which is
the tree's height; the solution arm's explicit stack is the
answer to that, at the cost of two score arrays. No language
gap had to be worked around in any arm.

The three arms print the same 3 lines: the examples above plus
a lone root, a single negative and a single positive edge, a
path where the ends beat the middle, a star, a path whose
middle edge loses to its two neighbours, two branches competing
for the root, all-negative weights, zero weights, a path of
equal weights, a heavy edge that still wins, a tree whose
parents do not precede their children, and the empty array
(`11 7 0 0 5 9 10 18 15 0 0 9 19 9 0`); every tree on 1..5
nodes whose parents come before their children, under every
assignment of weights from `{-2, 1, 5}` (`big sweep: 2128
combos, 11532 score in all, checksum 380274714`); and 2000
random cases from the LCG (1..9 nodes, each node hanging off an
earlier one, weights -10..10) (`2000 random cases: 16008 score
in all, checksum 676327292`). Every checksum folds in the
answer via `(check * 131 + got) % 1000000007`.
`max_score.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
include/exclude oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the include/exclude oracle |
| P2 | bounds: at least the best single edge (or 0), at most the sum of the positive weights |
| P3 | scaling every weight by 3 scales the answer by 3 |
| P4 | hanging a negative leaf off the root changes nothing |
| P5 | relabelling the non-root nodes (parents remapped, so parents may follow children) changes nothing |
| P6 | zero exactly when no edge has positive weight |
| P7 | raising the last edge's weight by 5 raises the answer by between 0 and 5 |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 298408888, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random cases from the LCG
(1..100 nodes, each node hanging off an earlier one, weights
-10..10). Every implementation prints
`2000 random cases: checksum 27625616`.

BENCHTAB

Measured by hand under the build lock (load average about
1.8-2.6 from sibling kata work; mins in parentheses), medians
of 15 runs: Kāra 12.7 ms (min 12.4 ms), Rust 12.1 ms (min
11.8 ms; 12.2 ms with overflow checks on), C 3.6 ms (min
3.4 ms; its children are first-child/next-sibling links in
fixed stack arrays where the others allocate a vector of
children per node), and Python 198 ms (min 186 ms, median of
5). The Go mirror is written but untested -- no Go toolchain
on this machine.
