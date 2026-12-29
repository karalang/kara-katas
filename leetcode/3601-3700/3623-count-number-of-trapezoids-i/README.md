# 3623. Count Number of
Trapezoids I

You are given a 2D integer array
`points`, where `points[i] =
[xi, yi]` represents the
coordinates of the ith point on
the Cartesian plane. A horizontal
trapezoid is a convex
quadrilateral with at least one
pair of horizontal sides (i.e.
parallel to the x-axis). Two
lines are parallel if and only if
they have the same slope. Return
the number of unique horizontal
trapezoids that can be formed by
choosing any four distinct points
from `points`. Since the answer
may be very large, return it
modulo `10^9 + 7`.

```
[[1,0],[2,0],[3,0],[2,2],[3,2]] = 3
[[0,0],[1,0],[0,1],[2,1]] = 1
```

In the first example there are
three distinct ways to pick four
points that form a horizontal
trapezoid: `[1,0]`, `[2,0]`,
`[3,2]`, `[2,2]`; `[2,0]`, `[3,0]`,
`[3,2]`, `[2,2]`; and `[1,0]`,
`[3,0]`, `[3,2]`, `[2,2]`. In the
second, there is only one
horizontal trapezoid that can be
formed.

**Constraints:** `4 <=
points.length <= 10^5`, `-10^8 <=
xi, yi <= 10^8`, all points are
pairwise distinct. Each arm is
`fn trapezoids(points: ref
Vec[Vec[i64]]) -> i64` (the
solution arm as
`Solution.trapezoids`; the brute
arm as `trapezoids_brute`). A
point row that is not exactly
`[x, y]` is outside the
constraints and answers 0 in
every arm.

## Approaches

A pair of horizontal sides means
the four points split into two
pairs, each pair on its own
horizontal line: two points at
one `y` and two at a different
`y`. A 2+1+1 or 3+1 split of the
`y` values has only one
horizontal side, not a pair of
sides, and four points on one
level are collinear; neither
counts. So only the `y`
coordinate matters: a level
holding `c` points offers
`C(c, 2) = c * (c - 1) / 2`
horizontal sides, every side on
one level pairs with every side
on any other level, and the
answer is the sum over unordered
pairs of levels of the product of
their side counts, modulo
`10^9 + 7`. The star arm counts
points per level in a `Map` and
walks the levels with `prev`, the
total sides on levels already
seen, adding `pairs * prev` per
level so each pair of levels is
counted exactly once; the `Map`
walk order is unspecified, but
the total is a sum over unordered
level pairs, so the answer does
not depend on it. The Solution
arm instead collects every `y`,
sorts the copy, reads level sizes
off as run lengths, and closes
with the square-of-sum identity
`(S * S - Q) / 2`, where `S` is
the sum of the side counts and
`Q` the sum of their squares, the
division by 2 done as a multiply
by `500000004`, the inverse of 2
modulo the prime `10^9 + 7`. The
brute arm is the literal
definition: every quadruple of
indices is tested against the
three ways to split four points
into two pairs, and counts when
one split has both pairs level
and the two levels distinct --
`O(n^4)`, hopeless at the `10^5`
ceiling. The differential checks
all three against an independent
oracle that enumerates every
horizontal segment (every pair of
points sharing a `y`) and counts
pairs of segments lying on
distinct levels, sharing no
mechanism with any arm. In every
arm `c <= 10^5` keeps `pairs`
near `5 * 10^9` before reduction
and every modular product below
`(10^9 + 7)^2`, well inside
`i64`.

