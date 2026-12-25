# 3588. Find Maximum Area of a Triangle

You are given a 2D integer array `coords`
where `coords[i] = [x_i, y_i]` represents the
coordinates of the `i`-th point in the
Cartesian plane, all points unique. Find the
maximum area of a triangle with its three
vertices chosen from the points, such that at
least one side of the triangle is parallel to
the x-axis or the y-axis. Return twice the
maximum area, or `-1` if no such triangle
exists. A triangle of zero area is not valid.

```
coords = [[1,1],[1,2],[3,2],[3,3]] -> 2
coords = [[1,1],[2,2],[3,3]] -> -1
```

In the first example the vertical side from
`[1,1]` to `[1,2]` has length `1` and the
farthest third point horizontally is `2` away
(at `x = 3`), so twice the area is `1 * 2 =
2`; the horizontal side `[1,2]`-`[3,2]` with
a third point `1` away vertically ties it.
In the second, no two points share an `x` or
a `y`, so no side can be axis-parallel and
the answer is `-1`.

**Constraints:** `1 <= n <= 10^5`, `1 <=
coords[i][0], coords[i][1] <= 10^6`, and all
points are unique. Each arm is `fn
max_triangle_area(coords: ref Vec[Vec[i64]])
-> i64` (the solution arm as
`Solution.max_triangle_area`; the brute arm as
`max_triangle_area_brute`). Spans are at most
`10^6 - 1`, so twice the area is at most
`999999^2 = 999998000001`, about `10^12`, and
needs `i64`. Inputs below three points (out
of constraint) answer `-1` in every arm.

## Approaches

Fix the axis-parallel side's line. A vertical
side lies on one `x = const` line: for a
fixed `x` the longest base joins the lowest
and highest points with that `x`, and the
best third point is the one farthest
horizontally from the line, which is always
at the global minimum or maximum `x`. The two
choices are independent -- the third point
has a different `x` from the base, so it is
distinct from both endpoints and the area is
positive exactly when both the span and the
height are -- so each x-group contributes
`(max y - min y) * max(x - min_x, max_x -
x)`, and symmetrically each y-group
contributes `(max x - min x) * max(y -
min_y, max_y - y)` for a horizontal side.
Twice the area is that product, an integer,
and `-1` is returned when no group scores
above zero: either no two points share an
`x` or a `y`, or every axis-parallel pair's
line holds all the points (collinear, zero
area). The star arm groups by `x` and by `y`
in Maps in one pass; the Solution arm sorts
instead; the brute arm enumerates triples
literally, so the differential can check all
three against an independent base-pair
oracle.

