# 3531. Count Covered Buildings

You are given a positive integer `n`,
representing an `n x n` city, and a 2D
grid `buildings`, where `buildings[i]
= [x, y]` denotes a unique building
located at coordinates `[x, y]`.

A building is **covered** if there is
at least one building in all four
directions: left, right, above, and
below.

Return the number of covered
buildings.

```
n = 3, buildings = [[1,2],[2,2],[3,2],
  [2,1],[2,3]]              -> 1
n = 3, buildings = [[1,1],[1,2],[2,1],
  [2,2]]                    -> 0
n = 5, buildings = [[1,3],[3,2],[3,3],
  [3,5],[5,3]]              -> 1
```

In the first example only `[2,2]` has
a building on every side. In the
second, no building has all four. In
the third, `[3,3]` is covered; every
other building lacks at least one
direction. Here the four directions of
`[x, y]` are read as: same row `x`
with a smaller `y`, same row with a
larger `y`, same column `y` with a
smaller `x`, and same column with a
larger `x` -- the arms are symmetric
in `x` and `y`, so the naming of the
directions does not affect the count.

**Constraints:** `2 <= n <= 10^5`; `1
<= buildings.length <= 10^5`;
`buildings[i] = [x, y]` with `1 <= x,
y <= n`; all coordinates of
`buildings` are unique. Each arm is
`fn count_covered_buildings(n: i64,
buildings: ref Vec[Vec[i64]]) -> i64`
(the solution arm as
`Solution.count_covered_buildings`;
the brute arm as
`count_covered_buildings_brute`),
keeping LeetCode's own method name
(`countCoveredBuildings`) for the
question. The arms also handle the
out-of-constraint empty building list
(answer `0`) and `n = 1`.

## Approaches

A building is covered exactly when it
lies strictly between two buildings in
its row and strictly between two
buildings in its column. Only the
extremes of each row and column can
decide that, but the three arms find
their witnesses three different ways;
only the star arm indexes arrays by
coordinate.

| file | mechanism |
|---|---|
| `count_covered_buildings.kara` ★ | one pass records each row's smallest/largest `y` and each column's smallest/largest `x` in four arrays indexed by coordinate (sentinels `n + 1` and `0` for empty rows/columns), a second pass counts buildings strictly inside both extents; O(n + buildings) time, O(n) space |
| `count_covered_buildings_solution.kara` | the Solution template's arm: buildings are grouped by row and by column in `Map[i64, Vec[i64]]` tables via `entry`/`or_insert`, each group is cloned, sorted, and reduced to its (smallest, largest) pair in an extremes map, and a building counts when it lies strictly inside both of its groups' extremes; no array is sized by `n`; O(buildings log buildings) worst-case time, O(buildings) space |
| `count_covered_buildings_brute.kara` | the statement literally: for each building, scan every other building and record which of the four directions it witnesses; no extents, no grouping, no sorting; O(buildings^2) time, O(1) extra space |
| `differential.kara` | the three arms against an independent oracle (buildings packed into a `Set[i64]`, witnesses found by walking cell by cell in the four directions -- no extents, no grouping, no per-building scan of the list), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written:
`rows.entry(b[0]).or_insert([]).push(b[1])`
grouping into a `Map[i64, Vec[i64]]`,
cloning and sorting each group
(`sorted.sort()`) and inserting its
extremes as a tuple value in a
`Map[i64, (i64, i64)]`, reading them
back as `row_extremes[x].0` / `.1`,
`cells.contains(x * (n + 2) + yy)` on
a `Set[i64]` in the oracle, a tuple
return `(i64, Vec[Vec[i64]])` from the
harness's `random_case` destructured
as `let (n, buildings) = ...`, nested
`Vec[Vec[Vec[i64]]]` case literals,
and `shown.iter().map(|v|
f"{*v}").collect()` to print the
answers. No diagnostic was hit in any
arm, the differential, or the bench,
and no feature gap was hit and no
silent workaround is hidden anywhere.

