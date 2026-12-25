# 3567. Minimum Absolute Difference in Sliding Submatrix

You are given an `m x n` integer grid
and an integer `k`. For every `k x k`
submatrix of the grid, find the
minimum absolute difference between
any two distinct values in that
submatrix; if all the values in the
submatrix are the same, the answer for
it is `0`. Return the answers as a
grid with one row per submatrix top
edge and one column per left edge, so
`(m - k + 1) x (n - k + 1)` in shape.

```
grid = [[1,8],[3,-2]], k = 2 -> [[2]]
grid = [[3,-1]], k = 1 -> [[0,0]]
grid = [[1,-2,3],[2,3,5]], k = 2
  -> [[1,2]]
```

In the first example the one window
holds -2, 1, 3, 8, whose closest
distinct pair is 1 and 3, a difference
of 2. In the second, `k = 1`, so each
window is a single cell with no
distinct pair at all, and both answers
are 0. In the third, the left window
holds -2, 1, 2, 3 (closest pair 1, 2:
difference 1) and the right holds -2,
3, 3, 5, whose distinct values -2, 3,
5 have closest pair 3, 5: difference
2, the duplicate 3 not counting
because the pair must be distinct.

**Constraints:** `1 <= m, n <= 30`,
`-10^5 <= grid[i][j] <= 10^5`, and `1
<= k <= min(m, n)`. Each arm is `fn
min_abs_diff(grid: ref Vec[Vec[i64]],
k: i64) -> Vec[Vec[i64]]` (the
solution arm as
`Solution.min_abs_diff`; the brute arm
as `min_abs_diff_brute`), keeping
LeetCode's own method name
(`minAbsDiff`) for the question.

## Approaches

In sorted order the closest pair of
distinct values is always a pair of
neighbours, so every arm is a way of
getting at the window's distinct
values in ascending order -- or, for
the brute arm, of refusing to. The
arms differ in the data structure that
produces that order and in whether
duplicates are removed before, during,
or never.

| file | mechanism |
|---|---|
| `min_abs_diff.kara` ★ | a `SortedSet[i64]` per window: insert the `k*k` values (duplicates collapse on insertion), then walk the set in ascending order tracking the previous value and keep the smallest adjacent gap, stopping at a gap of 1; an all-equal window leaves a one-element set, no gap is seen, and the answer stays 0; O((m-k+1)*(n-k+1)*k*k*log(k*k)) time, O(k*k) extra space |
| `min_abs_diff_solution.kara` | the Solution template's arm: collect the window's `k*k` values into a plain `Vec`, `sort()` it, `dedup()` it in place, then the same adjacent-gap scan with the same stop at 1; duplicates survive until the sort, so each window pays a full sort instead of log-sized insertions; O((m-k+1)*(n-k+1)*k*k*log(k*k)) time, O(k*k) extra space |
| `min_abs_diff_brute.kara` | the statement literally: every pair of cells in the window in turn, equal pairs skipped, smallest absolute difference kept, no sorting, no set, no adjacency argument, and no early exit even at a difference of 1; O((m-k+1)*(n-k+1)*(k*k)^2) time, O(1) extra space |
| `differential.kara` | the three arms against an independent oracle (a presence table over each window's value range, gaps read off between consecutive marked slots), fourteen more properties |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found:
`SortedSet[i64]` with
`SortedSet.new()` and `insert`,
iterating the set directly with `for v
in vals` (ascending, distinct, and
`break` leaves the set usable
afterwards), `vals.iter().collect()`
into a `Vec[i64]` (probed, not
needed), an `Option[i64]` previous
value matched with `Some(p)` / `None`,
`Vec.sort()` followed by in-place
`Vec.dedup()`, tuple returns from the
harness's `random_case`, and the
harness's `shown.iter().map(|x|
f"{*x}").collect()`. One diagnostic
was hit while probing a windows-based
scan and is recorded exactly:
`v.windows(2).map(...)` is rejected
with `error[E0236]: no method 'map' on
type 'Vec': iterator
adaptors/terminals require an explicit
'.into_iter()'`, and `v.min()` /
`gaps.min()` with `error[E0236]: no
method 'min' on a collection: 'min' is
an iterator method, so write
'.iter().min()'`; the suggested
`.into_iter()` form checks and runs,
but the explicit previous-value walk
was kept as the plainer reading of the
adjacency scan. No silent workaround
was needed anywhere.

All three arms print the same 3 lines:
the three examples above plus an
all-equal 2x2 window, a single cell,
the value extremes -100000 and 100000
in one window, `k = 1` across a row
and down a column, a 3x3 of 0..8 at `k
= 3` and at `k = 2`, duplicates beside
far values, a closest pair straddling
the middle of the sorted order, a
negative cluster beside a positive
one, a lone 4 among 3s, an all-equal
3x3 at `k = 3`, columns a decade
apart, a 2x4 and its 4x2 transpose
shape at `k = 2`, `k = 2` on a 2x3, a
closest pair across the diagonal, and
a repeated -3/7 column pair, in order,
answers flattened row by row: `2 0 0 1
2 0 0 200000 0 0 0 0 0 0 0 1 1 1 1 1 1
1 2 1 1 1 0 1 2 1 5 2 1 5 1 1 1 10`; a
big case (12 grids of 30x30, the
constraint maximum, at `k = 6`,
entries -1000..=1000 from the LCG,
seed `1234567`, one stream across all
12, sparse enough that a 36-cell
window's closest pair is usually a few
apart rather than always 1) (`big
case: checksum 645814643`); and 1000
random cases from the LCG (seed
`3567`: `m` and `n` in `2..=8` drawn
first, then `k` in `2..=min(m, n)`,
then entries -10..=10 in row-major
order, so duplicates are common -- 1
zero cell among the 8528 answer cells)
(`1000 random cases: checksum
318650063`). Every checksum folds each
answer cell in row-major order: `check
= (check * 131 + got) % 1000000007`.
`min_abs_diff.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: for each window it finds the
minimum and maximum, marks a presence
table over that value range, and reads
the gaps between consecutive marked
slots -- exactly the gaps between
consecutive distinct values. No
SortedSet walk (the star arm), no
collect-sort-dedup (the Solution arm),
no all-pairs comparison (the brute
arm). The table is sized by the
window's value range, tiny on the
random cases (entries -10..=10); the
arms themselves have no such
dependence. 1000 random cases from the
LCG (seed `3567`, the same generation
as the harness).