| file | mechanism |
|---|---|
| `max_triangle_area.kara` ★ | one pass grouping points by `x` and by `y` in two `Map[i64, (i64, i64)]` tables holding each group's `(min, max)` of the other coordinate, tracking the four global extremes alongside, then scoring every group as span times distance to the farther global extreme on its axis; `O(n)` expected time |
| `max_triangle_area_solution.kara` | the Solution template's arm: the points are copied to `(x, y)` pairs and sorted, grouping each vertical line into a run with `y` ascending whose endpoints are the span and whose sorted ends give the global `x` extremes; the same run scan on the swapped `(y, x)` pairs covers horizontal sides; no hash table; `O(n log n)` time |
| `max_triangle_area_brute.kara` | the statement literally: every triple of points is enumerated in nested loops, counts exactly when two of its points share an `x` or a `y`, and is scored by the literal cross product `\|(x2-x1)(y3-y1) - (x3-x1)(y2-y1)\|`; a zero cross product never beats the initial best of `0`, so collinear triples are invalid; no grouping, no extremes; `O(n^3)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (fix each axis-parallel pair -- not just a group's extreme pair -- as a candidate base and literally scan every remaining point as the third vertex, scoring base times perpendicular distance; no grouping maps, no sorting, no global extremes, no triple enumeration with a cross product), eighteen properties in all, and an exhaustive sweep of every subset of the 3-by-3 grid plus the structured harness cases |

Idiomatic probing notes. The star arm's
group update, `let ex =
by_x.entry(x).or_insert((y, y)); if y < ex.0
{ ex.0 = y; }`, works as written: the entry
handle is a place into the map, so assigning
through its tuple fields mutates the stored
span in place (a probe grouping `(1,5),
(1,2), (3,9), (1,7)` read back `x=1 lo=2
hi=7`). Iterating a map as `for (x, span) in
by_x.iter()` binds `x` by reference (`*x`)
and `span` with `.0`/`.1` fields directly.
Tuples sort lexicographically, so
`Vec[(i64, i64)].sort()` groups by the first
component with the second ascending inside
each run, which is the whole of the Solution
arm's grouping; and `i64` has `.abs()`,
`.min()` and `.max()` methods. No silent
workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the two examples
above (`2`, `-1`) plus extras, in order: a
right triangle with legs `3` and `4`; a wide
horizontal base of `5` under an apex `3` up;
three collinear points on a vertical line and
on a horizontal line (`-1` each -- an
axis-parallel pair exists but every third
point is on its line, so the area is zero);
three points with no shared `x` or `y` at all
(`-1`); a unit right triangle scaled by `2`;
a `2`-by-`2` square; a `10`-by-`1` rectangle;
a tall vertical base of `10` whose best third
point is `3` away, not the nearer interior
point; a vertical base of `3` at `x = 3`
whose farthest third point is to the right;
the constraint ceiling `[[1,1],[1,1000000],
[1000000,1]]` (`999999^2`); a ceiling-tall,
unit-wide triangle; a horizontal base of `2`
with a vertical pair above its middle; a
vertical group of three whose middle point is
irrelevant; a rectangle with an interior
point; a tall base and a wide base tying at
`90`; and two points only (`-1`, below the
constraint floor): `2 -1 12 15 -1 -1 -1 2 4
10 30 9 999998000001 999999 8 32 12 90 -1`;
a big case folding the answer for every
subset of the 3-by-3 grid (512 subsets,
including the empty and singleton ones) (`big
case: checksum 875693555`); and 1000 random
cases from the LCG (seed `3588`: `n` uniform
in `3..10`, unique points drawn with
rejection from the 6-by-6 grid `1..6`, dense
in shared `x` and `y`) (`1000 random cases:
checksum 104450990`). Every checksum folds
each answer as `check = (check * 131 + (got
+ 1) % 1000000007) % 1000000007`, the `+1`
keeping the `-1` answers distinct from a
(never valid) `0`. `max_triangle_area.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it fixes
each axis-parallel pair of points as a
candidate base -- every pair, not just a
group's extreme pair -- and literally scans
every remaining point as the third vertex,
scoring base times perpendicular distance.
No grouping maps, no sorting, no global
extremes, and no enumeration of index triples
with a cross product. Cases are 1000 random
cases from the LCG (seed `3588`, the same
generation as the harness), plus an exhaustive
sweep of every subset of the 3-by-3 grid, the
structured harness cases, short and
degenerate inputs, and ceiling cases, each
checked on all three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `2` and `-1`, on the star arm |
| P6 | bounds: the answer is `-1` or a positive twice-area no larger than the bounding box's span product `(max_x - min_x) * (max_y - min_y)`, and never the invalid `0` |
| P7 | reversing the point order preserves the answer |
| P8 | translating every point by `(+7, +11)` preserves the answer |
| P9 | scaling `x` by `3` and `y` by `2` multiplies a positive answer by `6` and keeps `-1` at `-1` |
| P10 | reflecting `x` to `100 - x` preserves the answer |
| P11 | swapping `x` and `y` preserves the answer, vertical and horizontal sides exchanging roles |
| P12 | appending a point never hurts (every old triangle remains, so the answer can only grow or leave `-1` behind) |
| P13 | no arm mutates the caller's `coords` |
| P14 | each generated case is in the valid domain: `n` in `3..10`, unique points, coordinates in `1..6` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every subset of the 3-by-3 grid, plus the structured cases, all arms against the oracle |
| P17 | fewer than three points, collinear points on either axis, and points with no shared `x` or `y` all answer `-1` |
| P18 | at the ceiling, `[[1,1],[1,1000000],[1000000,1]]` and the full ceiling square answer `999998000001`, and a unit-wide ceiling-tall triangle answers `999999` |

All 14,605 checks pass: `1000 cases: checksum
104450990, 14605 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of `n =
100000` (the constraint ceiling) generated in
the loop: for case `c` and index `i`, `idx =
(i * 7919 + c * 104729) % 1000000` and the
point is `(idx % 1000 + 1, idx / 1000 + 1)`.
`7919` is coprime to `1000000`, so the points
in a case are unique, spread over a
1000-by-1000 grid with about 100 points
sharing each `x` and each `y` -- a dense grid
is what makes the grouping maps and the
span-times-height scoring do real work.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + (got + 1) %
1000000007) % 1000000007`. Every
implementation prints `20 cases: checksum
256913389`; that sink was verified on the
Kara bench source (via `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go mirror is
untested, no Go toolchain. The C mirror
groups with arrays indexed directly by the
coordinate (the bench bounds coordinates to
`1..1000`) over flat `xs`/`ys` arrays, where
the other mirrors hash-group over a list of
per-point lists, so its time is not
like-for-like with the hash-map arms.

BENCHTAB

Measured by hand under the build lock (load
about 4.7-5.3, sibling work on the same VM,
so medians are soft; Kara's runs were bimodal
at 263-417 ms), one warmup then medians of 5
whole-process runs (Python 3): Kara 349 ms,
Rust 216 ms (216 ms overflow-checks), C
24 ms, Python 4681 ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
