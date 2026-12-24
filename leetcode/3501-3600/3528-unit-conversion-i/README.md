# 3528. Unit Conversion I

There are `n` types of units numbered
from `0` to `n - 1`. You are given a 2D
integer array `conversions` of length
`n - 1`, where `conversions[i] =
[sourceUnit_i, targetUnit_i,
conversionFactor_i]`, meaning 1 unit of
type `sourceUnit_i` equals
`conversionFactor_i` units of type
`targetUnit_i`.

Return an array `baseUnitConversion` of
length `n` where `baseUnitConversion[i]`
is how many units of type `i` equal 1
unit of type `0`, modulo `10^9 + 7`. It
is guaranteed that unit `0` can be
converted into any other unit through a
unique combination of conversions
without using any conversion in the
opposite direction.

```
conversions = [[0,1,2],[1,2,3]]
    -> [1,2,6]
conversions = [[0,1,2],[0,2,3],[1,3,4],
  [1,4,5],[2,5,2],[4,6,3],[5,7,4]]
    -> [1,2,3,8,10,6,30,24]
```

In the first example, 1 unit of type 0
is 2 units of type 1, and so 6 units of
type 2. In the second, type 6 is reached
through types 1 and 4 (`2 * 5 * 3 =
30`) and type 7 through types 2 and 5
(`3 * 2 * 4 = 24`).

**Constraints:** `2 <= n <= 10^5`;
`conversions.length == n - 1`; `0 <=
sourceUnit_i, targetUnit_i < n`; `1 <=
conversionFactor_i <= 10^9`. Each arm is
`fn base_unit_conversions(conversions:
ref Vec[Vec[i64]]) -> Vec[i64]` (the
solution arm as
`Solution.base_unit_conversions`; the
brute arm as
`base_unit_conversions_brute`), keeping
LeetCode's own method name
(`baseUnitConversions`) for the question.
The arms also handle the
out-of-constraint empty conversions list,
answering `[1]` (just unit 0).

## Approaches

The conversions form a directed tree
rooted at 0: `n - 1` edges and a unique
directed path from 0 to every unit. So a
unit's answer is the product of the
factors along its root path, reduced
modulo `1_000_000_007` as it is formed
(each product is at most `(MOD - 1) *
10^9`, far inside `i64`). The three arms
find those path products three different
ways; only the star arm builds adjacency
lists and walks the tree once.

| file | mechanism |
|---|---|
| `base_unit_conversions.kara` ★ | adjacency lists of `(target, factor)` children, then an iterative DFS from unit 0 with an explicit stack: a child's answer is its parent's answer times the edge factor modulo MOD, a `seen` flag (not the answer value) marking visited units; O(n) time and space |
| `base_unit_conversions_solution.kara` | the Solution template's arm: no adjacency -- repeated relaxation sweeps over the raw edge list, settling a target as soon as its source is known (unit 0 starts known); every sweep settles at least one new unit, but a chain listed leaf-first settles one per sweep, so O(n^2) worst-case time, O(n) space |
| `base_unit_conversions_brute.kara` | the statement literally, one unit at a time: walk the unit's path back to 0 from scratch, rescanning the whole conversions list for the edge into the current unit at every step and multiplying its factor in; no adjacency, no parent array, no sharing between units; O(n^3) worst-case time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (parent and factor arrays resolved by climbing parent pointers -- no adjacency, no relaxation, no edge-list rescans), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written:
`Vec.filled(n, Vec.new())` for the
adjacency lists and `Vec.filled(n,
false)` for the seen/known flags,
`stack.pop().unwrap()` for the explicit
DFS stack, `child.0` / `child.1` on the
`ref (i64, i64)` yielded by iterating a
children list, `mut ref` parameters for
the harness's in-place edge shuffle
(`shuffle_edges(mut conversions, mut
seed)`), nested `Vec[Vec[Vec[i64]]]`
case literals including the empty list,
`f"{*value}"` when rendering an answer,
and `break` / `else if` in the brute arm
and the differential. No diagnostic was
hit, no feature gap was found, and no
silent workaround is hidden anywhere.

