# 1956. Minimum Time For K Virus Variants to Spread

Given `points`, the starting cells of `n` virus variants (duplicate
points are separate variants), and `k`, each variant spreads to the
orthogonally adjacent cells every day. Return the minimum number of
days until some cell has been reached by at least `k` variants --
equivalently, the minimum over all cells of the k-th smallest
Manhattan distance from the cell to the points.

```
points = [[1,1],[6,1]], k = 2            ->  3
points = [[3,3],[1,2],[9,2]], k = 2      ->  2
points = [[3,3],[1,2],[9,2]], k = 3      ->  4
```

**Constraints:** `1 <= n <= 50`, `1 <= k <= n`, coordinates in
`1..100`. The harness big case uses 50 points in `1..100`; the brute
arm's day-by-day simulation keeps its random cases to 1 to 8 points
with coordinates in `1..10`.

Each arm is `fn min_days_k_variants(points: Vec[Vec[i64]], k: i64)
-> i64` (the solution arm as `Solution.min_days_k_variants`, taking
`own Vec[Vec[i64]]`; the brute arm as `min_days_k_variants_brute`).

## Approaches

| file | mechanism |
|---|---|
| `min_days_k_variants.kara` ★ | enumerate every cell of the points' bounding box, sort the distances to the points in a reused buffer, read the k-th smallest at index `k - 1`, keep the minimum. A cell outside the box clamps coordinate by coordinate into the box without increasing any distance, so an optimal cell lies in the box. O(box · n log n), at most 100×100 cells |
| `min_days_k_variants_solution.kara` | binary search the day between -1 and 198, deciding a day by a rotated-coordinate rectangle sweep: in `(u, v) = (x + y, x - y)` a Manhattan ball is an axis-aligned rectangle and a cell is an integer `(u, v)` of equal parity; only the 2n candidate `u` values `ui - day` and `ui - day + 1` need trying (sliding a shared point left to a rectangle edge, or one past it for parity, keeps it shared), and at a fixed `u` the covering points' v-intervals are swept as +1/-1 events for a k-fold overlap holding a `v` of `u`'s parity. O(log 198 · n² log n) |
| `min_days_k_variants_brute.kara` | simulate the spread day by day, literally: each variant keeps its own visited grid and frontier on the bounding box padded by 3 cells, every day each frontier steps to its unvisited orthogonal neighbours and the per-cell arrival count goes up; the first day some count reaches `k` is the answer. No distance formula anywhere |
| `differential.kara` | the three arms against a k-subset oracle, five more properties |

One language gap shaped the star arm: there is no selection
operation to read the k-th smallest distance without sorting all
`n` -- `select_nth_unstable`, `nth_element` and `partial_sort` are
all `E0236` ("no method ... on type 'Vec'") on a `Vec[i64]`
(probed with `karac check`), so the buffer is fully sorted per cell
and read at index `k - 1`.

The star and solution arms print the same 3 lines: LeetCode's three
examples plus duplicate points with `k = 2`, a single point, two
points two apart, two diagonal neighbours, opposite corners of the
`1..100` square, all four corners with `k = 4`, three collinear
points with `k = 3`, three copies of one point with `k = 3`, and
the collinear three with `k = 2` (`3 2 4 0 0 1 1 99 100 2 0 1`); a
big case of 50 points in `1..100` with `k` drawn from `1..50`
(`big case: 50 points, k 42, 66 days`); and 2000 random cases of 1
to 10 points with coordinates in `1..16` and `k` in `1..n` (`2000
random cases: 593 zero-day, checksum 814257183`).
`min_days_k_variants.py` mirrors the ★ arm, and its output is
byte-identical. The brute arm prints the same first line, then 2000
small random cases of 1 to 8 points with coordinates in `1..10`
(`2000 small random cases: 706 zero-day, checksum 833235798`),
since its day-by-day simulation cannot take the big case.

## Differential

`differential.kara` holds copies of the three arms and a k-subset
oracle: choose the `k` points that arrive first, and for a chosen
subset the best cell is the centre of the smallest enclosing
Manhattan diamond -- in rotated coordinates, the smallest day whose
u- and v-intervals are both nonempty and hold a `u`, `v` of equal
parity (half of each range rounded up, plus one when both intervals
collapse to a single value of opposite parity) -- minimised over
all k-subsets by bitmask enumeration. No cell is ever enumerated.
1500 random cases of 1 to 8 points with coordinates in `1..10`,
`k` in `1..n`.

| | property |
|---|---|
| P1 | the three arms equal the k-subset oracle |
| P2 | translating every point by (+7, +3) changes nothing |
| P3 | a larger `k` never answers sooner |
| P4 | one more variant never answers later |
| P5 | swapping x and y changes nothing |
| P6 | the arms agree |

All 13,500 checks pass: `1500 cases: checksum 234973363, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 rounds of 50 points with coordinates
in `1..100` from the LCG, `k` drawn from `1..50` after each round's
points. Every implementation prints `20 rounds of 50 points:
checksum 827435922`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.6
at the start and 1.6 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 126 ms, Rust 158 ms (157 ms with overflow checks on),
C 380 ms, and Python 1.80 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