| file | mechanism |
|---|---|
| `trapezoids.kara` ★ | count points per `y` level in a `Map[i64, i64]`, walk levels adding `C(c, 2) * prev` modulo `10^9 + 7` (order-independent total); expected `O(n)` time and space |
| `trapezoids_solution.kara` | the Solution template's arm: sort a copy of the `y` values, run-length level sizes, square-of-sum identity `(S * S - Q) / 2` with the modular inverse of 2; `O(n log n)` time, `O(n)` space, deterministic order |
| `trapezoids_brute.kara` | literal definition: every quadruple `i < j < k < l` tested against the three pair splits, counting a split with both pairs level and distinct levels; `O(n^4)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (enumerate horizontal segments, count segment pairs on distinct levels -- no level counts, no `C(c, 2)`, no sorting, no quadruple test), twenty-two properties in all, plus the structured harness cases, the 60 constructed big grids, exhaustive 3x2-subset and 6-point/3-level sweeps, and constraint-scale cases (star and Solution only, against closed-form values) |

Idiomatic probing notes.
`Map[i64, i64]` with `counts[y] =
counts.get(y).unwrap_or(0) + 1`
and iterating `counts.iter()`
reading `e.1`, `ys.sort()` on a
`Vec[i64]` with run-length
scanning by index, four nested
index loops over `points[i][1]`,
`Vec[Vec[Vec[i64]]]` harness
cases iterated by reference and
passed straight to the `ref`
parameter, `Vec.filled` for the
generator's used array,
`points[i].clone()`, and
`(1 << cell)` subset decoding in
the differential were all probed
with `karac check` and runs and
work as written. No gaps
(classification: none).

All three arms print the same 3
lines. The first line is the
answers of the two examples above
(3, 1) plus extras, in order: no
points, three points, four on one
level, four on distinct levels, a
2+1+1 split, a 3+1 split, a unit
square, 3+3, 4+2, 2+2+2 and
3+2+2 level splits, corners at
the `+/-10^8` coordinate ceiling,
a parallelogram with horizontal
top and bottom, a malformed
one-coordinate row, 5+5, one pair
among singletons, and a 3+2 split
at negative and positive levels:
`3 1 0 0 0 0 0 0 1 9 6 3 7 1 1 0
100 0 3`; a big case folding the
answers of the 60 grids with
levels in 1..10 and points per
level in 1..6 (point `(j, i)` for
`j` below per level and `i` below
levels) (`big case: checksum
919080907`); and 1000 random
cases from the LCG (seed `3623`:
`n` uniform in 4..12, points
drawn without replacement from
the 5x4 cell grid `x` in -2..2,
`y` in -1..2, cell `draw % 20`
retrying used cells) (`1000
random cases: checksum
248669567`). Every checksum folds
an answer as `check = (check *
131 + got) % 1000000007`, folding
a negative residue back by adding
the modulus. `trapezoids.py`
mirrors the ★ arm and its output
is byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no mechanism with any arm:
it enumerates every horizontal
segment (every pair of points
sharing a `y`), then counts pairs
of segments lying on distinct
levels -- no level counts, no
`C(c, 2)`, no sorting, no
quadruple test. Two segments on
distinct levels are automatically
disjoint, so each such segment
pair is one trapezoid. Cases are
1000 random cases from the LCG
(seed `3623`, the same generation
as the harness), the 60
constructed big grids, the
structured harness cases,
exhaustive sweeps of every subset
of a 3x2 grid and every
assignment of 6 points to 3
levels, and constraint-scale
cases where only the star and
Solution arms run against
closed-form values (two levels of
50000 answering `C(50000, 2)^2`
modulo `10^9 + 7`, 1000 levels of
100, one level of 100000, and
100000 distinct levels; the brute
arm would test about `10^19`
quadruples and the oracle about
`10^18` segment pairs at
`n = 10^5`).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 3 and 1, on the star arm |
| P6 | the answer is a residue modulo `10^9 + 7` |
| P7 | reversing the point order changes nothing |
| P8 | translating every point by (7, -3) changes nothing |
| P9 | reflecting `x` changes nothing |
| P10 | scaling `y` by 3 changes nothing |
| P11 | adding a singleton on a fresh level changes nothing |
| P12 | adding a horizontal pair on a fresh level increases the answer by the total segment count |
| P13 | each generated case is in the valid domain: rows of length 2, distinct points, coordinates in range |
| P14 | the star arm is deterministic |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 60 constructed big grids, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive: every subset of the 3x2 grid, all three arms against the oracle |
| P18 | exhaustive: every assignment of 6 points to 3 levels, all three arms against the oracle |
| P19 | constraint scale: two levels of 50000 and 1000 levels of 100 at their closed-form values, one level of 100000 and 100000 distinct levels answering 0 (star and Solution only) |
| P20 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P21 | zero, positive and above-one answers all actually occur among the random cases |
| P22 | scaling `x` by -2 changes nothing |

All 15,042 checks pass: `1000
cases: checksum 248669567, 15042
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20
queries, each 100000 points (the
constraint ceiling) generated in
the loop from the LCG seeded
`3623` (`state = (state *
1103515245 + 12345) %
2147483648`, draw `state /
65536`), continuing across
queries. Point `i` is `[i -
50000, draw % 4096 - 2048]`, one
draw per point, so `x` keeps
points distinct and about 24
points share each of the 4096 `y`
levels. Generation is inside the
timed region for every
implementation. The sink folds
every answer as `check = (check *
131 + got) % 1000000007`. Every
implementation prints `20 cases:
checksum 855373716`; that sink
was verified on the Kara bench
source (`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`, and the
overflow-checks twin), the C
mirror (`cc -O2` and `clang -O3`)
and the Python mirror. The Kara
bench binary is built and
measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds
with `karac build --release`);
the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.6-1.8, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 222 ms |
| Rust (`rustc -O`) | 115 ms |
| Rust (`rustc -O`, overflow-checks) | 118 ms |
| C (`clang -O3`) | 15 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.60 s |
