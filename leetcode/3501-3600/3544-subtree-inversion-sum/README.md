# 3544. Subtree Inversion Sum

You are given a tree rooted at node `0`
with `edges` and a value `nums[i]` per
node, and an integer `k`. You may invert
any subset of nodes: inverting a node
multiplies every value in its subtree by
`-1`, so a node's final value is its
original value negated once per inverted
ancestor, itself included. If two
inverted nodes are in an
ancestor/descendant relation, their
distance must be at least `k`. Return
the maximum total sum over all valid
subsets.


```
edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]],
    nums = [4,-8,-6,3,7,-2,5], k = 2 -> 27
edges = [[0,1],[1,2],[2,3],[3,4]],
    nums = [-1,3,-2,4,-5], k = 2 -> 9
edges = [[0,1],[0,2]],
    nums = [0,-1,-2], k = 3 -> 3
```

In the first example, inverting the root
and then nodes 3, 4 and 6 (each at
distance 2 from the root, so `k = 2`
allows the pairs) gives `-4 + 8 + 6 + 3
+ 7 + 2 + 5 = 27`. In the second,
inverting only the leaf gives `-1 + 3 -
2 + 4 + 5 = 9`. In the third, the two
leaves are siblings, so the spacing rule
never binds them and both invert, giving
`0 + 1 + 2 = 3`. The empty subset and
inverting the root alone are always
valid, so the answer is at least the
absolute value of the plain total, and
in particular never negative.

**Constraints:** `n <= 50000`, `edges`
has `n - 1` entries, `|nums[i]| <=
50000`, `k <= 50`. Each arm is `fn
subtree_inversion_sum(edges: ref
Vec[Vec[i64]], nums: ref Vec[i64], k:
i64) -> i64` (the solution arm as
`Solution.subtree_inversion_sum`; the
brute arm as
`subtree_inversion_sum_brute`), keeping
LeetCode's own method name
(`subtreeInversionSum`) for the
question.


## Approaches

Only two things about the ancestors
matter at a node: how far up the nearest
inverted ancestor sits (which decides
whether this node may invert), and how
many inverted ancestors there are modulo
2 (which decides the sign of its own
value). The three arms use that
observation three different ways, and
the brute arm does not use it at all.


| file | mechanism |
|---|---|
| `subtree_inversion.kara` ★ | memoized DFS over (node, since, parity), where since is the distance to the nearest inverted ancestor capped at `k` (so inverting is legal exactly when `since == k`, resets the children's since to `min(k, 1)`, and flips their parity); `n * (k + 1) * 2` states in a flat memo with a separate seen table, O(n * k) time and space, recursion depth the tree height |
| `subtree_inversion_solution.kara` | the Solution template's arm: an iterative postorder DP table over (node, cooldown, parity), where cooldown in `0..k` is how many more edges must pass before inverting is allowed again (inverting sets the children's cooldown to `k - 1`); nodes are listed parent-first with the order list doubling as the queue and the table is filled in reverse, so no call stack is spent on a chain |
| `subtree_inversion_brute.kara` | the statement literally: every subset is enumerated as a bitmask and walked parent-first, carrying each node's flip parity and distance to the nearest chosen ancestor, rejecting a subset the moment a chosen node sits less than `k` edges below a chosen ancestor; 2^n subsets, so the harness keeps its trees small |
| `differential.kara` | the three arms against an independent oracle (bottom-up max/min profiles indexed by the distance down to the nearest inverted node in the subtree), fifteen more properties |

The star and Solution arms are the same
state read from opposite ends -- `since
== k` is `cooldown == 0`, and each step
either increments one or decrements the
other -- but they differ in execution:
top-down recursion visiting only
reachable states against a bottom-up
table filled for every state. At `k = 1`
the spacing rule binds nothing (distinct
nodes are at distance at least 1), so
every negative value flips alone and the
answer is the sum of absolute values;
the arms also treat `k = 0` that way,
the Solution arm by raising `k` to at
least 1.

Idiomatic probing notes. Everything
probed worked as written, and no feature
gap was found: adjacency as
`Vec[Vec[i64]]` from `Vec.filled(n, [])`
with independent rows, a flat memo plus
`seen` table indexed by `(node * (k + 1)
+ since) * 2 + parity`, if-expressions
for the signed own value, `i64`
`.min`/`.max`/`.abs`, the order list
doubling as a BFS queue via a head
index, bitmask subset enumeration with
`(mask >> node) & 1` and parity toggling
by `^`, the differential oracle
returning a `(Vec[i64], Vec[i64])` tuple
of profiles, and the harness's
`shown.iter().map(|x|
f"{*x}").collect()`. One limitation is
the star arm's own, not the language's:
its recursion depth is the tree height,
so a chain at the `n = 50000` maximum is
the Solution arm's job.

