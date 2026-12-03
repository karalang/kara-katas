# 2673. Make Costs of Paths Equal in a Binary Tree

You are given an integer `n`, the number of nodes in a perfect binary
tree numbered `1` to `n`: node `i` has children `2 * i` and `2 * i + 1`.
`cost[i]` (0-indexed, so `cost[i - 1]` belongs to node `i`) is the cost
of a node. You may increment the cost of any node by 1 any number of
times. Return the minimum number of increments that make the cost of
every path from the root to a leaf equal.

```
n = 7, cost = [1, 5, 2, 2, 3, 3, 1]  ->  6
n = 3, cost = [5, 3, 3]              ->  0
```

**Constraints:** `3 <= n <= 10^5`, `n + 1` is a power of 2,
`cost.length == n`, `1 <= cost[i] <= 10^4`.

## Approaches

| file | mechanism |
|---|---|
| `costs.kara` ★ | from the last parent up to the root, the two children's heaviest paths below are made equal by raising the lighter by the difference, and the heavier is added to the parent's cost. O(n) |
| `costs_slack.kara` | the heaviest path down from every node is found first; then each node but the root is raised by its slack, how far its own heaviest path falls short of the heaviest its parent has below it, and the slacks are summed. O(n) |
| `costs_naive.kara` | for every parent, every leaf below each child is walked up to that child to find the child's heaviest path, and the parent's raise is the difference of the two; nothing is carried from one parent to the next. O(n log^2 n) |
| `costs_rec.kara` | a recursion from the root returns, for each node, its heaviest path once the paths below it are even and the raises those took; a parent evens its two children with one more raise. Depth: the levels |
| `costs_iter.kara` | a level at a time from the leaves up: the level below read in pairs with `chunks(2)`, each pair's difference `map`ped and `sum`med into the raises, and the next level's heaviest paths its costs `zip`ped with the larger of each pair |
| `costs_solution.kara` | LeetCode's Rust template: `i32`s and `mut cost: Vec<i32>` in, a `usize` index walking the sibling pairs from the right, `(i - 1) / 2` as the parent and `i -= 2` down to the root; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (a heavy right leaf, a tree already even, one heavy leaf deep on the
right, and costs rising level by level), then 2000 random trees of 2 to
5 levels with costs from 1 to 10 and 3 of 14 levels with costs from 1 to
10000, as the total of the answers and a checksum. `costs.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against the statement read literally, every value each node could be
raised to tried, on all 2214 trees of 2 and 3 levels with costs from 1
to 3 and all 32768 of 4 levels with costs 1 or 2, and the two agreed on
all of them.

The harness's last fixed case is written `(15, (1..16).collect())` in a
list of `(n, cost)` pairs whose others are `Vec`s. That `collect()` took
no type from its sibling, and every lane stopped with E0516
(UnsolvedParam("C")); with that pair first, `check` refused the list
with E0238 (B-2026-12-03-28, fixed in kara 0e8fa6761f). It now types as the
other pairs do.

## Check and fix

`check` flagged nothing on the ★, slack, naive and rec arms. The iter
arm was first written `below.chunks(2).map(..)`, Rust's spelling, and
`check` reported two errors: Kāra's `chunks(2)` gives a list of slices,
not an iterator, so `map` and `zip` need an explicit `.into_iter()`.
`karac fix` added it at both places and the arm ran unchanged otherwise.

The template reports 7 errors, and `karac fix` carries it in one call,
reporting 13 edits: `mut cost: Vec<i32>` becomes `cost: own Vec[i32]`
with `let mut cost = cost;` as the body's first line; `let mut ans = 0`
is annotated `: i32`, as a bare literal keeps the default `i64`; the `<>`
generics become `[]`; `struct Solution;` and the `Solution::` call take
Kāra's spelling; the adapter's `|&x|` becomes `|x|`; and its trailing
`as i64` goes, as the `i32` widens. `let n = n as usize;` and `i -= 2`
stay. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each cost the paths could all be raised to, from the
heaviest path's to one more, every value each node could be raised to is
tried, from its own cost to what the path above it still allows, and the
fewest raises that bring every path to that cost exactly win. It checks
400 random trees of 2 to 4 levels with costs from 1 to 3, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | with each node's two children swapped, the whole tree mirrored, the answer is the same |
| P3 | with every cost one more, the answer is the same |
| P4 | with every cost doubled, the answer is twice as large |
| P5 | with the root's cost raised by 5, the answer is the same |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 trees, total 1338: checksum 303277377,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
same reading in Python. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left child's own cost read, not its heaviest path | P1 256, P2 228, P3 268, P6 256 |
| M4 | ★: the parents walked from the root down | P1 171, P6 171 |
| M6 | ★: both children read from the left | P1 353, P6 353 |
| M8 | slack: the first child left out | P1 142, P2 281, P6 142 |
| M9 | slack: the parent cost not taken off | P1 400, P3 400, P5 400, P6 400 |
| M10 | slack: the parent of v taken one along | P1 400, P3 400, P6 400 |
| M12 | naive: the node itself not counted | P1 346, P6 346 |
| M13 | naive: the last leaf not walked | P1 318, P2 197, P6 318 |
| M15 | naive: the lightest path taken | P1 181, P6 181 |
| M17 | rec: the leaf cost 0 | P1 340, P6 340 |
| M18 | rec: the right raises lost | P1 215, P2 181, P6 215 |
| M21 | rec: the node cost not carried | P1 180, P6 180 |
| M22 | iter: the first pair's raise left out | P1 345, P2 181, P6 345 |
| M23 | iter: the levels stopped one short | P1 281, P6 281 |
| M25 | iter: each parent given its right neighbour's cost | P1 202, P2 190, P6 202 |
| M29 | solution: a raise counted one way only | P1 264, P2 317, P6 264 |
| M30 | solution: the pair raised into the wrong parent | P1 266, P2 225, P3 268, P6 266 |

P1 and P6 kill all seventeen, P2 eight, P3 four and P5 one; P4 kills
none. Every slip here is built from sums, differences and maxima of
costs, so doubling every cost doubles a wrong answer as it does a right
one, and P4 holds for each; it stays as a check that no arm scales
wrong. Mirroring the tree catches the slips that treat the two children
differently (P2), and one more on every cost catches those that count
a node's own cost where only differences should matter (P3, P5).

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Thirteen fail with the same counts as another edit: the lighter child
carried up in the rec and template arms (M19, M31, as M15); the root
never reached or its pair skipped in the ★, naive, and template arms
(M2, M16, M28, as M23); a raise counted one way only in the ★, rec and
iter arms (M3, M20, M24, as M29); the parent's cost dropped or replaced
in the ★, iter and template arms (M5, M26, M27, as M21); and the
slack arm's lighter child kept and the naive arm's left child compared
with itself (M7, M14, as M6). The slack arm's last parent not filled (M11) is distinct, but that
arm had its three.

Three edits were replaced. The ★ arm's larger child left out of the
parent (the first M1) and the iter arm's lighter of a pair carried (the
first M22) failed as M15; the left child's own cost read, not its
heaviest path, and the first pair's raise left out are distinct. The
iter arm's parent level one too high (the first M25), `start / 2` for
`(start + 1) / 2 - 1`, survived: `start` is always one less than a power
of two, where the two are equal, so the edit was equivalent. Each
parent given its right neighbour's cost took its place.

## Verification

Every arm prints the same output as `costs.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.22 to 1.2 s under every lane (compile included where there is one);
the differential takes 0.46 to 0.77 s.

## Benchmarks

The bench builds a tree of 17 levels, 131071 nodes, with costs from 1 to
10000 once, then makes 600 passes, each changing 1000 costs at places
the generator picks and asking, and folds every answer plus the pass
into the checksum. It uses the ★ arm in all five languages, each
copying the costs into a fresh list per ask as the arm does. Every
implementation prints `600 passes over 131071 nodes: checksum
161603333`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
