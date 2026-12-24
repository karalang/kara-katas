# 1924. Erect the Fence II

Given trees at points `[x, y]`, return `[x, y, r]`: the centre
and radius of the smallest circle enclosing every tree (the
minimum enclosing circle). The circle is unique.

```
trees = [[1,1],[2,2],[2,0],[2,4],[3,3],[4,2]]  ->  [2, 2, 2]
trees = [[1,2],[2,2],[4,2]]                    ->  [2.5, 2, 1.5]
```

**Constraints:** at least one tree. LeetCode takes the trees as a
list of `[x, y]` integer pairs (`Vec[Vec[i64]]`-ish) and returns
three doubles; here each arm is
`fn erect_fence_ii(trees: Vec[(f64, f64)]) -> Vec[f64]` (the
solution arm as `Solution.erect_fence_ii`, taking
`own Vec[(f64, f64)]`; the brute arm as `erect_fence_ii_brute`),
so the points are `(f64, f64)` tuples -- a probe of tuple points
in a `Vec`.

The minimum enclosing circle is always determined by two points
(as a diameter) or three points (as a circumcircle), or is a
single point of radius 0. The incremental arms exploit that
directly: scan the points, and when one falls outside the
current circle it must lie on the new boundary, so restart from
it at radius 0; a second outside point forces their diameter
circle; a third forces the circle through all three. For an
obtuse or collinear triple that circle falls back to the
smallest pair-diameter circle containing the third point -- but
an obtuse fallback is taken only when it also contains every
point already settled in the round, since shrinking to the pair
circle could otherwise strand a settled point outside (the
circumcircle then stands). A 1e-9 slack in the inside test
keeps boundary points from re-triggering a restart on rounding
error alone.

## Approaches

| file | mechanism |
|---|---|
| `erect_fence_ii.kara` ★ | deterministic incremental (Welzl-style) nested loops in the given order: outside point -> radius 0 there, second -> diameter circle, third -> circle through the three (pair-circle fallback as above). Expected O(n) on shuffled input, O(n^3) worst case in a bad order |
| `erect_fence_ii_solution.kara` | the Solution template's arm: the same incremental loops on a copy shuffled by a deterministic LCG Fisher-Yates shuffle (seed 1924), so expected-linear behaviour does not depend on input order |
| `erect_fence_ii_brute.kara` | every candidate circle -- singles, pair diameters, triple circumcircles -- keeping the smallest that contains every point (1e-9 slack). O(n^4) |
| `differential.kara` | the three arms against the brute-candidate oracle, six more properties |

The star and solution arms print the same 3 lines: LeetCode's
two examples, a single point, a pair, a right triangle, a
square, and a duplicated point (`[2.00000 2.00000 2.00000];
[2.50000 2.00000 1.50000]; [5.00000 5.00000 0.00000]; [1.00000
0.00000 1.00000]; [1.00000 1.00000 1.41421]; [1.00000 1.00000
1.41421]; [3.00000 3.00000 0.00000]`); 2000 points with integer
coordinates 0..1000 from the LCG seeded 1924 (`2000 points:
[497.50000 511.00000 690.51593] checksum 334528946`); and 2000
random cases of 1 to 12 points with coordinates 0..20 (`2000
random cases: checksum 369037508`). A checksum folds each of
centre-x, centre-y, radius in order as
`check = (check * 131 + round(v * 1000) + 100000) % 1000000007`,
with `round` half-up on these non-negative values; the shuffled
solution arm matches the star arm at that scale on every line.
`erect_fence_ii.py` mirrors the ★ arm with the same formulas in
the same order, and its output is byte-identical. The brute arm
prints the same first line, then 2000 small random cases of 1 to
12 points with coordinates 0..20 from a fresh seed (`2000 small
random cases: checksum 869016061`), since its candidate
enumeration cannot take the 2000-point line.

## Differential

`differential.kara` holds copies of the three arms and an oracle
that collects every candidate circle (singles, pair diameters,
triple circumcircles) and keeps the smallest containing every
point. 1500 random cases of 1 to 12 points with coordinates
0..20, drawn before any arm answers. Agreement is to 1e-6,
compared as integers scaled by 1e6.

| | property |
|---|---|
| P1 | each arm agrees with the oracle (centre and radius) |
| P2 | every point lies inside each arm's circle, 1e-6 slack |
| P3 | no arm's radius beats the oracle's by more than 1e-6 |
| P4 | at least two boundary points, or radius ~0 |
| P5 | translating by (3, -2) shifts the centre by (3, -2), same radius |
| P6 | scaling by 2 doubles centre and radius |
| P7 | the arms agree with each other |

All 24,000 checks pass: `1500 cases: checksum 462363581, 24000
checks over 3 arms: 0 failures` (the checksum folds the
oracle's scaled centre and radius as in the harness).

## Benchmarks

The bench runs the ★ arm on 2000 rounds of 2000 points with
coordinates 0..1000 from the LCG, folding each round's scaled
centre and radius into the checksum. Every implementation
prints `2000 rounds of 2000 points: checksum 392410828`, with
the same formulas in the same operation order in each language
(IEEE double arithmetic throughout; the Go mirror is untested,
no Go toolchain in the authoring environment).

BENCHTAB

Measured by hand under the build lock (1-minute load average about 3.2
at the start and 1.9 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 214 ms, Rust 208 ms (207 ms with overflow checks on),
C 200 ms, and Python 14.35 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
