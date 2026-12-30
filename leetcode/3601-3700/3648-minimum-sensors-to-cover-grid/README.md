# 3648. Minimum Sensors to Cover Grid

You are given an `n x m` grid and an
integer `k`. A sensor placed on cell
`(r, c)` covers all cells whose Chebyshev
distance from `(r, c)` is at most `k`,
where the Chebyshev distance between
`(r1, c1)` and `(r2, c2)` is
`max(|r1 - r2|, |c1 - c2|)`. Return the
minimum number of sensors required to
cover every cell of the grid.

```
n = 5, m = 5, k = 1 -> 4
n = 2, m = 2, k = 2 -> 1
```

In the first example, sensors at `(0, 3)`,
`(1, 0)`, `(3, 3)` and `(4, 1)` cover the
whole `5 x 5` grid, and no three sensors
do. In the second, with `k = 2` a single
sensor covers the entire `2 x 2` grid
regardless of its position.

**Constraints:** `1 <= n <= 10^3`,
`1 <= m <= 10^3`, `0 <= k <= 10^3`. The
answer is at most `n * m <= 10^6` (at
`k = 0` every cell needs its own sensor)
and at least 1, so it fits comfortably in
an `i64`. Each arm is
`fn min_sensors(n: i64, m: i64, k: i64)
-> i64` (the solution arm as
`Solution.min_sensors`; the brute arm as
`min_sensors_brute`).

The key observation is that one sensor
covers a `(2k + 1) x (2k + 1)` square,
clipped at the edges, so with width
`w = 2k + 1` its reach along either side
is a band of `w` consecutive rows or
columns. The two one-dimensional bounds
multiply: band-start rows `0, w, 2w, ...`
are pairwise more than a sensor's reach
apart (consecutive ones are `2k + 1`
apart, and a sensor covering cells in two
of them would need row reach `k` both
ways), each such row's `m` cells need
their own `ceil(m / w)` sensors since one
sensor covers at most `w` of that row's
cells, and there are `ceil(n / w)`
band-start rows, so at least
`ceil(n / w) * ceil(m / w)` sensors are
necessary. Placing one sensor at the
centre of each cell of that band grid
(centres `k, k + w, k + 2w, ...` clamped
to the last row or column) achieves the
bound, so the product is the answer. The
whole difficulty is the ceiling division:
`(n / w) + 1` overcounts by a band
whenever `w` divides `n` exactly, which is
the `k = 0` case everywhere and the
`(3, 3, 1)`, `(6, 6, 1)` cases in the
harness.

## Approaches

The star arm is the closed form: two
ceiling divisions by `w = 2k + 1` and a
multiply, O(1). The Solution arm never
divides: it constructs the placement,
greedily taking the first uncovered index
along a side, putting a centre `k` past it
(clamped to the last index) and marking
everything up to `centre + k` covered, for
the rows and for the columns separately,
and answers the product of the two centre
counts; its cost is the number of bands,
at most 1000 a side at `k = 0`. The brute
arm is the literal definition: it keeps
the actual `n * m` grid of covered flags
and the actual list of placed sensors,
scans the cells in row-major order, and
whenever a cell is still uncovered places
a sensor `k` rows below and `k` columns
right of it (clamped to the grid) and
marks every cell of its square; the answer
is the length of the sensor list, and its
cost is the grid itself, up to `10^6`
cells at the ceiling. The differential
checks all three against an independent
oracle that counts bands along a side by
repeated subtraction of the width and
multiplies the two counts.