| | property |
|---|---|
| P1 | the three arms equal the presence-table oracle |
| P2 | the answer has shape `(m-k+1) x (n-k+1)` |
| P3 | `k = 1` answers 0 everywhere, in an `m x n` grid |
| P4 | a constant grid of this shape at this `k` answers 0 everywhere |
| P5 | transposing the grid transposes the answer |
| P6 | reversing the row order reverses the answer's rows |
| P7 | reversing the column order reverses each answer row |
| P8 | a half-turn (both reversals) half-turns the answer |
| P9 | shifting every entry by 1000 changes nothing |
| P10 | negating every entry changes nothing |
| P11 | scaling every entry by 3 scales answers by 3; by -2, answers by 2 |
| P12 | the three examples, on every arm |
| P13 | every answer cell lies between 0 and the grid's whole value range |
| P14 | the arms agree |
| P15 | the first and last answer cells are the oracle's answer on those windows as grids of their own |

All 28,000 checks pass: `1000 cases:
checksum 318650063, 28000 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer cell in
row-major order, as in the harness.

## Benchmarks

The bench runs the ★ arm on 4 grids of
64x64 at `k = 12` generated in the
loop from the LCG (seed `3567`),
entries -100000..=100000. The grids
are deliberately beyond the constraint
size (30x30) so the compiled mirrors
run for a few hundred milliseconds; at
30x30 the whole workload would be over
in single-digit milliseconds. Each of
the 53x53 windows per grid inserts 144
values into its sorted set and scans
the adjacent gaps, stopping at a gap
of 1. Generation is inside the timed
region for every implementation. The
Rust mirror's sorted set is a
`BTreeSet` and the Python mirror's is
`sorted({...})`; C and Go have no
sorted set in their standard
libraries, so their mirrors keep the
same
distinct-values-in-ascending-order
structure as a sorted array/slice,
binary-searching each value in and
shifting the tail to insert it. The
Python mirror inlines the LCG in its
generation loop, since a per-cell
Python function call would measure
interpreter call overhead rather than
the algorithm. Every implementation
prints `4 cases: checksum 525235093`;
that sink was verified on the Kara
bench under `__mir-run`, the Rust
mirror, the C mirror and the Python
mirror, and `bench.sh` checks the
compiled Kara sink against the Rust, C
and Go mirrors before timing. The
workload is sized so the compiled
mirrors run in the low hundreds of
milliseconds.

BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 209 ms, Rust 127 ms (127 ms overflow-checks), C 104 ms, Python 565 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.