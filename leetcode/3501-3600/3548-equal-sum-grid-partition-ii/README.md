# 3548. Equal Sum Grid Partition II

You are given an `m x n` matrix
`grid` of positive integers.
Determine whether one horizontal or
one vertical cut can split it into
two non-empty sections whose sums
are equal, or can be made equal by
discounting at most one single cell
in total, from either section. If a
cell is discounted, the rest of its
section must remain connected:
every remaining cell reachable from
any other by moving up, down, left
or right through cells of the
section.

```
grid = [[1,4],[2,3]] -> true
grid = [[1,2],[3,4]] -> true
grid = [[1,2,4],[2,3,5]] -> false
grid = [[4,1,8],[3,2,6]] -> false
```

In the first example a horizontal
cut after the first row gives sums
`1 + 4 = 5` and `2 + 3 = 5`. In the
second a vertical cut after the
first column gives `1 + 3 = 4` and
`2 + 4 = 6`, and discounting the
`2` from the right section makes
both sums `4` with the remainder
connected. In the third the
horizontal cut gives `7` and `10`;
discounting the `3` would equalize
the sums but split the bottom
section into `[2]` and `[5]`, and no
other cut works. In the fourth no
valid cut exists.

**Constraints:** `1 <= m, n <=
10^5`, `2 <= m * n <= 10^5`, and
`1 <= grid[i][j] <= 10^5`. Each arm
is `fn can_partition_grid(grid: ref
Vec[Vec[i64]]) -> bool` (the
solution arm as
`Solution.can_partition_grid`; the
brute arm as
`can_partition_grid_brute`),
keeping LeetCode's own method name
(`canPartitionGrid`) for the
question. Section sums fit in
`i64`: the whole grid sums to at
most `10^10`. As a generality the
arms also answer `false` for an
empty grid and for a single cell,
where no cut exists.

## Approaches

Every cut makes both sections
rectangles. Because all values are
positive, an unequal cut can only
be repaired by discounting the
larger section, by exactly the
difference of the sums. Whether a
cell of that value can be removed
while the section stays connected
has a closed characterization for a
rectangle: with at least two rows
and two columns, removing any
single cell leaves the rest
connected; a one-row or one-column
strip of length at least two can
only lose an end cell; and a single
cell can lose nothing, since the
remainder would be empty. The arms
differ in how they find the cuts,
sums and candidate cells.

| file | mechanism |
|---|---|
| `can_partition_grid.kara` ★ | prefix sums swept in both cut directions with a value-frequency `Map` for each side of the cut: moving the cut one row (then one column) transfers that line's cells between the two maps and updates the running side sum, so each cut is tested with exact sums and cell multisets against the removable-cell characterization; O(m * n) expected time, O(m * n) space |
| `can_partition_grid_solution.kara` | the Solution template's arm: symmetry normalization -- only a horizontal cut whose top section is the larger side (or already equal) is ever checked, and the grid, its row reversal, its transpose and the transpose's row reversal cover discounting above, below, left of and right of a cut; per cut the top section is scanned cell by cell for a removable cell of the difference value, no frequency maps; O((m + n) * m * n) time, O(m * n) space |
| `can_partition_grid_brute.kara` | the statement literally: every horizontal and vertical cut is paired with every discount choice (including none), both section sums are recomputed from scratch with the discounted cell left out, and on a match the discounted remainder is checked for connectedness by an explicit depth-first stack walk; no prefix sums, maps or characterization; O((m + n) * (m * n)^2) |
| `differential.kara` | the three arms against an independent literal oracle (each cut paired with each discount choice by cell index, both sections checked non-empty and connected by a breadth-first queue walk over a flat visited array), fourteen more properties, and a sweep of every shape from 1x2 to 5x5 under eight value patterns |

Idiomatic probing notes.
Everything probed worked as
written, and no feature gap or
diagnostic was found: the star arm
passes its frequency maps as
`mut ref Map[i64, i64]` and updates
them with `insert` over
`get(...).unwrap_or(0)`; the
Solution arm builds transposes and
row reversals as fresh
`Vec[Vec[i64]]` values with row
`clone()`; the brute arm walks with
a `Vec[i64]` stack drained by
`while let Some(code) = stack.pop()`
over a `Vec.filled(n, false)`
visited grid. The harness folds
answers through an `iter().map(...)`
collect and `join`, with f-string
checksum lines.

