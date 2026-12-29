# 3625. Count Number of
Trapezoids II

You are given a 2D integer array
`points`, where `points[i] =
[xi, yi]` represents the
coordinates of the ith point on
the Cartesian plane. A trapezoid
is a convex quadrilateral with at
least one pair of parallel sides.
Two lines are parallel if and
only if they have the same slope.
Return the number of unique
trapezoids that can be formed by
choosing any four distinct points
from `points`. Parallelograms
count as trapezoids, once.

```
[[-3,2],[3,0],[2,3],[3,2],[2,-3]] = 2
[[0,0],[1,0],[0,1],[2,1]] = 1
```

**Constraints:** `4 <=
points.length <= 500`, `-1000 <=
xi, yi <= 1000`, all points are
pairwise distinct. There is no
modulus: the answer is at most
`C(500, 4)`, about `2.6 * 10^9`,
exact in `i64`. Each arm is `fn
trapezoids_ii(points: ref
Vec[Vec[i64]]) -> i64` (the
solution arm as
`Solution.trapezoids_ii`; the
brute arm as
`trapezoids_ii_brute`). A point
row that is not exactly `[x, y]`,
or a repeated point, is outside
the constraints and answers 0 in
every arm. All arithmetic is
exact integer arithmetic; no
floats anywhere.

## Approaches

Count pairs of segments first.
Every segment has a reduced
direction `(dx, dy) / gcd`,
sign-normalized so `dx > 0`, or
`dx == 0` and `dy > 0`, and a
line invariant `c = dy * x - dx
* y` that is constant exactly on
its supporting line. Pairs of
segments with the same direction
on distinct lines number
`C(total, 2)` summed over
directions minus `C(count, 2)`
summed over `(direction, line)`
groups. Two segments on distinct
parallel lines always form a
trapezoid's parallel sides: the
four endpoints are distinct (a
shared endpoint would fix the
line), no three are collinear (a
collinear triple would put a
point of one line on the other,
so the 3 + 1 and four-collinear
degeneracies never enter), and
each endpoint lies on a
supporting line of the four
points, so the hull is a convex
quadrilateral -- a point inside
the triangle of the other three
is impossible, and a crossing
(bow-tie) listing order is the
same point set. Each trapezoid
is therefore counted once per
pair of parallel sides: once,
except parallelograms, counted
twice. Both fast arms compute
this segment-pair count and then
subtract the parallelograms,
each by a different mechanism.

The star arm groups segments in
four `Map[i64, i64]` tables
keyed by packed integers
(direction, `(direction, line)`,
midpoint sum, `(midpoint,
direction)`). Its parallelogram
correction uses diagonals: the
diagonals of a parallelogram
share a midpoint, and two
segments sharing a midpoint form
a parallelogram unless they are
collinear -- the degenerate case
of four collinear points such as
`(-2, 0), (-1, 0), (1, 0), (2,
0)`, whose diagonal pairs share
the midpoint `(0, 0)`. So
parallelograms are `C(count, 2)`
over midpoint-sum groups minus
`C(count, 2)` over `(midpoint,
direction)` groups. Segments
sharing a midpoint and an
endpoint would be the same
segment, so no counted pair
shares a point.

The Solution arm instead packs
the same keys into four `Vec`
lists, sorts a copy of each, and
reads group sizes off as run
lengths. Its parallelogram
correction uses equal
displacement, not midpoints: two
segments with the same
sign-normalized displacement
vector (the unreduced `dx, dy`)
on distinct lines are opposite
sides of a parallelogram, and
every parallelogram has two such
pairs, one per side direction,
so parallelograms are half of
`C(total, 2)` over displacement
runs minus `C(count, 2)` over
`(displacement, line)` runs; the
subtraction removes equal
collinear segments, and the
halving is exact because the two
side directions of a
non-degenerate parallelogram
differ.

The brute arm is the literal
definition: every quadruple
`i < j < k < l` must have all
four triple cross products
nonzero (no three collinear,
rejecting 3 + 1 and four
collinear) and one of the three
pair splits with both segments
parallel (zero cross product of
the direction vectors). The two
tests together are exactly
"convex quadrilateral with a
parallel pair": if one point lay
inside the triangle of the other
three, a parallel pairing would
put it on the supporting line
through a vertex parallel to the
opposite side, meeting the
triangle only at that vertex.
That is `O(n^4)`, hopeless at
`n = 500`. The differential
checks all three against an
independent oracle that builds
the convex hull of every
quadruple by monotonic chain and
tests opposite hull sides for
parallelism, sharing no
mechanism with any arm.

Packing bounds: reduced
components and midpoint sums lie
in `[-2000, 2000]` (offset by
2000, base 4001), displacement
`dx` in `[0, 2000]` after sign
normalization, and `|c| <=
4000000` (offset by 4000000,
base 8000001), so every packed
key stays below `4001^4 < 2^63`.
Cross products of coordinate
differences stay below `8 *
10^6` in magnitude.

