# 2307. Check for Contradictions in Equations

Given equations `[[a, b], ...]` and values `v`, where each
equation means `a / b = v`, return `true` if the system contains
a contradiction and `false` otherwise. Values are positive.

```
equations = [["a","b"],["b","c"],["a","c"]], values = [3.0, 0.5, 1.5]  ->  false
equations = [["le","et"],["le","code"],["code","et"]], values = [2.0, 5.0, 0.5]  ->  true
```

The first is consistent: `a / b = 3` and `b / c = 0.5` imply
`a / c = 1.5`, as stated. The second is not: `le / et = 2` and
`le / code = 5` imply `code / et = 2 / 5 = 0.4`, not `0.5`.

Each arm is
`fn check_contradictions(equations: Vec[(String, String)], values: Vec[f64]) -> bool`
(the solution arm as `Solution.check_contradictions`; the brute
arm as `check_contradictions_brute`). A contradiction is a cycle
whose implied ratio disagrees with a stated one; all three arms
compare ratios with a relative tolerance,
`|implied / stated - 1| > 1e-5`, so the check scales with the
magnitudes involved instead of using an absolute epsilon.
Disconnected components and duplicate equations are fine as long
as they agree; a self equation `a / a = v` contradicts exactly
when `v` differs from 1 beyond the tolerance.

## Approaches

| file | mechanism |
|---|---|
| `check_contradictions.kara` ★ | weighted union-find: ids from a `Map[String, i64]`, `weight[x] = x / parent[x]`, `find` returns `(root, x / root)` with path compression; a same-root equation is checked against its implied ratio, otherwise one root is hung under the other with the weight that makes the equation hold |
| `check_contradictions_solution.kara` | the Solution template's arm: ratio graph (`a -> b` carries factor `1 / v`, `b -> a` carries `v`), DFS per component assigning potentials from a root value of 1, flagging any already-assigned variable that disagrees |
| `check_contradictions_brute.kara` | all-pairs ratios, Floyd-style: `ratio[i][j]` is the implied `i / j` (0.0 = unknown, safe since values are positive), direct equations entered with duplicate/self checks, then every triple relaxes `ratio[i][j]` through `ratio[i][k] * ratio[k][j]` |
| `differential.kara` | the three arms against a fixed-point relaxation oracle, seven more properties |

Probing notes: `Map[String, i64]` with `get(name).unwrap_or(-1)`
for id allocation and `ids[name]` indexing, `f64` `.abs()`,
nested `Vec.filled(n, Vec.filled(n, 0.0))` for the brute matrix
(rows are independent copies), and `adj[a].push((b, factor))` on
`Vec[Vec[(i64, f64)]]` all work as written. Three frictions, all
with clear diagnostics: destructuring a `(String, String)` out
of `equations[i]` needs `.clone()` (index move of a non-Copy
tuple); there is no turbofish, so
`shown.iter().map(...).collect::<Vec[String]>()` is rejected in
favour of a typed binding; and bare parameters borrow, so
passing `equations.clone()` to an arm is a `redundant_clone`
warning -- the differential passes the vectors directly and only
clones when it needs a mutable variant.

The three arms print the same 3 lines: the examples above plus
reciprocal pairs agreeing and disagreeing, self equations at 1
and 2, the empty system, disconnected pairs, a triangle closing
at `0.1666667` (within tolerance) and at `0.17` (not), a single
tiny value, and a duplicate equation off by `0.001`
(`0 1 0 1 0 1 0 0 0 1 0 1`, 1 for contradiction); a big sweep of
chains `v0/v1/.../v(n-1)` with values in `{0.5, 1, 2}` rotating
by shift, closed by the exact reciprocal of the chain product,
doubled on odd shifts to force a contradiction (`big sweep: 450
combos, 225 contradictions, checksum 266738570`); and 2000
random cases from the LCG (2..9 variables, 0..15 equations,
values from powers of two so every implied ratio is exact in
`f64` and the tolerance never decides a borderline case) (`2000
random cases: 1585 contradictions, checksum 608473073`). Every
checksum folds in the answer as 1/0 via
`(check * 131 + got) % 1000000007`.
`check_contradictions.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
fixed-point oracle (seed one variable of a fresh component at 1,
relax half-seen equations until stable, repeat per component,
then check every equation; seeding each half-seen pair
independently would fix two scales that a later equation has to
join, which is exactly the bug the first oracle draft had). 1500
random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the fixed-point oracle |
| P2 | reversing the equation order changes nothing |
| P3 | swapping every equation and reciprocating its value changes nothing |
| P4 | appending a duplicate of the first equation changes nothing |
| P5 | appending the first equation with a doubled value always contradicts |
| P6 | monotonicity: a contradictory first half stays contradictory |
| P7 | self equations: `a / a = 1` fine, `a / a = 2` not |
| P8 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 554057242, 18000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20000 random cases from the LCG
(2..9 variables, 0..15 equations, values from powers of two).
Every implementation prints `20000 random cases: checksum
436056896`.

BENCHTAB

Measured by hand under the build lock (load average about 4.5
from sibling kata work, so medians are inflated; mins in
parentheses), medians of 15 runs: Kāra 90.9 ms (min 36.3 ms),
Rust 101.1 ms (min 44.4 ms), C 74.3 ms (min 21.5 ms; its id
lookup is a linear search over at most 9 names where the others
hash), and Python 897 ms (min 694 ms, median of 5). The Go
mirror is written but untested -- no Go toolchain on this
machine.
