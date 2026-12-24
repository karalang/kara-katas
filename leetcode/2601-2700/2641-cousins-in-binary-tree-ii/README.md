# 2641. Cousins in Binary Tree II

Given the root of a binary tree, replace the value of
each node with the sum of all its cousins' values. Two
nodes are cousins if they have the same depth with
different parents. Return the root of the modified
tree. The depth of a node is the number of edges in
the path from the root to it.

Constraints: the tree has between 1 and 100000 nodes,
and `1 <= Node.val <= 10000`.

```
[5,4,9,1,10,null,7]  ->  [0,0,0,7,7,null,11]
[3,1,2]              ->  [0,0,0]
```

In the first example the depth-2 nodes are 1 and 10
(children of 4) and 7 (child of 9): 1 and 10 each gain
their only cousin 7, and 7 gains 1 + 10 = 11. The root
and its children have no cousins and become 0, which
is the whole of the second example. Note a node's own
value and its sibling's never count: the cousins are
the node's level with its own family removed, so both
children of a parent always receive the same new
value.

Each arm takes the tree as a level-order `Vec[i64]` in
heap indexing -- the children of slot `i` are slots
`2i + 1` and `2i + 2`, `-1` marks an absent node (node
values are >= 1, so the sentinel is unambiguous), and
slots under an absent parent are absent too; so the
first example above is `[5, 4, 9, 1, 10, -1, 7]` here.
The output is the same array with every present slot
replaced and every `-1` kept in place. An empty tree
(`[-1]`) comes back unchanged. The star arm is
`fn replace_value_in_tree(level: Vec[i64]) -> Vec[i64]`
(the solution arm as `Solution.replace_value_in_tree`,
taking `own Vec[i64]`; the brute arm as
`replace_value_in_tree_brute`).

## Approaches

| file | mechanism |
|---|---|
| `cousins_in_binary_tree_ii.kara` ★ | breadth-first by level with a `VecDeque` of parent slots: first add up every child of the level to get the next level's total, then each child is overwritten with that total minus its family's sum (itself plus its sibling). O(n) |
| `cousins_in_binary_tree_ii_solution.kara` | the Solution arm: two depth-first passes over the heap array, no queue -- the first adds every value into its depth's total (a `Vec` grown as deeper levels are reached), the second carries each family's sum down from the parent and writes `depth_total[depth] - family`, with depths 0 and 1 written as 0. O(n) |
| `cousins_in_binary_tree_ii_brute.kara` | the statement literally: depths are climbed once up front, then for every present node every other slot is rescanned and the same-depth, different-parent values added up from scratch; no level total is ever reused. O(n^2) |
| `differential.kara` | the three arms against a depth-grouping oracle that sums cousins one by one, six more properties |

Probing notes: the idiomatic forms mostly work as
written -- `level.clone()` for the output array,
iterating the two child slots as
`[2 * p + 1, 2 * p + 2].iter()`, `VecDeque[i64]` with
`len()` sizing each level and `pop_front().unwrap()`
draining it, a `mut ref Vec[i64]` of depth totals grown
by `push` inside the recursive first pass and a second
`mut ref` for the output, `Vec[i64]` equality between
whole outputs in the differential, and
`.map(|v| if v == -1 { -1 } else { v * 3 })` for the
scaling property. Two spellings were rejected with
guidance rather than silently accepted: Rust's
`fn depth_of(mut i: i64)` is an error here (a scalar
parameter is already copied in; write `let mut i = i;`
in the body), and the Solution arm's `own Vec[i64]`
parameter cannot take the harness's borrowed `for`
element directly -- the call site writes
`level.clone()`, and the diagnostic says exactly that.
Both are ownership design points, not gaps. No feature
gap found; nothing here needs a ledger row.

The harness folds each output's length, then every
slot shifted by one (so an absent `-1` folds as 0),
into a checksum by `(check * 131 + got) % 1000000007`.
One LCG stream (`seed = (seed * 1103515245 + 12345) %
2147483648`, `next = seed / 65536`) from seed 2641
feeds both sweeps.

The three arms print the same 10 lines: LeetCode's
two examples (`[0, 0, 0, 7, 7, -1, 11]`, `[0, 0, 0]`);
six more -- a lone root (`[1] -> [0]`), the empty tree
(`[-1] -> [-1]`), a chain with no cousins anywhere
(`[1, 2, -1, 3] -> [0, 0, -1, 0]`), one cousin pair
across a gap (`[1, 2, 3, 4, -1, -1, 5] -> [0, 0, 0, 5,
-1, -1, 4]`), a complete tree of seven (`[2, 3, 4, 5,
6, 7, 8] -> [0, 0, 0, 15, 15, 11, 11]`), and a tree
whose only depth-2 nodes are siblings (`[1, -1, 2,
-1, -1, 3, 4] -> [0, -1, 0, -1, -1, 0, 0]`); a
complete tree of 4095 slots with values 1..9 (`big
tree: 4095 slots: total 27793744, checksum 58763138`)
-- sized so the brute arm's quadratic rescan still
runs in the harness; and 2000 random well-formed
trees of 1..31 slots (absent under an absent parent,
otherwise absent with probability 1/4 or a value in
1..9), continuing the same LCG stream (`2000 random
cases: total 128855, checksum 861227970`).
`cousins_in_binary_tree_ii.py` mirrors the ★ arm, and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle sharing no mechanism with any of
them: present slots are grouped by depth, and each
node's answer is added up cousin by cousin from its
depth group -- no level-minus-family subtraction
anywhere. Cases are every 7-slot complete tree over
values {1, 2}, every well-formed 7-slot tree over
{-1, 1} with a present root, then 1500 random
well-formed trees of 1..31 slots with values 1..9 from
the harness LCG at seed 2641.

| | property |
|---|---|
| P1 | every arm's output equals the oracle's |
| P2 | the root and its children become 0; absent slots and the length are preserved |
| P3 | siblings receive the same value |
| P4 | tripling every value triples every present output |
| P5 | mirroring the tree (padded to complete) mirrors the output |
| P6 | a node with no cousins becomes 0 |
| P7 | the arms agree with each other |

All 16,530 checks pass: `1653 cases: checksum
470314716, 16530 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 32767-slot
complete trees with values 1..9 from the LCG at seed
2641, each round's length and every output slot
(shifted by one) folded into the checksum as in the
harness. The mirrors keep the same breadth-first level
sums and differ only in the queue each language reaches
for: `VecDeque` in Kara and Rust, a plain array with a
head index in C and a slice with a head index in Go,
`collections.deque` in Python. Every implementation
prints `100 rounds of 32767 complete-tree: checksum
254871975`; that sink was verified identical across
the Kara, Rust, C and Python mirrors. Generation is
inside the timed region for every implementation.
BENCHTAB

Measured by hand (load average about 2.1; mins in
parentheses), whole-process medians of 5 runs after
warmup, Python 3 runs: Kara 64.6 ms (63.8), Rust
97.3 ms (91.1), C 57.4 ms (56.1), Python 5823.6 ms --
Kara sits between C and Rust on this
generate-and-fold-heavy workload, and the Python runs
spread widely under the shared load. The Go mirror is
written but untested -- no Go toolchain on this
machine.
