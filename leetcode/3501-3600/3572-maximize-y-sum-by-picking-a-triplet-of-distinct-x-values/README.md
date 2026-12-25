# 3572. Maximize Y-Sum by Picking a Triplet of Distinct X-Values

You are given two integer arrays `x`
and `y`, both of length `n`. Choose
three distinct indices whose `x`
values are pairwise distinct so as
to maximize the sum of the chosen
indices' `y` values. Return that
maximum sum, or `-1` if no such
triplet exists.

```
x = [1,2,1,3,2], y = [5,3,4,6,2] -> 14
x = [1,2,1,2],   y = [4,5,6,7]   -> -1
```

In the first example the distinct
`x` values are `1`, `2` and `3`,
with best `y` values `5`, `3` and
`6`, so the triplet picking those
three indices sums to `14`. In the
second example only two distinct
`x` values occur, so no triplet
exists and the answer is `-1`.

**Constraints:** `n <= 100000` and
`1 <= x[i], y[i] <= 1000000`. Each
arm is `fn max_y_sum(x: ref
Vec[i64], y: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.max_y_sum`; the brute arm
as `max_y_sum_brute`). The answer
is `-1` exactly when fewer than
three distinct `x` values occur,
and otherwise a sum of three `y`
values, so between `3` and
`3000000`. As a generality, inputs
with fewer than three indices --
including the empty input -- answer
`-1`.

## Approaches

Only the largest `y` for each
distinct `x` value can ever be
picked: a smaller `y` with the same
`x` is dominated, since swapping it
for the best of its `x` keeps the
triplet valid and does not lower
the sum. So the answer is the sum
of the three largest per-`x` best
`y` values, or `-1` when fewer than
three distinct `x` values occur.
The arms differ in how they reach
those three bests -- a `Map` of
per-`x` maxima, a descending-`y`
greedy scan, and the literal triple
loop -- so the differential can
check them against an oracle that
groups by sorting on `x`.

| file | mechanism |
|---|---|
| `max_y_sum.kara` ★ | one pass keeping the best `y` per `x` in a `Map[i64, i64]` (`entry`/`or_insert`, raised in place when a larger `y` arrives); the per-`x` bests are collected, sorted, and the three largest summed, `-1` below three distinct `x`; sorting also makes the result independent of the Map's iteration order; O(n + d log d) time for d distinct `x`, O(d) space |
| `max_y_sum_solution.kara` | the Solution template's arm: `(y, x)` pairs sorted by `y` descending with `sort_by` on `cmp`; scanning, the first pair seen for an `x` carries that `x`'s best `y`, and pairs whose `x` is not yet picked (a linear `contains` over at most three picked values) are taken until three are picked; `-1` if the scan ends short; no Map, O(n log n) time, O(n) space |
| `max_y_sum_brute.kara` | the statement literally: every triple `i < j < k` is tried, pairwise-distinct `x` values let the `y` sum compete for a maximum starting at `-1`; no per-`x` reduction, no sorting; O(n^3) time, O(1) space, so the harness keeps its big and random cases small |
| `differential.kara` | the three arms against an independent grouping oracle (pairs sorted by `x` ascending, `y` descending within one `x`; the first `y` of each `x` group is its best), fourteen more properties, an exhaustive sweep of every input of length at most 5 over four `(x, y)` options, and the structured big-case families |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: the star
arm's `best.entry(x[i]).or_insert(0)`
hands back a mutable slot that can
be raised in place (`*slot = y[i]`),
iterating the Map destructures
`(_xv, yv)` pairs, and sorting the
collected bests sidesteps the Map's
arbitrary iteration order (observed
in probing: keys came back out of
insertion order, as expected for a
hash map). The Solution arm's
`sort_by(|a, b| b.0.cmp(a.0))`
sorts `(y, x)` tuples descending by
`y` directly, and `Vec.contains`
covers the picked-`x` check. No
diagnostics were emitted by any arm
under `karac check`.