All three arms print the same 3 lines:
the three examples above plus a single
node at -7, 7 and 0, a 2-node chain
whose leaf inverts alone, a 3-node chain
`[-10, -10, 100]` at `k = 2` (invert the
root and the leaf, distance 2, for 120),
at `k = 3` and at `k = 50` (that pair is
too close, so the empty set's 80
stands), a root with three leaves at `k
= 50` (siblings never constrain each
other), all-positive and all-negative
chains, a root at -10 with two leaves at
6 at `k = 1` (invert all three, 22) and
at `k = 2` (the root and a leaf are too
close, so 2 stands), the first example
with every value negated, a 6-node
alternating chain at `k = 3`, and a root
with a chain branch and a leaf branch at
`k = 2`, in order: `27 9 3 7 7 0 6 120
80 80 10 12 12 22 2 27 16 28`; a big
case (one tree on `n = 16` nodes from
the LCG, seed `1234567`, parents drawn
in `0..i`, values in `-20..=20`,
sweeping `k` over `1..=16` and folding
every answer, so the spacing constraint
tightens from any subset to one
inversion per root path; `n = 16` keeps
the brute arm's 2^16 subsets per `k`
feasible) (`big case: checksum
728538625`); and 1000 random cases from
the LCG (seed `3544`: `n` in `1..=10`,
each node `i >= 1` drawing its parent in
`0..i`, values in `-10..=10`, then `k`
in `1..=5`) (`1000 random cases:
checksum 930147568`). Every checksum
folds as `check = (check * 131 + got +
1) % 1000000007`; the answer is never
negative, and the `+1` keeps a zero
answer folding in as a positive term.
`subtree_inversion.py` mirrors the ★ arm
and its output is byte-identical.


## Differential

`differential.kara` holds copies of the
three arms and an independent oracle
that looks downward instead of upward:
for each node it computes two profiles
indexed by `t`, the distance from the
node down to the nearest inverted node
in its subtree (`t = k` means none
within `k - 1` edges). One profile holds
the best subtree total for each `t`
under even incoming parity, the other
the worst, because a parent that inverts
turns a child's best into the negation
of its worst. Inverting the node fills
`t = 0` and forces every child to `t >=
k - 1`; not inverting merges the
children's profiles by the minimum `t`
among them. No since or cooldown state,
no subset enumeration. 1000 random cases
from the LCG (seed `3544`, the same
generation as the harness).


| | property |
|---|---|
| P1 | the three arms equal the profile oracle |
| P2 | the answer lies in `0 <= ans <= sum of absolute values` |
| P3 | at `k = 1` the answer is the sum of absolute values |
| P4 | once `k` passes the height, raising it further changes nothing (`k = n + 1` against `n + 2`) |
| P5 | a larger `k` never raises the answer, a smaller `k` never lowers it |
| P6 | doubling every value doubles the answer |
| P7 | all zeroes answer 0 |
| P8 | all nonnegative values answer their sum (invert nothing) |
| P9 | all nonpositive values answer the sum of absolute values (invert the root) |
| P10 | an extra zero leaf on the root changes nothing |
| P11 | relabelling every node but the root (`i -> n - i`) changes nothing |
| P12 | the three examples, on every arm |
| P13 | a single node answers its absolute value, on every arm |
| P14 | the arms agree |
| P15 | the answer is at least the best single inversion (or none) |
| P16 | the answer is at least the absolute value of the plain total |

All 31,000 checks pass: `1000 cases: checksum 930147568, 31000 checks over 3
arms: 0 failures`. The checksum folds in each oracle answer as in the harness.


## Benchmarks

The bench runs the ★ arm on 12 random
recursive trees generated in the loop
from the LCG (seed `3544`). Each case
has `n = 20000`: for each node `i >= 1`
one draw for its parent in `0..i`, then
`n` values in `-50000..=50000`; the arm
is asked `k = 50`, so its memo table is
`n * 51 * 2` states, of which a shallow
random recursive tree reaches only the
since values its depths allow.
Generation is inside the timed region
for every implementation. The Python
mirror evaluates the same recurrence
bottom-up with each node's since row as
a list (only the since values its depth
can be asked), so a child's contribution
is one shifted list added elementwise
instead of recursive calls per state;
the other mirrors keep the recursive
memoized DFS. Every implementation
prints `12 cases: checksum 110298103`;
that sink was verified on the Kara bench
source (compiled with `karac build
--release`, `KARAC_AUTO_PAR=0`), the
Rust mirror, the C mirror and the Python
mirror, and `bench.sh` checks the
compiled Kara sink against the Rust, C
and Go mirrors before timing. The
workload is sized so the compiled
mirrors run in the low hundreds of
milliseconds.


BENCHTAB

Measured by hand under the build lock
(load about 5, sibling work on the same
VM, so medians are soft), one warmup
then medians of 5 whole-process runs
(Python 3): Kara 335 ms, Rust 275 ms
(216 ms overflow-checks), C 129 ms,
Python 3076 ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested,
no Go toolchain.
