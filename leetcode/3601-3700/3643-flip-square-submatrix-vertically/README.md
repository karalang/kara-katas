# 3643. Flip Square Submatrix Vertically

Given an `m x n` integer grid and the
top-left corner `(x, y)` of a `k x k`
submatrix, flip that submatrix vertically:
reverse the order of its rows, leaving its
columns and every cell outside the square
where they are. Return the whole grid.

```
grid = [[1, 2, 3, 4], [5, 6, 7, 8],
        [9, 10, 11, 12], [13, 14, 15, 16]],
x = 1, y = 0, k = 3
-> [[1, 2, 3, 4], [13, 14, 15, 8],
    [9, 10, 11, 12], [5, 6, 7, 16]]

grid = [[3, 4, 2, 3], [2, 3, 4, 2]],
x = 0, y = 2, k = 2
-> [[3, 4, 4, 2], [2, 3, 2, 3]]
```

In the first example the square covers rows
1..3 and columns 0..2, so the segments
`[5, 6, 7]` and `[13, 14, 15]` trade places
while the middle segment `[9, 10, 11]`, the
whole top row and the last column stay put.
In the second the square is the right half,
so `[2, 3]` and `[4, 2]` trade places and
the left half is untouched.

**Constraints:** `1 <= m, n <= 50`, cell
values in `1..100`, and `1 <= k <=
min(m - x, n - y)` (with `x` and `y` inside
the grid), so the square always fits. Each
arm is `fn reverse_submatrix(grid: ref
Vec[Vec[i64]], x: i64, y: i64, k: i64) ->
Vec[Vec[i64]]` (the solution arm as
`Solution.reverse_submatrix`; the brute arm
as `reverse_submatrix_brute`), and no arm
mutates its input.

## Approaches

The star arm clones the grid and walks two
row pointers toward each other inside the
square -- `top` from `x`, `bottom` from
`x + k - 1` -- swapping the two rows'
segments in columns `y..y + k` cell by cell
and stepping both pointers inward until
they meet, so each pair of rows is touched
once and the middle row of an odd `k` is
never touched at all. The Solution arm
commits to no pairing invariant: it copies
the whole `k x k` square out into its own
buffer first, then writes the buffer back
into a clone of the grid in reverse row
order, which is safe because every source
cell is read before any destination cell is
written. The brute arm is the literal
definition: it builds a fresh grid cell by
cell, each inside cell `(i, j)` taking its
value from the mirrored source row
`x + (k - 1 - (i - x))` in the same column
and each outside cell copying itself, with
no clone, no swapping and no buffer. The
differential checks all three against an
independent oracle that rebuilds the grid
row by row, copying outside rows whole and
splicing each inside row from its own left
margin, the mirrored source row's segment
and its own right margin, sharing no
mechanism with any arm.

| file | mechanism |
|---|---|
| `reverse_submatrix.kara` ★ | two row pointers (`top = x`, `bottom = x + k - 1`) walking toward each other on a clone of the grid, swapping the rows' column-`y..y + k` segments cell by cell; `O(k^2)` swaps on top of the `O(m*n)` clone, `O(m*n)` space |
| `reverse_submatrix_solution.kara` | the Solution template's arm: copy the `k x k` square into its own buffer, then write it back into a clone in reverse row order (buffer row `k - 1 - i` lands at grid row `x + i`); `O(m*n + k^2)` time, `O(k^2)` extra space on top of the clone |
| `reverse_submatrix_brute.kara` | literal definition: a fresh grid built cell by cell, each inside cell `(i, j)` read from the mirrored source row `x + (k - 1 - (i - x))`, each outside cell copied; `O(m*n)` time and space, no clone, swap or buffer |
| `differential.kara` | the three arms against an independent oracle (row-by-row rebuild: outside rows copied whole, inside rows spliced from left margin + mirrored segment + right margin -- no row-pair swapping, no square buffer, no per-cell source decision), twenty-seven properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (every 2x2 grid over 1..3 at every valid `(x, y, k)`, and every 3x3 grid over 1..2 at every valid `(x, y, k)` with `k >= 2`), and constraint-scale 50x50 cases against closed-form answers (all three arms run at that scale; each is `O(m*n)` or `O(k^2)` on top of a clone) |