All three arms print the same 3
lines: the four examples above plus
an equal pair (true) and a pair
whose larger side is a single cell
that cannot be discounted away
(false); one-row strips decided by
an equal cut (three of them), by
discounting an end cell (two), and
one false strip; one-column strips,
unequal (false) then discounted at
an end (true); a two-row grid
discounted at a strip end, an equal
2x2, and a 2x2 discounted by its
large corner; a one-row strip whose
needed value sits in the interior
(false); a 4x3 grid whose needed
value is the centre of a 3x3
section, removable because the
section has rows and columns to
spare (true); a 2x2 whose large
corner is not the difference
(false); an equal two-row split, an
equal pair of fives, the all-ones
3x3 (false: every cut differs by a
whole row or column of three, and
no cell is worth three) and an
equal column pair -- in order, with
1 for true: `1 1 0 0 1 0 1 1 1 1 1 0 0 1 1 1 1
0 1 0 1 1 0 1`; a big case sweeping
every shape with both dimensions in
1..=5 except 1x1 under sixteen
value patterns `1 + (3i + 5j + 7v +
ij) % 6`, folding every answer
(`big case: checksum 922571088`);
and 1000 random cases from the LCG
(seed `3548`: dimensions 1..=5
each, a 1x1 draw becoming 1x2 so at
least two cells remain, values
1..=6 row by row, so the brute
arm's enumeration stays feasible)
(`1000 random cases: checksum
732876373`). Every checksum folds
the answer bit as `check = (check *
131 + bit + 1) % 1000000007`.
`can_partition_grid.py` mirrors the
★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: each cut (horizontal or
vertical) is paired with each
discount choice encoded as a single
cell index (or none), both section
sums are totalled cell by cell with
the discounted cell omitted, and on
a match both sections -- the
discounted remainder and the
untouched section alike -- must be
non-empty and connected, checked by
a breadth-first queue walk over a
flat visited array. No prefix sweep
or frequency map (the star arm), no
symmetry variants or position scan
(the Solution arm), and no
depth-first stack walk of only the
discounted section (the brute arm).
1000 random cases from the LCG
(seed `3548`, the same generation
as the harness), plus every shape
with both dimensions in 1..=5
except 1x1 under eight value
patterns, each checked against the
oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | transposing the grid changes nothing |
| P3 | reversing the row order changes nothing |
| P4 | reversing the column order changes nothing |
| P5 | rotating by 180 degrees changes nothing |
| P6 | the four examples, on every arm |
| P7 | an already-equal cut makes the answer true |
| P8 | scaling every value by three changes nothing |
| P9 | each generated case is in the stated domain: dimensions 1..=5, at least two cells, values 1..=6 |
| P10 | the arms agree with each other |
| P11 | a true answer needs a cut that is equal or differs by a cell value in its larger section, connectedness aside |
| P12 | the all-ones grid of the same shape: star arm against the oracle |
| P13 | every shape from 1x2 to 5x5 under eight value patterns, all arms against the oracle |
| P14 | the grid stacked on itself is true by the middle cut |
| P15 | the grid beside itself is true by the middle cut |

All 16,588 checks pass: `1000
cases: checksum 732876373, 16588
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer bit as in the harness.

## Benchmarks

The bench runs the ★ arm on 200
grids of 60x60 cells generated in
the loop from the LCG (seed
`3548`), values 1..100000 drawn row
by row, generation inside the timed
region for every implementation.
Each grid exercises both prefix
sweeps and their frequency maps
over 3600 cells. Every
implementation prints `200 cases:
checksum 682210490`; that sink was
verified on the Kara bench arm
under `karac __mir-run`, the Rust
mirror (plain and
overflow-checks), the C mirror and
the Python mirror, and `bench.sh`
checks the compiled Kara sink
against the Rust, C and Go mirrors
before timing. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 2.2-3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 231 ms, Rust 267 ms (262 ms overflow-checks), C 26 ms, Python 1046 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
