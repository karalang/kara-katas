# 3546. Equal Sum Grid Partition I

You are given an `m x n` grid of
positive integers. Make exactly one cut,
either horizontal between two rows or
vertical between two columns, splitting
the grid into two non-empty sections.
Return `true` if the two sections have
equal sums, and `false` otherwise.

```
[[1,4],[2,3]] -> true
[[1,3],[2,4]] -> false
```

In the first example the horizontal cut
between the rows gives sections summing
to 5 and 5. In the second the total is
10, but the only horizontal cut gives 4
and 6 and the only vertical cut gives 3
and 7, so no cut works. A 1-row grid
has only vertical cuts, a 1-column grid
only horizontal ones, and a single cell
has no legal cut at all, since both
sections must be non-empty.

**Constraints:** `m * n <= 10^5`, entries
`1 <= grid[i][j] <= 10^5`, so a section
sum can reach `10^10` and needs i64.
Each arm is `fn can_partition(grid: ref
Vec[Vec[i64]]) -> bool` (the solution
arm as `Solution.can_partition`; the
brute arm as `can_partition_brute`),
keeping LeetCode's own method name
(`canPartition`) for the question.

## Approaches

Equal sections each sum to half the
total, so an odd total is an immediate
`false`, and otherwise the question is
whether some row prefix or column prefix
-- the section above a horizontal cut,
or left of a vertical one -- sums to
exactly half. The three arms look for
that prefix three different ways.

| file | mechanism |
|---|---|
| `can_partition.kara` ★ | total plus running prefixes: one pass for the total (odd answers `false` at once), then a running prefix down the rows and one across the columns, answering `true` the moment a prefix equals half; positive entries make each prefix grow monotonically, so a walk stops once it passes half, and the last row/column is never added, keeping both sections non-empty; O(m * n) time, O(1) extra space |
| `can_partition_solution.kara` | the Solution template's arm: one pass builds the row-sum and column-sum arrays, then every row prefix and column prefix (each excluding the full prefix) goes into a `Set[i64]`, and the answer is whether half the total is in the set; never stops early -- both arrays and the whole set are built whatever the answer; O(m * n) time, O(m + n) extra space |
| `can_partition_brute.kara` | the statement literally: every legal cut in turn, both sections summed from scratch cell by cell, no total, prefix, or parity shortcut shared between cuts; O((m + n) * m * n) |
| `differential.kara` | the three arms against an independent oracle (a 2D prefix-sum table, each cut's section sums read off as rectangle sums), fourteen more properties |

Idiomatic probing notes. Everything
probed worked as written, and no feature
gap was found: `Vec.filled(m, 0)` for
the sum arrays with in-place
`row_sums[i] += grid[i][j]`,
`Set[i64]` with `Set.new()`, `insert`,
and `contains`, nested
`Vec[Vec[Vec[i64]]]` case lists in the
harness, `grid[0][0] += 1` on a nested
vec in the bench, and the harness's
`shown.iter().map(|x| f"{*x}").collect()`.
No silent workaround was needed
anywhere: boolean answers fold into
checksums as explicit 1/0 bits, and the
arms are plain loops over
`grid[i][j]`.

All three arms print the same 3 lines:
the two examples above plus a 1-row
grid cut after two cells, a 1-row odd
total, 1-column grids cut between rows
(one odd), a single cell, all-ones, an
odd total, a vertical-only partition, an
even total with no working cut, a
diagonal-symmetric grid, tens, the value
maximum 100000 in a 1-row true case and
an odd 1-column case, a 1-row grid
whose half is no prefix, four 5s, rows
summing to 4, 6, 10, and a 4x3 all-ones
grid, in order: `1 0 1 0 1 1 0 0 1 0 1 0
1 0 1 0 0 1 1 1`; a big case (40 grids
of 30x40 entries 1..=9 from the LCG,
seed `1234567`, one stream across all
40, every fifth planted by mirroring its
top 15 rows into the bottom 15 so the
cut after row 15 certainly partitions
it, the rest drawn whole) (`big case:
checksum 271986449`); and 1000 random
cases from the LCG (seed `3546`: `m` and
`n` in `1..=6` drawn first, then entries
`1..=3` in row-major order, so 1-row and
1-column grids occur and equal cuts are
common -- 162 of the 1000 answer true)
(`1000 random cases: checksum
900183540`). Every checksum folds the
boolean answer as a bit: `check =
(check * 131 + bit) % 1000000007`.
`can_partition.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle: a
2D prefix-sum table where
`pref[(i + 1) * (n + 1) + (j + 1)]` is
the sum of rows `0..=i`, cols `0..=j`,
and each cut's two section sums are read
off it as rectangle sums. No running
prefix walk (the star arm), no row/column
sum arrays with a prefix set (the
Solution arm), no from-scratch section
summation (the brute arm). 1000 random
cases from the LCG (seed `3546`, the
same generation as the harness).

| | property |
|---|---|
| P1 | the three arms equal the 2D-prefix oracle |
| P2 | an odd total answers `false` |
| P3 | transposing the grid changes nothing |
| P4 | reversing the row order changes nothing |
| P5 | reversing the column order changes nothing |
| P6 | a half-turn (both reversals) changes nothing |
| P7 | scaling every entry by 3 changes nothing |
| P8 | the grid stacked on itself partitions at the seam |
| P9 | the grid joined to itself side by side partitions at the seam |
| P10 | a constant grid of this shape partitions iff `m` or `n` is even |
| P11 | one cell has no legal cut; two equal cells in a row or a column split |
| P12 | the two examples, on every arm |
| P13 | the first row alone agrees with a plain 1D prefix scan of it |
| P14 | the arms agree |
| P15 | a mirrored copy below partitions at the seam |

All 25,000 checks pass: `1000 cases:
checksum 900183540, 25000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as a bit, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 160 grids
of 200x500 generated in the loop from
the LCG (seed `3546`), entries `1..=9`.
Every fourth grid is planted: only its
top 100 rows are drawn and the bottom
100 are those rows mirrored back, so the
horizontal cut after row 100 partitions
it (40 of the 160 answer true, exactly
the planted ones). The other grids are
drawn whole and, if their total is odd,
the corner entry is bumped by 1 --
without that, half of them would answer
`false` on parity alone after a single
pass; with it, every grid runs the full
row and column prefix walks unless a cut
hits half, so the workload is not
early-exit-trivial. Generation is inside
the timed region for every
implementation. The Python mirror
inlines the LCG in its generation loop
and reads row/column sums with the
built-in `sum`, since a per-cell Python
function call would measure interpreter
call overhead rather than the algorithm;
the other mirrors keep the explicit
per-cell loops. Every implementation
prints `160 cases: checksum 105228895`;
that sink was verified on the compiled
Kara bench binary, the Rust mirror, the
C mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go mirrors
before timing. The workload is sized so
the compiled mirrors run in the low
hundreds of milliseconds.

BENCHTAB

Measured by hand under the build lock (load about 3.4, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 179 ms, Rust 198 ms (263 ms overflow-checks), C 122 ms, Python 9.90 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