All three arms print the same 3
lines: the two examples above plus
three distinct `x` summing plainly
(60), one `x` repeated (-1), two
indices (-1), the empty input (-1),
a lone index (-1), a repeated `x`
keeping only its best `y` (103),
the two largest `y` sharing an `x`
so only one counts (102), tied `y`
values (15), four distinct `x`
taking the top three bests (90),
the constraint caps (3000000), a
later larger `y` replacing an
earlier best for two `x` values
(22), three tied bests of 9 (27),
one huge `y` beside two 1s
(1000002), and a dominant repeated
`x` whose runner-up `y` values must
not leak in (143), in order:
`14 -1 60 -1 -1 -1 -1 103 102 15 90
3000000 22 27 1000002 143`; a big
case sized for the brute arm's
triple loop -- a distinct-count
sweep at length 60 (`x` cycling
over 1, 2, 3, 4, 5, 10, 20 and 40
distinct values), one repeated `x`
at lengths 0, 1, 2, 3, 4, 5, 10, 30
and 60, a two-distinct-`x`
length-50 array and the same array
with a third distinct `x` planted
at four positions, and twenty
length-30 five-distinct-`x`
patterns, folding every answer
(`big case: checksum 213525506`);
and 1000 random cases from the LCG
(seed `3572`: length 1..12, small
for the brute arm, a per-case
`x`-modulus of 2..4 so some cases
have fewer than three distinct `x`,
`y` in 1..50) (`1000 random cases:
checksum 372197657`). Every
checksum folds as `check = (check *
131 + got + 1) % 1000000007` (the
+1 keeps the `-1` answer's
contribution nonnegative: `-1`
folds in as 0). `max_y_sum.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a copy of the `(x, y)` pairs
is sorted by `x` ascending and,
within one `x`, `y` descending, and
the first `y` of each `x` group is
that `x`'s best; the answer is the
sum of the three largest group
bests, or `-1` with fewer than
three groups. No Map (the star
arm), no descending-`y` greedy scan
(the Solution arm), no triple loop
(the brute arm). 1000 random cases
from the LCG (seed `3572`, the same
generation as the harness), plus an
exhaustive sweep of every input of
length at most 5 over four `(x, y)`
options (two `y` values for `x = 1`,
so the per-`x` best matters, and
one each for `x = 2` and `x = 3`)
and the structured big-case
families, each checked against the
oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the grouping oracle |
| P2 | the answer is -1 or a sum of three y values, between 3 and three times the largest y |
| P3 | the answer is -1 exactly when fewer than three distinct x values occur |
| P4 | the answer never beats the three largest y values overall; below three indices it is -1 |
| P5 | reversing both arrays preserves the answer |
| P6 | appending a duplicate of the first element preserves the answer |
| P7 | appending (x[0], 1) preserves the answer |
| P8 | doubling every y doubles a real answer and keeps -1 at -1 |
| P9 | shifting every x by 1000 preserves the answer |
| P10 | the two examples, on every arm |
| P11 | each generated case is in the harness domain: equal lengths 1..12, x in 1..4, y in 1..50 |
| P12 | the arms agree with each other |
| P13 | appending a brand-new x with y = 1000000 jumps the answer past 1000000 (by at most twice the largest y) when at least two distinct x already occur, and stays -1 otherwise |
| P14 | dropping every element with x equal to x[0] never raises the answer, and a -1 stays -1 |
| P15 | every input of length at most 5 over four (x, y) options and the structured big-case families, all arms against the oracle |

All 26,221 checks pass: `1000
cases: checksum 372197657, 26221
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness, and
matches the harness random checksum.

## Benchmarks

The bench runs the ★ arm on 200
cases of length 100000 generated in
the loop from the LCG (seed
`3572`): each index draws `x` in
1..1000 first, then `y` in
1..1000000, so about 1000 distinct
`x` values per case and the Map
does the work -- 20 million indices
per run. Generation is inside the
timed region for every
implementation, and the checksum
folds in every answer as in the
harness. Every implementation
prints `200 cases: checksum
275040925`; that sink was verified
on the Rust mirror (`rustc -O`), the
C mirror (`clang -O3`, a small
open-addressing table standing in
for the Map) and the Python mirror,
and `bench.sh` (generated by the
parent) checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. The Go
mirror is untested, no Go toolchain
on this VM.

BENCHTAB

Measured by hand under the build lock (load about 1.4-4.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 1005 ms, Rust 1154 ms (1158 ms overflow-checks), C 173 ms, Python 22177 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