| file | mechanism |
|---|---|
| `min_sensors.kara` ★ | closed form: `n.div_ceil(2k + 1) * m.div_ceil(2k + 1)`; O(1) |
| `min_sensors_solution.kara` | the Solution template's arm: greedy centre placement along each side (first uncovered index, centre `k` past it clamped to the last index, cover to `centre + k`), explicit centre lists, answer the product of their lengths; no division |
| `min_sensors_brute.kara` | literal definition: scan the actual covered-flag grid row-major, place a sensor at the extreme reach of each first uncovered cell, mark its clipped `(2k + 1) x (2k + 1)` square cell by cell through a `Sensor.covers` Chebyshev test, answer the sensor count; cost is the grid, up to `10^6` cells |
| `differential.kara` | the three arms against an independent oracle (bands by repeated subtraction -- no ceiling division, no centre placement, no grid marking), twenty-two properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive small grids (every `n` and `m` in 1..12 with every `k` in 0..6, all arms, with a placement-validity check), large structured cases up to the `10^3` ceiling, and 50 large random cases with `n` and `m` in 1..1000 and `k` in 0..1000 (star and Solution arms; the brute arm's grid there is up to `10^6` cells a case) |

Idiomatic probing notes. `i64.div_ceil`
for the ceiling divisions, a
`Vec[(i64, i64, i64)]` case table with
tuple destructuring both by iteration and
by index, a centre list built by a while
loop with `Vec` push and `len`,
`i64.min`/`i64.max` for clamps and clipped
marking bounds, `i64.abs` composed with
`i64.max` for the Chebyshev distance in a
`Sensor` struct's `impl covers` method,
and `Vec[bool]` filled flags indexed
`r * m + c` were all probed with
`karac check` and runs and work as
written. One diagnostic was met and
followed, not worked around: pushing a
`Sensor` onto the sensor list moved it
before the marking bounds read it
(E0500), and `karac`'s own help names the
fix, `#[derive(Copy, Clone)]` on the
struct, whose fields are all `Copy`; with
the derive the brute arm checks and runs
as written. No gaps (classification:
none).

All three arms print the same 3 lines. The
first line is the two examples (4, 1) plus
extras, in order: `(1, 1, 0)`, a single
cell with no reach; `(1, 1, 1000)`, the
same cell at the `k` ceiling; `(3, 3, 1)`,
exactly one sensor's `3x3` square;
`(4, 3, 1)`, one row past it, so a second
row band; `(6, 6, 1)`, two bands each way;
`(7, 7, 1)`, one past two bands each way,
so three; `(10, 1, 0)` and `(1, 10, 0)`, a
line with `k = 0` needing a sensor per
cell; `(30, 30, 0)`, the same at 900
cells; `(1000, 1000, 1000)`, the whole
constraint ceiling under one sensor;
`(1000, 999, 499)` and `(999, 1000, 499)`,
width 999 bands splitting only the long
side; `(1000, 1000, 333)`, width 667, two
bands each way; `(1000, 1, 0)` and
`(1, 1000, 0)`, a full line at `k = 0`;
`(17, 29, 3)`, width 7, three row bands by
five column bands; and `(100, 7, 2)`,
width 5, twenty by two:
`4 1 1 1 1 2 4 9 10 10 900 1 2 2 4 1000
1000 15 40`; a big case folding the 125
constructed cases with `x`, `y` and `z`
each in 0..4 (`n = 1 + 23x + 7y`,
`m = 1 + 29y + 11z`, `k = 3z + x`, so `n`
reaches 121, `m` reaches 161 and `k`
reaches 16, mixing `k = 0` corners with
wide sensors) (`big case: checksum
915515899`); and 1000 random cases from
the LCG (seed `3648`: each case first
draws a kind in 0..3 -- kind 0 a small
grid, `n, m` in 1..40 and `k` in 0..5;
kind 1 a medium grid, `n, m` in 1..200 and
`k` in 0..20; kind 2 a tall grid, `n` in
1..1000, `m` in 1..30 and `k` in 0..10;
kind 3 the same transposed -- so every
arm, including the grid-marking brute arm,
stays feasible at at most 40000 cells a
case, while answers reach 30880 and 97 of
the 1000 cases have `k = 0`) (`1000 random
cases: checksum 8511325`). Every checksum
folds an answer as `check = (check * 131 +
ans) % 1000000007`. `min_sensors.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it counts bands along a side by repeated
subtraction -- start with the whole side
remaining, subtract one sensor width
`2k + 1` at a time, count the
subtractions -- and multiplies the row and
column counts, with no ceiling division,
no centre placement and no grid marking.
Cases are 1000 random cases from the LCG
(seed `3648`, the same generation as the
harness), the 125 constructed cases, the
structured harness cases, exhaustive small
grids (every `n` and `m` in 1..12 with
every `k` in 0..6, all three arms, plus a
placement-validity check that an explicit
centre grid of the claimed size really
covers every cell), large structured cases
up to the `10^3` ceiling including
`(1000, 1000, 0)`, `(1000, 1000, 1)` and
the `k = 499`/`k = 500` boundary where one
sensor starts to span the whole grid, and
50 large random cases continuing the same
LCG past the harness draws (`n` and `m` in
1..1000, `k` in 0..1000), where the brute
arm does not run because its grid there is
up to `10^6` cells a case. The checksum
folds in each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (where its grid is feasible) |
| P4 | the arms agree with each other |
| P5 | the examples and the one-square boundary, `(5, 5, 1) -> 4`, `(2, 2, 2) -> 1`, `(1, 1, 0) -> 1`, `(3, 3, 1) -> 1`, `(4, 4, 1) -> 4` |
| P6 | bounds: `1 <= ans <= n * m` |
| P7 | symmetry: swapping `n` and `m` keeps the answer |
| P8 | one sensor exactly when one square spans both sides: `ans = 1` iff `n <= 2k + 1` and `m <= 2k + 1` |
| P9 | monotonicity in `n`: a taller grid never needs fewer sensors |
| P10 | monotonicity in `k`: a wider reach never needs more sensors |
| P11 | area lower bound: `ans * (2k + 1)^2 >= n * m` |
| P12 | placement validity on the exhaustive grids: an explicit centre grid of size `ans` covers every cell, by the Chebyshev definition |
| P13 | the star arm is deterministic |
| P14 | each generated case is in the valid domain |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive small grids: every `n, m` in 1..12 and `k` in 0..6, all arms |
| P18 | large structured cases up to `10^3` against the oracle, six answers pinned to known values (`(1000, 1000, 0) -> 1000000` and `(1000, 1000, 1) -> 111556` among them) |
| P19 | 50 large random cases with `n, m` in 1..1000 and `k` in 0..1000, star and Solution arms against the oracle, folding to a pinned checksum |
| P20 | the oracle itself on hand-known values: bands of 1000 at `k = 0` and `k = 499`, and both examples |
| P21 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P22 | single-sensor answers and `k = 0` cases both actually occur among the random cases (9 and 97) |

All 26,305 checks pass: `1000 cases:
checksum 8511325, 26305 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench answers 4000000 queries with the
star arm's closed form, `ceil(n / (2k +
1)) * ceil(m / (2k + 1))`. Queries come
from the LCG seeded `3648`
(`state = (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`): three
draws a query give `n` and `m` in 1..1000
and `k` in 0..1000, the full constraint
box, so both ceiling divisions do real
work on every query and the serial LCG
dependency keeps the loop from vectorizing
away. The sink folds every answer as
`check = (check * 131 + ans) %
1000000007`. Every implementation prints
`4000000 cases: checksum 735955462`; that
sink was verified on the Kara bench source
(`karac check` and `karac run`), the Rust
mirror (`rustc -O`, with and without
overflow checks; signed `div_ceil` is
still unstable in Rust, so its helper
spells the ceiling division out), the C
mirror (`clang -O2`) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-1.9, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 38 ms |
| Rust (`rustc -O`) | 38 ms |
| Rust (`rustc -O`, overflow-checks) | 38 ms |
| C (`clang -O3`) | 38 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.38 s |
