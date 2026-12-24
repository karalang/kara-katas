# 2510. Check if There is a Path With Equal Number of 0's And 1's

Given a **0-indexed** `m x n` binary matrix `grid`, moving
only down or right from `(0, 0)` to `(m - 1, n - 1)`, return
`true` if some path visits an equal number of zeros and
ones, otherwise `false`.
Constraints: `2 <= m, n <= 100`, `grid[i][j]` is `0` or `1`.

```
grid = [[0,1,0,0],[0,1,0,0],[1,0,1,0]]  ->  true
grid = [[1,1,0],[0,0,1],[1,0,0]]        ->  false
```

In the first, a path such as right, down, right, down,
right visits three `1`s and three `0`s. The second is
`3 x 3`, and that already settles it: every right/down path
visits exactly `m + n - 1` cells, so equal numbers need
that length even and exactly `(m + n - 1) / 2` ones on the
path -- an odd length answers `false` before any cell is
read. What remains is reachability with a count attached:
which numbers of ones can a path to each cell have
collected? The target reaches `99` at the constraint
extreme (`100 x 99` or `99 x 100`), wider than one `i64`
mask, which is the one place the size of the grid bites.
A single row or column, outside the stated constraints,
has one path and is judged the same way in all arms; the
empty grid answers `false`.

The star arm sweeps that reachability question row by row
as bitsets: bit `k` of a cell's mask is set exactly when
some path to the cell has collected `k` ones, the mask
being the union of the masks above and to the left,
shifted left by one when the cell itself holds a `1` and
masked down to `k <= target`. Each mask is two `i64`
words, `lo` for bits `0..63` and `hi` for bits `64..127`,
the shift carrying `lo`'s top bit into `hi`, and one row
of masks suffices. The solution arm asks the same question
top-down: a memoized DFS over `(row, col, ones so far)`,
dead as soon as either count passes the target. The brute
arm enumerates every path and compares the two counts at
the end, with no parity shortcut at all.

Each arm is `fn equal_path(grid: Vec[Vec[i64]]) -> bool`
(the solution arm as `Solution.equal_path`; the brute arm
as `equal_path_brute`).

## Approaches

| file | mechanism |
|---|---|
| `equal_path.kara` ★ | bitset DP over ones counts: one row of two-word masks, each the union of the masks above and to the left, shifted when the cell holds a `1`, masked to `k <= target`; answer is bit `target` at the bottom right. O(m * n) |
| `equal_path_solution.kara` | the Solution template's arm: memoized DFS over `(row, col, ones)`, pruned when either count passes the target, verdicts in a flat `-1/0/1` table. O(m * n * target) states |
| `equal_path_brute.kara` | the definition literally: every right/down path walked carrying its ones and zeros, compared for equality at the bottom right. O(C(m + n - 2, m - 1)) paths, harness keeps grids small |
| `differential.kara` | the three arms against a literal move-sequence oracle (every move bitmask with `m - 1` downs, walked cell by cell), seven more properties |

Probing notes: two gaps, both around bit and iterator
sugar. Kara has no `test_bit` on `i64`, so the star arm
reads its answer bit out as `(mask >> target) & 1 == 1`.
Repro: `x.test_bit(2)` fails `karac check` with
`error[E0236]: no method 'test_bit' on type 'i64'`
(`count_ones` does exist, and the differential oracle
uses it). And `grid.iter().flatten()` fails with
`error[E0200]`, though the error itself names the fix --
`flat_map(|row| row.iter())`, which checks and runs.
Everything else idiomatic works as written: a nested
`Vec[Vec[i64]]` literal passed straight where one is
expected, `Vec.filled(n, 0)` for the DP row and the memo
table (including `Vec.filled(m, Vec.filled(n, 0))` for a
constant grid), recursion taking `grid: ref Vec[Vec[i64]]`
and `memo: mut ref Vec[i64]`, the differential's nested
`map`/`collect` bit-flip, `got as i64` folding a `bool`
into the checksum, and the harness's `map`/`collect`/`join`
shown line. One behaviour the star arm relies on, probed
directly: shifts wrap rather than trap -- `(1 << 62) << 1`
is the `i64` minimum and shifting that left again gives
`0` -- so the two-word mask needs no overflow guard, and
`(src_lo >> 63) & 1` recovers the carried bit even though
the shift is arithmetic. No silent workaround was needed
anywhere; the only gaps are the missing `test_bit` and
`flatten`.

The three arms print the same 3 lines: the examples above
plus constant and checkerboard grids, odd-length shapes,
single rows and columns and singletons, and constructed
single-row/column checkerboards of `128` and `198` cells
(targets `64` and `99`, past one mask word, still one path
for the brute arm) (`1 0 0 0 0 0 1 0 1 0 1 1 0 1 0 0 1 1
1 1 1 0`); every binary grid of shapes `2x2`, `2x3`, `3x2`,
`3x3`, `2x5`, `5x2` and `3x4` (`big sweep: 6800 combos,
5046 true in all, checksum 49561495`); and 2000 random
cases from the LCG (`2..6` rows and columns, binary cells)
(`2000 random cases: 822 true in all, checksum
870779445`). Every checksum folds in the answer, `bool` as
`1`/`0`, via `(check * 131 + got) % 1000000007`.
`equal_path.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal move-sequence oracle. 1500 random cases from the
harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal move-sequence oracle |
| P2 | an odd path length is always `false` |
| P3 | transposing the grid changes nothing |
| P4 | flipping every bit changes nothing |
| P5 | rotating 180 degrees changes nothing |
| P6 | a constant grid is never balanced |
| P7 | a checkerboard is balanced exactly when the path length is even |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 912446314,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random `100 x 99` binary
grids from the LCG -- the constraint extreme, path length
`198` and target `99`, so the mask's `hi` word carries the
answer bit, about 2.0 million cells in all. Every
implementation prints `200 random cases: checksum
379725857`.

BENCHTAB

Measured by hand under the build lock (load average about 1.5; mins in parentheses), medians of 5 runs after warmup, Python 3: Kara 13.4 ms (13.0), Rust 32.4 ms (31.7), C 28.6 ms (28.0), Python 1342 ms -- Kara fastest. Generation is inside the timed region for every implementation.

The Go mirror is written but untested -- no Go toolchain
on this machine.
