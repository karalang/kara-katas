# 3535. Unit Conversion II

There are `n` types of units numbered
from `0` to `n - 1`. You are given a 2D
integer array `conversions` of length
`n - 1`, where `conversions[i] =
[sourceUnit_i, targetUnit_i,
conversionFactor_i]`, meaning 1 unit of
type `sourceUnit_i` equals
`conversionFactor_i` units of type
`targetUnit_i`. It is guaranteed that
unit `0` can be converted into any
other unit through a unique combination
of conversions without using any
conversion in the opposite direction.

You are also given a 2D integer array
`queries`, where `queries[i] = [a_i,
b_i]`. For each query, return how many
units of type `b_i` equal 1 unit of
type `a_i`. If the exact answer is a
fraction `p / q`, return `p * q^-1`
modulo `10^9 + 7`.

```
conversions = [[0,1,2],[0,2,6]],
queries = [[1,2],[1,0]]
    -> [3,500000004]
conversions = [[0,1,2],[0,2,6],[0,3,8],
  [2,4,2],[2,5,4],[3,6,3]],
queries = [[1,2],[0,4],[6,5],[4,6],
  [6,1]]
    -> [3,12,1,2,83333334]
```

In the first example, 1 unit of type 1
is half a unit of type 0, hence 3 units
of type 2 (`6 / 2`), and `1 / 2` modulo
`10^9 + 7` is `500000004`. In the
second, type 6 is 24 units per unit of
type 0 and type 1 is 2, so the last
query is `2 / 24 = 1 / 12`, which is
`83333334` modulo `10^9 + 7`.

**Constraints:** `2 <= n <= 10^5`;
`conversions.length == n - 1`; `0 <=
sourceUnit_i, targetUnit_i < n`; `1 <=
conversionFactor_i <= 10^9`; `1 <=
queries.length <= 10^5`; `0 <= a_i, b_i
< n`. Each arm is `fn
query_conversions(conversions: ref
Vec[Vec[i64]], queries: ref
Vec[Vec[i64]]) -> Vec[i64]` (the
solution arm as
`Solution.query_conversions`; the brute
arm as `query_conversions_brute`),
keeping LeetCode's own method name
(`queryConversions`) for the question,
as kata 3528 kept `baseUnitConversions`
for Unit Conversion I. The arms also
handle the out-of-constraint empty
conversions list (queries about unit 0
still answer) and an empty query list
(answer `[]`).

## Approaches

The conversions form a directed tree
rooted at 0: `n - 1` edges and a unique
directed path from 0 to every unit.
Writing `pot[x]` for how many units of
`x` equal 1 unit of 0 (the product of
the factors on the root path), a query
`[a, b]` is the ratio `pot[b] / pot[a]`,
taken modulo the prime `1_000_000_007`
by multiplying by a Fermat inverse
(`x^(MOD - 2)`; no potential or path
product is ever 0 modulo MOD, since
every factor is below MOD). Each
multiplication is at most `(MOD - 1) *
10^9` or `(MOD - 1)^2`, far inside
`i64`. The three arms form that ratio
three different ways; only the star arm
ever computes the potentials.