All three arms print the same 3 lines:
the three examples above plus `n = 1,
[[1,1]]`, `n = 3, [[2,2]]` (alone),
the full `3 x 3` grid (only the
centre), `n = 4,
[[1,2],[3,2],[2,1],[2,3],[2,2],[4,4]]`,
the full `4 x 4` block at rows and
columns `2..5` of an `n = 6` city (its
`2 x 2` interior), a full row and a
full column of an `n = 5` city (no
witnesses across), a cross missing its
larger-`x` arm, a far-apart cross in
an `n = 10` city, `n = 3, []` (out of
constraint), and `n = 3,
[[1,2],[1,1],[1,3],[2,2],[3,2]]` (the
centre lacks row witnesses), in order:
`1 0 1 0 0 1 1 4 0 0 0 1 0 0`; a big
case, 10 cities of `n = 50` with 1000
distinct buildings each drawn by
rejection from the LCG (seed
`1234567`: `x` then `y`, each in
`1..=50`, redrawn while the cell is
taken) (`big case: checksum
803749761`); and 1000 random cases
from the LCG (seed `3531`: `n` in
`2..=8` drawn first, then the building
count in `1..=n*n`, then that many
distinct buildings by the same
rejection draw, the small often-dense
cities making covered buildings
common) (`1000 random cases: checksum
986343701`). The checksum folds in
each answer as `check = (check * 131 +
answer + 1) % 1000000007`.
`count_covered_buildings.py` mirrors
the ★ arm (row/column extent arrays)
with identical generation, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: every building is packed into
a `Set[i64]` as `x * (n + 2) + y`, and
each building's four witnesses are
found by walking cell by cell in each
direction until a building or the city
edge is met. No extents (the star
arm), no grouping or sorting (the
solution arm), no scan of the building
list per building (the brute arm).
1000 random cases from the LCG (seed
`3531`, the same generation as the
harness: `n` in `2..=8`, `1..=n*n`
distinct buildings by rejection).

| | property |
|---|---|
| P1 | the three arms equal the ray-walking oracle |
| P2 | the answer is between 0 and the building count |
| P3 | the answer does not exceed the strictly interior building count |
| P4 | fewer than five buildings cover nothing |
| P5 | reversing the building order changes nothing |
| P6 | transpose, both reflections, and rotation preserve the count |
| P7 | embedding the city shifted inside a larger city changes nothing |
| P8 | adding any missing corner buildings changes nothing |
| P9 | duplicating every building exactly doubles the count |
| P10 | the full `n x n` grid covers exactly `(n - 2)^2` |
| P11 | border-only buildings cover nothing |
| P12 | adding one building never uncovers one; removing one never covers a new one |
| P13 | the empty building list and a single building answer `0` on every arm |
| P14 | the arms agree |

All 27,000 checks pass: `1000 cases:
checksum 986343701, 27000 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 40 cities
of `n = 1000` with 50000 buildings
each, folding each city's covered
count into the checksum. Buildings are
placed by a coprime-step permutation
of the 1000000 cells -- cell `(start +
i * 99991) % 1000000` for `i` in
`0..50000`, with `start` drawn per
city from the LCG (seed `3531`); 99991
is coprime to 1000000, so the cells
are distinct without any deduplication
work in generation. That is 2 million
buildings per run at 5% density, about
50 buildings per row and column, so
most interior buildings are covered
and the count varies with each city's
edge composition. Every implementation
prints `40 cities: checksum
264092706`; that sink was verified on
the Kāra bench under `__mir-run` and
on the Rust, C and Python mirrors, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. Generation is
inside the timed region for every
implementation; it builds the same 2
million two-coordinate buildings the
arm then scans twice, so generation
(allocation-heavy in Kāra, Rust, Go
and Python; flat coordinate arrays in
C) is the same order of work as the
arm itself.

BENCHTAB

Measured by hand under the build lock (load about 1.4, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 95 ms, Rust 172 ms (207 ms overflow-checks), C 13 ms, Python 1.26 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
Go mirror untested, no Go toolchain.