Idiomatic probing notes. `grid.clone()` for
the nested `Vec[Vec[i64]]`, nested indexed
assignment `out[top][j] = ...`, building a
buffer or a fresh grid by pushing freshly
built row `Vec`s, whole-grid equality with
`==`, `Vec.filled` for an all-equal
constraint-scale grid, the oracle's
`grid[i][0..y].to_vec()` left-margin slice,
a `Vec[Vec[Vec[i64]]]` of harness cases with
a parallel `Vec[Vec[i64]]` of `[x, y, k]`
triples indexed in lockstep, `(m - x).min(n
- y)` for the random `k` bound, and a
`random_case` returning the grid while
writing `x`, `y` and `k` through `mut ref`
out-parameters were all probed with `karac
check` and runs and work as written. Moving
a row out of an index (`let tmp = out[0]`)
is rejected with `E_INDEX_MOVE_NON_COPY`,
whose diagnostic itself suggests
`out[0].clone()` or `swap`; that is the
intended move semantics with a helpful
message, not a gap, and the star arm swaps
cells rather than whole rows anyway because
only the segment in columns `y..y + k`
moves. No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples above plus
extras, every output grid flattened
row-major and space-separated in order: a
`k = 1` submatrix in the middle of a 3x3
(identity); a 1x1 grid; a full even flip of
a 2x2; a full odd flip of a 3x3 (middle row
fixed); a `k = 2` square in the bottom-right
corner of a 3x4; a `k = 2` square against
the top edge, offset one column; the value
extremes 100 and 1 in a tall 3x2; a single
row and a single column (`k = 1` is all that
fits); a 3x3 whose top and bottom rows
already match (the flip changes nothing); a
`k = 3` square with a one-cell margin on
every side of a 5x5; a `k = 2` square against
the bottom-left corner of a 4x3; an
all-equal 2x2; and a `k = 2` square in the
top-right corner of a wide 2x5: `1 2 3 4 13
14 15 8 9 10 11 12 5 6 7 16 3 4 4 2 2 3 2 3
1 2 3 4 5 6 7 8 9 42 3 4 1 2 7 8 9 4 5 6 1
2 3 1 2 3 4 5 6 11 12 9 10 7 8 1 5 6 4 2 3
7 8 9 1 100 100 1 50 50 5 6 7 5 6 7 1 2 3 4
5 6 1 2 3 1 2 3 4 5 6 17 18 19 10 11 12 13
14 15 16 7 8 9 20 21 22 23 24 25 1 2 3 4 5 6
10 11 9 7 8 12 7 7 7 7 1 2 3 9 10 6 7 8 4
5`; a big case folding the 125 constructed
cases with `a`, `b` and `c` each in 0..4 (a
4x5 grid with cell `(i, j) = 1 + (a*i + b*j
+ c*(i + j)) % 9`, flipped at `x = a % 2`,
`y = b % 3` with `k = 1 + c % 3`) (`big case:
checksum 259687176`); and 1000 random cases
from the LCG (seed `3643`: each case first
draws a kind; kind 0 draws `m` and `n`
uniform in 1..6 and values uniform in 1..3,
while kind 1 draws `m` and `n` uniform in
1..8 and values uniform in 1..100; then `x`
uniform in `0..m-1`, `y` uniform in
`0..n-1` and `k` uniform in `1..min(m - x,
n - y)`) (`1000 random cases: checksum
297008417`). Every checksum folds every
output cell in row-major order as `check =
(check * 131 + ans) % 1000000007`.
`reverse_submatrix.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it rebuilds
the grid row by row, copying rows outside
the square whole and splicing each inside
row together from its own left margin, the
mirrored source row's segment, and its own
right margin -- no in-place row-pair
swapping, no square buffer written back
reversed, and no per-cell source-index
decision. Cases are 1000 random cases from
the LCG (seed `3643`, the same generation as
the harness), the 125 constructed cases, the
structured harness cases, exhaustive sweeps
(every 2x2 grid over 1..3 at every valid
`(x, y, k)` -- 81 grids, 5 placements each --
and every 3x3 grid over 1..2 at every valid
`(x, y, k)` with `k >= 2` -- 512 grids, 5
placements each), and constraint-scale cases
at 50x50 against closed-form answers, where
all three arms run: the formula grid with
cell `(i, j) = (7i + 13j) % 100 + 1` flipped
whole at `(0, 0, 50)` and offset at `(10, 5,
30)`, each cell checked against the mirrored
formula, an all-equal 50x50, and the 50x1 /
1x50 extremes at `k = 1`.

| | property |
|---|---|
| P1 | the star arm's grid agrees with the oracle |
| P2 | the Solution arm's grid agrees with the oracle |
| P3 | the brute arm's grid agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, on the star arm, against the printed answers |
| P6 | dimensions are preserved |
| P7 | cells outside the square do not move |
| P8 | each inside cell comes from the mirrored source row, same column |
| P9 | flipping twice is the identity (involution) |
| P10 | the multiset of values is preserved (sum and sum of squares) |
| P11 | every column total is preserved, since values only move within their column |
| P12 | a `k = 1` flip is the identity, wherever it sits |
| P13 | the middle row segment of an odd `k` does not move |
| P14 | shifting every value by 7 commutes with the flip |
| P15 | scaling every value by 3 commutes with the flip |
| P16 | relabeling each value `v` to `101 - v` commutes with the flip |
| P17 | the input grid is not mutated by any arm |
| P18 | the star arm is deterministic |
| P19 | flipping, then flipping the inner square one cell in (or a `k = 1` square when there is none), agrees with the oracle composed the same way |
| P20 | the structured harness cases, all arms against the oracle, folding to a fixed value |
| P21 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P22 | exhaustive: every 2x2 grid over 1..3 at every valid `(x, y, k)`, and every 3x3 grid over 1..2 at every valid `(x, y, k)` with `k >= 2`, all three arms against the oracle |
| P23 | constraint scale: the 50x50 formula grid flipped whole and offset against the mirrored closed form, an all-equal 50x50, and 50x1 / 1x50 at `k = 1`, all arms |
| P24 | each generated case is in the valid domain: `m, n` in 1..8, values in 1..100, the square inside the grid |
| P25 | the checksum folded from the oracle's grids is the checksum folded from the star arm's, at the harness random checksum |
| P26 | `k = 1` and `k > 1`, even and odd `k`, and changed and unchanged outcomes all actually occur among the random cases |
| P27 | mirroring the whole grid left-right, flipping the mirrored square at column `n - y - k`, and mirroring back is the original flip |

All 29,183 checks pass: `1000 cases:
checksum 297008417, 29183 checks over 3
arms: 0 failures`. The checksum folds in
every oracle output cell, in row-major
order, as in the harness.

## Benchmarks

The bench runs the ★ arm on 1000 queries,
each a 50x50 grid at the constraint ceiling
(`m = n = 50`, the largest the constraints
allow) generated in the loop from the LCG
seeded `3643` (`state = (state * 1103515245
+ 12345) % 2147483648`, draw `state /
65536`), continuing across queries. Each
query draws 2500 values uniform in 1..100,
inside the constraint range, then flips the
whole grid as the square at `x = y = 0` with
`k = 50`, the largest square that fits, so
the two row pointers swap 25 row pairs of 50
cells on every query; the constraint ceiling
is what caps a single query at 2500 cells,
so the workload repeats it 1000 times.
Generation is inside the timed region for
every implementation. The sink folds every
output cell in row-major order as `check =
(check * 131 + ans) % 1000000007`. Every
implementation prints `1000 cases: checksum
930252039`; that sink was verified on the
Kara bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`),
the C mirror (`clang -O2`; C has no nested
vectors, so its grid is a flat 50x50 array
and the clone is a `memcpy`) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3-2.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 37 ms |
| Rust (`rustc -O`) | 36 ms |
| Rust (`rustc -O`, overflow-checks) | 35 ms |
| C (`clang -O3`) | 31 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.08 s |