All three arms print the same 3 lines:
the two examples above plus `[[0,1,1]]`,
`[[0,1,1000000000]]` (a factor at the
constraint maximum),
`[[0,1,1000000000],[1,2,1000000000]]`
(`10^18 mod MOD` is `49`),
`[[1,2,3],[0,1,2]]` (edges listed
leaf-first), a star
`[[0,1,2],[0,2,3],[0,3,4],[0,4,5]]`, a
factor-1 chain, `[[0,1,10],[1,2,10],
[2,3,10],[0,4,7]]`, `[]`
(out of constraint), `[[0,2,5],[0,1,3]]`
(unit labels out of order) and
`[[0,1,123456789],[1,2,987654321]]`, in
order: `[1,2,6] [1,2,3,8,10,6,30,24]
[1,1] [1,1000000000] [1,1000000000,49]
[1,2,6] [1,2,3,4,5] [1,1,1,1]
[1,10,100,1000,7] [1] [1,3,5]
[1,123456789,259106859]`; a big case, a
400-unit random recursive tree (unit `i`
picks a parent below `i` and a factor in
`1..=10^9` from two LCG draws, then the
edges are shuffled; seed `1234567`) (`big
case: checksum 130210037`, the answer
folded from `0`); and 1000 random cases
from the LCG (seed `3528`: `n` in
`2..=12` drawn first, then the tree as
in the big case) (`1000 random cases:
checksum 839406027`). The checksum folds
in each answer value, then its length,
as `check = (check * 131 + x) %
1000000007`. `base_unit_conversions.py`
mirrors the ★ arm (adjacency lists and
an explicit stack) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
parent and factor arrays -- one scan
records each unit's parent and the factor
on the edge from that parent, and each
unit's answer is the product of the
factors met climbing parent pointers to
unit 0. No adjacency lists (the star
arm), no relaxation sweeps (the solution
arm), no rescanning of the edge list per
step (the brute arm). 1000 random cases
from the LCG (seed `3528`, the same
generation as the harness: `n` in
`2..=12`, recursive-tree parents, factors
to `10^9`, edges shuffled).

| | property |
|---|---|
| P1 | the three arms equal the parent-climbing oracle |
| P2 | the answer has one entry per unit and unit 0 answers 1 |
| P3 | every conversion is honoured: `ans[target] == ans[source] * factor % MOD` |
| P4 | reversing the conversion order changes nothing |
| P5 | rotating the conversion list by one place changes nothing |
| P6 | tripling every factor scales each answer by 3 to the unit's depth |
| P7 | with every factor set to 1, every unit answers 1 |
| P8 | appending a new unit under unit 0 (factor 7) leaves old answers alone and answers 7 |
| P9 | appending a new unit under unit 1 (factor 5) leaves old answers alone and answers `5 * ans[1] % MOD` |
| P10 | swapping the labels of units 1 and `n - 1` swaps exactly those two answers |
| P11 | splitting the first conversion through a new unit (same factor in, 1 out) leaves old answers alone; the new unit answers as the old target did |
| P12 | the two examples, the maximum-factor square, and the empty list, on every arm |
| P13 | every answer is in `1..MOD` (a product of factors below the prime MOD is never 0 modulo MOD) |
| P14 | the arms agree |

All 28,000 checks pass: `1000 cases:
checksum 839406027, 28000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 trees of
50,000 units each. Every tree is a random
recursive tree from the LCG (seed
`3528`): unit `i` picks a parent below
`i` and a factor in `1..=10^9` from two
draws, then the edges are shuffled, so
the arm cannot lean on edges arriving
parent-first. The checksum folds in every
unit's answer, then the answer length,
per tree. That is 1 million conversions
per run, each becoming an adjacency entry
and one DFS step. Every implementation
prints `20 trees: checksum 762694161`;
that sink was verified on the Kara bench
source (via `karac __mir-run`), the Rust
mirror (plain and overflow-checks), the
C mirror and the Python mirror, and
`bench.sh` checks the compiled Kara sink
against the Rust, C and Go mirrors before
timing. Generation is inside the timed
region for every implementation; it draws
the same million edges the arm then
walks, so generation and conversion are
the same order of work. The Kāra, Rust,
Go and Python mirrors build a vector of
edge vectors and adjacency lists of
`(target, factor)` pairs, while the C
mirror keeps flat edge arrays (shuffled
identically, so the LCG draws match) and
a head/next linked-list adjacency.
BENCHTAB

Measured by hand under the build lock (load about 2.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 217 ms, Rust 213 ms (226 ms overflow-checks), C 54 ms, Python 4.82 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