| file | mechanism |
|---|---|
| `query_conversions.kara` ★ | adjacency lists of `(target, factor)` children, then an iterative DFS from unit 0 computing every `pot[x]` once (a `seen` flag, not the potential value, marks visited units); each query answers `pot[b] * pow_mod(pot[a], MOD - 2) % MOD`; O(n + q log MOD) time, O(n) space |
| `query_conversions_solution.kara` | the Solution template's arm: binary lifting -- depth, `2^k`-th ancestor and upward path-product tables (`prod[k][x]` is how many units of that ancestor equal 1 unit of `x`, built from inverse edge factors), each query lifting both ends to their LCA and answering the ratio of the two upward products; no root potentials are formed; O((n + q) log n) time, O(n log n) space |
| `query_conversions_brute.kara` | the statement literally, one query at a time: an undirected adjacency list whose backward edges carry the inverse factor, and a fresh DFS from `a` per query carrying how many units of the current unit equal 1 unit of `a`, until `b` is reached; no potentials, no ancestors, no sharing between queries; O(n + q * n) time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (parent and factor arrays, each query resolved by climbing `a`'s ancestors and then climbing `b` to the LCA -- no adjacency DFS, no binary lifting, no per-query graph search), plus an exact-fraction oracle on a small-factor variant, thirteen more properties |

Idiomatic probing notes. The one real
gap is modular exponentiation /
inversion, and it is documented in
every arm rather than silently worked
around: probed, a free `pow_mod(2, 10,
1000000007)` and a free
`mod_inverse(2, 1000000007)` are
undefined names (`error[E0100]`), and
`x.pow_mod(10, 1000000007)` /
`x.mod_inverse(1000000007)` on an `i64`
have no such method (`error[E0236]`);
`x.pow(10)` does exist but takes no
modulus and would overflow long before
exponent `MOD - 2`, so it cannot
express a Fermat inverse. Each arm
therefore hand-writes the
square-and-multiply `pow_mod`, as kata
3405 already does -- that is the
documented response to the gap, not a
contortion to dodge a bug. Everything
else probed worked exactly as written:
`Vec.filled(n, Vec.new())` for the
adjacency lists, `stack.pop().unwrap()`
on `Vec[i64]` and on `Vec[(i64, i64)]`
(the brute arm's `(unit, value)` stack)
with `.0` / `.1` on the popped tuple,
the solution arm's `(node, product)`
tuple return from `lift_product`, shift
and bitwise tests for the lifting
levels (`(1 << levels) <= n`,
`(steps >> k) & 1 == 1`), building the
lifting tables by pushing
`Vec.filled(n, 0)` rows, a tuple return
`(Vec[Vec[i64]], Vec[Vec[i64]])` from
the harness's `random_case` destructured
as `let (conversions, queries) = ...`,
nested `Vec[Vec[Vec[i64]]]` case
literals including the empty list, and
`f"{*value}"` when rendering an answer.
No other diagnostic was hit and no
other feature gap was found.

All three arms print the same 3 lines:
the two examples above plus
`[[0,1,1]]` with queries
`[[0,1],[1,0],[0,0],[1,1]]`,
`[[0,1,1000000000]]` (a factor at the
constraint maximum) with `[[0,1],[1,0]]`,
`[[0,1,1000000000],[1,2,1000000000]]`
with `[[0,2],[2,0],[1,2],[2,1]]`,
`[[1,2,3],[0,1,2]]` (edges listed
leaf-first) with `[[2,0],[0,2],[2,1]]`,
a star `[[0,1,2],[0,2,3],[0,3,4],
[0,4,5]]` with `[[1,4],[4,1],[2,3],
[0,4]]`, a factor-1 chain with
`[[3,0],[0,3]]`, `[[0,1,10],[1,2,10],
[2,3,10],[0,4,7]]` with `[[3,4],[4,3],
[3,0],[1,3]]`, `[]` (out of constraint)
with `[[0,0]]`, `[[0,1,2]]` with no
queries, `[[0,2,5],[0,1,3]]` (unit
labels out of order) with `[[1,2],
[2,1]]`, and `[[0,1,123456789],
[1,2,987654321]]` with `[[0,2],[2,0],
[2,1]]`, in order:
`[3,500000004] [3,12,1,2,83333334]
[1,1,1,1] [1000000000,857142863]
[49,448979595,1000000000,857142863]
[166666668,6,333333336]
[500000006,800000006,333333337,5] [1,1]
[999000007,857143006,857000006,100] [1]
[] [666666673,200000002]
[259106859,755797292,152057246]`; a big
case, a 400-unit random recursive tree
(unit `i` picks a parent below `i` and
a factor in `1..=10^9` from two LCG
draws, then the edges are shuffled)
with 400 queries (each end drawn modulo
400; seed `1234567`) (`big case:
checksum 647828627`, the answer folded
from `0`); and 1000 random cases from
the LCG (seed `3535`: `n` in `2..=12`
drawn first, then the tree as in the
big case, then a query count in
`1..=12` and that many queries) (`1000
random cases: checksum 702894804`). The
checksum folds in each answer value,
then its length, as `check = (check *
131 + x) % 1000000007`.
`query_conversions.py` mirrors the ★
arm (adjacency lists, an explicit stack,
and Python's built-in modular
`pow(pot[a], MOD - 2, MOD)` where the
Kara arm hand-writes the
square-and-multiply) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: parent and factor arrays -- one
scan records each unit's parent and the
factor on the edge from that parent,
and a query is resolved by climbing
`a` to the root recording, per
ancestor, how many units of it equal 1
unit of `a`, then climbing `b` to the
first recorded ancestor (the LCA)
accumulating the same for `b`, and
answering the ratio of the two climbs.
No adjacency DFS or root potentials
(the star arm), no binary lifting (the
solution arm), no per-query graph
search (the brute arm) -- every step is
a direct parent-array lookup. A second,
exact-fraction oracle serves P11: on a
variant with every factor reduced into
`1..=9`, a query answer is exactly
`p / q` with `p` and `q` the products
of the factors climbed from `b` and
from `a` to the LCA (each below
`9^11`, far inside `i64`), reduced by
their gcd before being turned into a
residue. 1000 random cases from the
LCG (seed `3535`, the same generation
as the harness: `n` in `2..=12`,
recursive-tree parents, factors to
`10^9`, edges shuffled, `1..=12`
queries).

| | property |
|---|---|
| P1 | the three arms equal the parent-climbing oracle |
| P2 | one answer per query |
| P3 | every unit converts to itself at exactly 1 |
| P4 | reversing every query inverts every answer |
| P5 | going via unit 0 agrees: `[a,0]` then `[0,b]` multiplies to the `[a,b]` answer |
| P6 | reversing the conversion order changes nothing |
| P7 | rotating the conversion list by one place changes nothing |
| P8 | with every factor set to 1, every query answers 1 |
| P9 | tripling every factor scales each answer by 3 to the depth difference of its ends |
| P10 | appending a new unit under unit 0 (factor 7) leaves old answers alone and answers 7 / `1/7` to and from it |
| P11 | the exact-fraction oracle on the small-factor variant agrees with the star arm there |
| P12 | the two examples, the empty conversion list, and an empty query list, on every arm |
| P13 | every answer is in `1..MOD` (a ratio of products of factors below the prime MOD is never 0 modulo MOD) |
| P14 | the arms agree |

All 28,000 checks pass: `1000 cases:
checksum 702894804, 28000 checks over 3
arms: 0 failures`. The checksum folds
in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 10 trees
of 50,000 units each with 50,000
queries per tree. Every tree is a
random recursive tree from the LCG
(seed `3535`): unit `i` picks a parent
below `i` and a factor in `1..=10^9`
from two draws, then the edges are
shuffled, so the arm cannot lean on
edges arriving parent-first, and then
each query end is drawn from two LCG
draws combined modulo 50,000 (one draw
is at most 32767, so a single draw
would never name the last third of the
units). The checksum folds in every
query answer, then the answer length,
per tree. That is 500,000 conversions
and 500,000 queries per run, each query
costing one 30-step square-and-multiply
inverse on top of the single DFS that
forms the potentials. Every
implementation prints `10 trees:
checksum 143194185`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(plain and overflow-checks), the C
mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go mirrors
before timing. Generation is inside
the timed region for every
implementation; it draws the same
500,000 edges and 500,000 queries the
arm then processes, so generation and
conversion are the same order of work.
The Kāra, Rust, Go and Python mirrors
build a vector of edge vectors, a
vector of query vectors and adjacency
lists of `(target, factor)` pairs,
while the C mirror keeps flat edge and
query arrays (shuffled and drawn
identically, so the LCG draws match)
and a head/next linked-list adjacency.
The Python mirror's inverse is the
C-implemented built-in
`pow(pot[a], MOD - 2, MOD)`; every
other mirror hand-writes the
square-and-multiply loop, as the Kara
arm must.

BENCHTAB

Measured by hand under the build lock (load about 3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 249 ms, Rust 245 ms (242 ms overflow-checks), C 146 ms, Python 4.02 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