| file | mechanism |
|---|---|
| `trapezoids_ii.kara` ★ | segment pairs on distinct parallel lines via four `Map[i64, i64]` groupings of packed keys (reduced direction, line invariant), minus parallelograms counted by shared midpoint less the collinear `(midpoint, direction)` pairs; expected `O(n^2)` time and space |
| `trapezoids_ii_solution.kara` | the Solution template's arm: the same segment-pair count from sorted packed-key runs, minus parallelograms counted as half the equal-displacement segment pairs on distinct lines; `O(n^2 log n)` time, `O(n^2)` space, deterministic order |
| `trapezoids_ii_brute.kara` | literal definition: every quadruple `i < j < k < l` with no three collinear and a parallel pair split, by exact cross products; `O(n^4)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (monotonic-chain hull of every quadruple, opposite hull sides parallel -- no segment grouping, no midpoint/displacement correction, no pairing test), twenty-one properties in all, plus the structured harness cases, the 60 constructed big grids, exhaustive 3x3-subset and 4x2-subset sweeps, and constraint-scale cases (star and Solution only, against known values) |

Idiomatic probing notes. The
arms reuse the 3623 idioms
(`Map[i64, i64]` counting with
`get(...).unwrap_or(0)`,
`counts.iter()` reading `e.1`,
`Vec[i64]` `sort()` with
run-length scanning,
`Vec[Vec[Vec[i64]]]` harness
cases passed to the `ref`
parameter, `Vec.filled`,
`points[i].clone()`, `(1 <<
cell)` subset decoding) and add
packed-`i64` keys, a Euclid
`gcd_abs` helper, `keys.clone()`
before sorting in the Solution
arm, and fixed-stack hull
construction with `Vec.filled(4,
0)` and index assignment in the
oracle were all probed with
`karac check` and runs and work
as written. No gaps
(classification: none).

All three arms print the same 3
lines. The first line is the
answers of the two examples
above (2, 1) plus extras, in
order: no points, three points,
four collinear, four collinear
with a shared midpoint, three
collinear plus one, a unit
square, a slanted parallelogram,
a non-parallelogram trapezoid, a
quadrilateral with no parallel
pair, a point inside a triangle,
a square listed in crossing
order, the 3x2 and 3x3 grids,
four collinear points under a
parallel pair, corners at the
`+/-1000` coordinate ceiling, a
malformed one-coordinate row,
two rows of four, the
shared-midpoint collinear four
under a parallel pair, a point
inside a trapezoid, and two
stacked parallelograms sharing a
side: `2 1 0 0 0 0 0 1 1 1 0 0 1
9 50 6 1 0 36 6 1 6`; a big case
folding the answers of the 60
grids with levels in 1..10 and
points per level in 1..6 (point
`(j, i)` for `j` below per level
and `i` below levels) (`big
case: checksum 891629956`); and
1000 random cases from the LCG
(seed `3625`: `n` uniform in
4..12, points drawn without
replacement from the 5x4 cell
grid `x` in -2..2, `y` in -1..2,
cell `draw % 20` retrying used
cells) (`1000 random cases:
checksum 781985331`). Every
checksum folds an answer as
`check = (check * 131 + got) %
1000000007`, folding a negative
residue back by adding the
modulus. `trapezoids_ii.py`
mirrors the ★ arm and its output
is byte-identical, verified on
all three Kara arms (`karac
check` and `karac __mir-run`)
against the Python mirror.

## Differential

`differential.kara` holds copies
of the three arms (the shared
`gcd_abs` and `choose2` helpers
included once) and an
independent oracle. The oracle
shares no mechanism with any
arm: it enumerates every
quadruple, builds its convex
hull by monotonic chain popping
collinear turns (so 3 + 1,
four-collinear, and
point-inside-triangle sets have
hull size below four), and
counts the quadruple only when
the hull has four vertices and a
pair of opposite hull sides is
parallel. Cases are 1000 random
cases from the LCG (seed `3625`,
the same generation as the
harness), the 60 constructed big
grids, the structured harness
cases, exhaustive sweeps of
every subset of a 3x3 grid and
of a 4x2 grid, and
constraint-scale cases where
only the star and Solution arms
run against known values (the
25x20 grid at `n = 500`
answering 63639398, two rows of
250 answering 968765625, and 500
collinear points answering 0;
the brute arm and oracle would
test about `2.6 * 10^9`
quadruples at `n = 500`).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 2 and 1, on the star arm |
| P6 | the answer is between 0 and `C(n, 4)` |
| P7 | reversing the point order changes nothing |
| P8 | translating every point by (7, -3) changes nothing |
| P9 | reflecting `x` changes nothing |
| P10 | scaling `y` by 3 (affine) changes nothing |
| P11 | shearing `x` by `y` (affine) changes nothing |
| P12 | rotating 90 degrees changes nothing |
| P13 | each generated case is in the valid domain: rows of length 2, distinct points, coordinates in range |
| P14 | the star arm is deterministic |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 60 constructed big grids, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive: every subset of the 3x3 grid, all three arms against the oracle |
| P18 | exhaustive: every subset of the 4x2 grid, all three arms against the oracle |
| P19 | constraint scale: the 25x20 grid and two rows of 250 at their known values, 500 collinear points answering 0 (star and Solution only) |
| P20 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P21 | zero, positive and above-one answers all actually occur among the random cases |

All 14,025 checks pass: `1000
cases: checksum 781985331, 14025
checks over 3 arms: 0 failures`.
The checksum folds in each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20
queries, each the 25x20 grid of
500 points (the constraint
ceiling), point `(j, i)` for `j`
in 0..25 and `i` in 0..20,
regenerated inside the loop.
Generation is inside the timed
region for every implementation.
Each query answers 63639398. The
sink folds every answer as
`check = (check * 131 + got) %
1000000007`. Every implementation
prints `20 cases: checksum
282733403`; that sink was
verified on the Kara bench
source (`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`, and the
overflow-checks twin), the C
mirror (`cc -O2` and `clang -O3`)
and the Python mirror.
The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds
with `karac build --release`);
the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~1.2-1.6, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 568 ms |
| Rust (`rustc -O`) | 485 ms |
| Rust (`rustc -O`, overflow-checks) | 476 ms |
| C (`clang -O3`) | 176 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 3.61 s |
