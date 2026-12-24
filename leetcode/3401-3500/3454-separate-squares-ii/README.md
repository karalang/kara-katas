# 3454. Separate Squares II

Given a 2D integer array `squares`, where each
`squares[i] = [x_i, y_i, l_i]` is the bottom-left corner and
side length of a square parallel to the x-axis, find the
**minimum** y-coordinate of a horizontal line such that the
total area covered by the squares above the line equals the
total area below it. Squares may overlap, and overlapping
areas are counted only once. Answers within `10^-5` of the
actual answer are accepted.

```
squares = [[0,0,1],[2,2,1]]   ->  1.00000
squares = [[0,0,2],[1,1,1]]   ->  1.00000
```

**Constraints:** `1 <= squares.length <= 5 * 10^4`;
`squares[i].length == 3`; `0 <= x_i, y_i <= 10^9`;
`1 <= l_i <= 10^9`; the total area of all the squares does
not exceed `10^15`. Coordinates and widths are `i64` and the
answer is `f64`: each arm is
`fn separate_squares_ii(squares: Vec[Vec[i64]]) -> f64` (the
solution arm as `Solution.separate_squares_ii`; the brute arm
as `separate_squares_ii_brute`). The minimum-line clause only
bites when half the union area is reached exactly at the top
of a covered band with a gap above it; every arm returns the
bottom of that gap, and the harness exercises it.

## Approaches

| file | mechanism |
|---|---|
| `separate_squares_ii.kara` ★ | sweep line over y-events (add at a square's bottom, remove at its top) with a segment tree over the compressed x-coordinates tracking coverage counts, so the root reports the union width of the active squares; between consecutive event heights that width is constant, each slab's union area is width times height, and a second walk over the recorded slabs interpolates linearly inside the slab where the running area reaches half the total -- exact piecewise, no search |
| `separate_squares_ii_solution.kara` | the Solution template's arm: binary search the height (60 halvings, the bracket's top kept on the at-or-above-half side so the result is the minimum line), where each union-area-below evaluation walks the slabs between consecutive square-edge heights clipped at the candidate line and merges the x-intervals of the squares covering each slab |
| `separate_squares_ii_brute.kara` | literal coordinate-compression grid cells: compressing every edge on both axes cuts the plane into cells wholly inside or outside each square, every cell is tested against every square, covered area is accumulated strip by strip, and the answer is interpolated inside the strip where the running area reaches half |
| `differential.kara` | the three arms against an inclusion-exclusion oracle, eight more properties |

Idiomatic probing notes. The star arm's surface is tuples and
recursion: events are `Vec[(i64, i64, i64, i64)]` and plain
`events.sort()` orders them lexicographically by height;
`xs.sort()` then `xs.dedup()` compresses the coordinates; the
segment-tree update recurses with the two tree arrays as
`mut ref Vec[i64]` and the coordinates as `ref Vec[i64]`,
passed bare at the call sites; slabs destructure in the `for`
head (`for (y0, y1, width) in slabs.iter()`). Floats format
with `f"{x:.5}"`, `(a - b).abs()` and `as f64` / `as i64`
casts work as written, and the checksum's rounded scaled
answer is `(ans * 100000.0 + 0.5) as i64`. The differential's
helpers needed the compiler's ownership guidance, all of it
idiomatic rather than a workaround: moving a row out of
`squares[i]` is rejected, so the oracle binds
`let sq = ref squares[i]`, duplication pushes `sq.clone()`,
reversal collects with `.cloned()`, and the single-square
property passes `[first.clone()]`. The bit test
`(mask / (1 << i)) % 2` also works as written. No feature gap
found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus a single square, two stacked, two side by side, one
nested inside another, a row with a square on top, the
exact-half-at-a-gap case, a partial overlap, a 4-plus-1 area
split, a duplicated square under a separated one, and a
thirds fraction
(`1.00000 1.00000 1.00000 1.00000 0.50000 1.50000 1.50000
1.00000 1.50000 1.25000 1.00000 1.33333`); a big case, 300
squares `(i * 37) % 500, (i * 91) % 500, 1 + (i * 13) % 50`
for `i` in 0..300, plus a constraint-scale pair of side
`10^7` offset by half a side
(`big case: 300 squares -> 266.88930, constraint case ->
7500000.00000`); and 2000 random cases from the LCG (1..10
squares, x and y in 0..8, side in 1..7, so overlaps are
common) (`2000 random cases: checksum 815341138`). The
checksum folds each answer in rounded to five decimals and
scaled by `10^5`, as `check = (check * 131 + got) %
1000000007`. `separate_squares_ii.py` mirrors the ★ arm,
segment tree and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
inclusion-exclusion oracle: every non-empty subset of squares
contributes its intersection rectangle with sign +1 for
odd-sized subsets and -1 for even, so the union area below
any height is a signed sum of clipped rectangle areas, and a
binary search on that area gives the line -- no sweep, no
interval merge, no grid cells. 1500 random cases from the LCG
(1..8 squares, x and y in 0..6, side in 1..5), small enough
for the brute arm's cells and the oracle's subsets.
Comparisons allow `10^-6` of slack, far above the arms'
rounding and far below any real disagreement at these
coordinates.

| | property |
|---|---|
| P1 | the three arms equal the inclusion-exclusion oracle |
| P2 | the answer lies within the squares' vertical span |
| P3 | shifting every square up by 7 shifts the answer by 7 |
| P4 | shifting every square sideways by 11 changes nothing |
| P5 | scaling the whole picture by 3 scales the answer by 3 |
| P6 | duplicating every square changes nothing (overlap counts once) |
| P7 | reversing the order of the squares changes nothing |
| P8 | a single square is halved at its mid-height |
| P9 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum 444338703,
19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 500 random cases from the LCG
(800..1200 squares each, x and y in 0..999, side in 1..200),
folding each case's answer, rounded to five decimals and
scaled by `10^5`, into the checksum. Every implementation
prints `500 random cases: checksum 986457450`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation; at ~1.5 million LCG steps and ~500k squares
per run it is a visible share, but the sweep itself -- two
segment-tree updates per square, each recursing over the
compressed x-coordinates -- is the bulk of the compiled
times, and the compiled implementations cluster accordingly.

BENCHTAB

Measured by hand under the build lock (load average about
6.2 at the start, sibling katas benching on the same VM, so
the medians are soft), one warmup run then medians of 5 runs:
Kara 875 ms, Rust 813 ms (899 ms with overflow checks on), C
1092 ms, and Python 8.5 s (median of 3 -- its segment-tree
update is a recursive Python function called twice per
square). The Go mirror is written but untested -- no Go
toolchain on this machine.
