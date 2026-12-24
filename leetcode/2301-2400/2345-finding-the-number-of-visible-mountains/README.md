# 2345. Finding the Number of Visible Mountains

You are given a **0-indexed** 2D integer array `peaks` where
`peaks[i] = [xi, yi]` states that mountain `i` has a peak at
coordinates `(xi, yi)`. A mountain can be described as a
right-angled isosceles triangle, with its base along the
`x`-axis and a right angle at its peak. More formally, the
gradients of ascending and descending the mountain are `1` and
`-1` respectively.

A mountain is considered **visible** if its peak does not lie
within another mountain (including the border of other
mountains).

Return *the number of visible mountains*.

```
peaks = [[2,2],[6,3],[5,4]]  ->  2
peaks = [[1,3],[1,3]]        ->  0
```

Constraints: `1 <= peaks.length <= 10^5`, each `peaks[i]` has
length 2, and `1 <= xi, yi <= 10^5`.

In the first example mountain 1's peak `(6, 3)` lies exactly on
the descending side of mountain 2, so it is hidden; the other
two are visible. In the second the two mountains are identical,
each peak lies within the other, and neither is visible.

The whole problem is one change of coordinates. A peak
`(x, y)` is the apex of a triangle whose base runs along
`y = 0` from `x - y` to `x + y`, so each mountain is the
interval `[x - y, x + y]`, and one mountain hides another
exactly when its interval contains the other's -- boundary
included, which is what makes identical mountains hide each
other and a peak on a slope count as hidden. (Left edges can
be negative: `x - y` reaches `1 - 10^5`.) After that it is a
containment sweep, and the only care needed is duplicates: a
mountain hidden by its twin still hides whatever is inside it,
so duplicate intervals must feed the sweep even though they
are never counted.

Each arm is `fn visible_mountains(peaks: Vec[Vec[i64]]) -> i64`
(the solution arm as `Solution.visible_mountains`; the brute
arm as `visible_mountains_brute`). The empty array, outside
the stated constraints, returns 0 in all three arms so they
agree on it too.

## Approaches

| file | mechanism |
|---|---|
| `visible_mountains.kara` ★ | intervals stored as `(left, -right)` so a plain tuple sort orders by left edge ascending, right edge descending; a stack of the right edges that reached furthest so far decides -- visible exactly when the right edge beats the stack top and the interval is not one of a duplicate pair. O(n log n) |
| `visible_mountains_solution.kara` | the Solution template's arm, sweeping from the other end: intervals as `(-right, left)`, sorted by right edge descending, left edge ascending; visible exactly when the left edge starts strictly left of the smallest left edge seen so far and the interval has no twin next to it |
| `visible_mountains_brute.kara` | no intervals: for every ordered pair, the height of mountain `j` above `xi` is `yj - |xi - xj|`, and peak `i` is hidden when some other mountain reaches at least `yi` there, the statement read literally. O(n^2) |
| `differential.kara` | the three arms against a pairwise interval-containment oracle, seven more properties |

Probing notes: the idiom is complete as written -- tuple
intervals in a `Vec[(i64, i64)]` built by
`peaks.iter().map(|p| (p[0] - p[1], -(p[0] + p[1]))).collect()`,
a plain `sort()` giving the two-key order through the negated
second component, tuple equality for spotting duplicates, and
`(a - b).abs()` in the brute arm all work with no workaround.
No language gaps found.

The three arms print the same 3 lines: the examples above plus
disjoint unit mountains, a single peak, one mountain inside
another, shared left edges, shared right edges, overlapping
but neither containing, the first example with its big
mountain duplicated, peaks at the `10^5` constraint corners
twice, a peak on the ascending slope, identical twins beside a
disjoint mountain, four unit mountains touching at base
endpoints, and the empty array
(`2 0 3 1 1 1 1 2 1 1 1 1 1 4 0`); every sequence of 1..4
peaks with `x` and `y` in 1..3 enumerated in base 9, so
duplicates, shared edges and boundary peaks decide most cases
(`big sweep: 7380 combos, 9660 visible in all, checksum
733740189`); and 2000 random cases from the LCG (1..12 peaks,
`x` and `y` in 1..10) (`2000 random cases: 4203 visible in
all, checksum 383485265`). Every checksum folds in the answer
via `(check * 131 + got) % 1000000007`.
`visible_mountains.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
pairwise interval-containment oracle. 1500 random cases from
the harness recipe. The oracle is a different formulation from
the brute arm's height-at-`xi` test, so P1 also checks the two
readings of the geometry against each other.

| | property |
|---|---|
| P1 | the three arms equal the pairwise containment oracle |
| P2 | reversing the order of the peaks changes nothing |
| P3 | sliding every mountain sideways by a constant changes nothing |
| P4 | doubling both coordinates of every peak changes nothing |
| P5 | duplicating every peak hides every mountain: 0 |
| P6 | adding one mountain tall enough to contain them all leaves exactly 1 visible |
| P7 | bounds `0..n`, and all visible exactly when no interval contains another |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 374630152,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 cases of 5000 peaks from the
LCG (`x` and `y` in 1..20000). Every implementation prints
`100 cases of 5000 peaks: checksum 179208386`.

BENCHTAB

Measured by hand under the build lock (load average about
1.7-2.1 from sibling kata work; whole-process times, one
warmup run then medians of 5, mins in parentheses): Kāra
59.9 ms (min 53.0 ms), Rust 55.6 ms (min 51.7 ms), C 105.4 ms
(min 100.2 ms; its sort is `qsort` through a comparator
function pointer where the others inline the tuple
comparison), and Python 1169 ms (min 1021 ms, median of 3).
The Go mirror is written but untested -- no Go toolchain on
this machine.
