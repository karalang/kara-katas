# 3453. Separate Squares I

Given squares on a 2D plane, `squares[i] = [xi, yi, li]`
giving the bottom-left corner and side length of an
axis-aligned square, find the minimum `y` of a horizontal
line such that the total area of the squares above the line
equals the total area below it. Areas of overlapping squares
are counted multiple times. Answers within `1e-5` of the
actual answer are accepted.

```
squares = [[0,0,1],[2,2,1]]  ->  1.00000
squares = [[0,0,2],[1,1,1]]  ->  1.16667
```

**Constraints:** `1 <= squares.length <= 5 * 10^4`;
`squares[i].length == 3`; `0 <= xi, yi <= 10^9`;
`1 <= li <= 10^9`; the total area of all squares does not
exceed `10^15`. Because overlaps count with multiplicity,
the `x` coordinates never affect the answer -- only each
square's `y` and side enter any arm. Coordinates and sides
are `i64`, the answer `f64`: each arm is
`fn separate_squares_i(squares: Vec[Vec[i64]]) -> f64` (the
solution arm as `Solution.separate_squares_i`; the brute arm
as `separate_squares_i_brute`).

## Approaches

| file | mechanism |
|---|---|
| `separate_squares_i.kara` ★ | binary search on the line height: the area below a line is a continuous non-decreasing function of its height (each square contributes side times its clamped vertical span under the line), so 60 bisection steps between the lowest bottom edge and the highest top edge pin down the smallest height whose area below reaches half the total, returning the bracket end known to have reached it |
| `separate_squares_i_solution.kara` | the Solution template's arm: sweep the horizontal edges as `(y, delta-width)` events sorted by height; between consecutive event heights the active width is constant and the area below grows linearly, so the half-total crossing is solved exactly inside its segment as `y + (half - below) / width`, with zero-width gap segments stepped over |
| `separate_squares_i_brute.kara` | scan then refine: evaluate the literal area-below sum at every distinct edge height (O(n^2)) to find the first edge at or past the half-total, then bisect that single interval 80 times on the literal area function; no width bookkeeping and no global search range |
| `differential.kara` | the three arms against a literal interpolation oracle, nine more properties |

Idiomatic probing notes. The float surface here is small and
all of it works as written: `f64` `min`/`max` clamp the
span under the line (`(line - y).max(0.0).min(side)`),
`i64 as f64` conversions, tuple events sorted with
`events.sort_by(|a, b| a.0.cmp(b.0))`, plain `edges.sort()`,
and the oracle's `iter().map(...).sum()` over `f64` terms.
Float formatting exists too -- `f"{x:.5}"` prints five
decimals (writing `.5f` is rejected with a diagnostic that
names the `.5` spelling) and `f"{v:05}"` zero-pads -- but
the harness deliberately does not print the float: it rounds
the answer to a scaled integer, `(ans * 100000.0 + 0.500001)
as i64`, and formats that, so every mirror's output is
byte-identical by construction. The extra `0.000001` (1e-11
of the answer) matters: exact 5-decimal ties are common on
small integer inputs (19 of the harness's 2000 random cases
land on one), the sweep arm lands on them exactly, and a
bisection arm can settle a few ulps below one when its area
sum rounds up to the half early; the epsilon makes every
arm round a tie up. In the differential, moving borrowed
`Vec[i64]` items out of an iterator or an index is rejected
with diagnostics that name the fix (`.clone()`, `.cloned()`
before `collect`, `ref squares[0]`), and the code follows
them. No feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus a single square of side 2, a single unit square, two
identical overlapping squares, two unit squares separated by
a gap (the minimum line is the gap's floor, `1.00000`), a
side-3 square with a unit square inside its span, and a
side-2 square floating above a unit square
(`1.00000 1.16667 1.00000 0.50000 1.00000 1.00000 1.50000
5.75000`); a big case, 2000 squares with `x = i % 1000`,
`y = (i * 7919) % 100000`, `side = 1 + i % 97` for `i` in
0..2000 (`big case: 49951.08889`); and 2000 random cases
from the LCG (1..30 squares, `x` and `y` in 0..19, side in
1..10) (`2000 random cases: checksum 710210428`). The
checksum folds each answer's scaled integer in as
`check = (check * 131 + scaled) % 1000000007`.
`separate_squares_i.py` mirrors the ★ arm, bisection and
all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal interpolation oracle: it evaluates the area below
at both ends of every interval between consecutive distinct
edge heights and interpolates linearly inside the first
interval whose top end reaches the half, taking the slope
from those two literal evaluations rather than from any
width bookkeeping. 1500 random cases from the same LCG
generation as the harness, float answers compared to within
`1e-6`.

| | property |
|---|---|
| P1 | the three arms equal the interpolation oracle |
| P2 | the answer lies between the lowest bottom and highest top edge |
| P3 | at the answer, the literal area below is half the total |
| P4 | shifting every square in `x` changes nothing |
| P5 | shifting every square up by 7 shifts the answer by 7 |
| P6 | scaling all coordinates and sides by 3 scales the answer by 3 |
| P7 | duplicating every square leaves the answer unchanged |
| P8 | a single square is split at its mid-height |
| P9 | reversing the square order preserves the answer |
| P10 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 583551849,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random cases from the LCG
(1000..2000 squares each, `x` and `y` in 0..999999, side in
1..1000), folding each answer's scaled integer into the
checksum. Every implementation prints `100 random cases:
checksum 377808748`; that sink was verified identical across
the Kara, Rust, C and Python mirrors. Generation is inside
the timed region for every implementation; the search itself
is 60 area-below passes over each case's squares, so the
compiled implementations cluster together at whole-process
scale.

BENCHTAB

Measured by hand under the build lock (load average about
4.5 at the start, sibling katas benching on the same VM, so
the medians are soft), one warmup run then medians of 5 runs:
Kara 26.2 ms, Rust 26.4 ms (`rustc -O`), C 25.3 ms
(`cc -O2`), and Python 4.59 s (median of 3). The Go mirror
is written but untested -- no Go toolchain on this machine.
