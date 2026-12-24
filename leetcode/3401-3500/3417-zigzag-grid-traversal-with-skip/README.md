# 3417. Zigzag Grid Traversal With Skip

You are given an `m x n` grid of positive integers.
Traverse it in zigzag order: the first row left to
right, the second row right to left, the third left
to right, and so on. Return every alternate cell of
that traversal, starting with the first cell — keep
one, skip one, keep one, skip one.

```
grid = [[1,2],[3,4]]                 ->  [1,4]
grid = [[2,1],[2,1],[2,1]]           ->  [2,1,2]
grid = [[1,2,3],[4,5,6],[7,8,9]]     ->  [1,3,5,7,9]
```

In the first example the zigzag order is
`1, 2, 4, 3`, and keeping the cells at positions
0 and 2 gives `[1, 4]`.

**Constraints:** `2 <= m, n <= 50`;
`1 <= grid[i][j] <= 2500`. Each arm is
`fn zigzag_traversal(grid: Vec[Vec[i64]]) -> Vec[i64]`
(the solution arm as `Solution.zigzag_traversal`; the
brute arm as `zigzag_traversal_brute`). The arms also
handle the out-of-constraint shapes gracefully: no
rows, an empty row, a single row, and a single
column all return the obvious answer (`[]`, `[]`,
the row's even-index cells, the column's even-index
rows).

The answer always has `ceil(m * n / 2)` cells, and
the kept cells are exactly the even positions of the
zigzag order — that one fact is what the three arms
spell three different ways.

## Approaches

| file | mechanism |
|---|---|
| `zigzag_grid_traversal_with_skip.kara` ★ | index arithmetic: kept position `p = 0, 2, 4, ...` sits in row `p / n` at offset `p % n` along that row's direction of travel, so the column is `p % n` on an even row and `n - 1 - (p % n)` on an odd row. `(0..total).step_by(2).map(...)` reads the answer straight out of the grid; no traversal list is ever built. O(m * n) time, O(m * n / 2) for the answer and nothing else |
| `zigzag_grid_traversal_with_skip_solution.kara` | the Solution template's arm: one iterator chain. Rows are enumerated, each odd row is reversed (`row.iter().rev()` collected back into a `Vec`, even rows cloned as they are), the rows are flattened into a single stream with `flat_map` over `into_iter`, and `step_by(2)` keeps every alternate value starting with the first. O(m * n) time, O(m * n) transient space for the cloned/reversed rows |
| `zigzag_grid_traversal_with_skip_brute.kara` | build the whole zigzag order first, literally: even rows pushed left to right, odd rows pushed right to left by counting the column down, then walk that list taking the even indices `0, 2, 4, ...`. The full `m * n` traversal is materialised even though half of it is thrown away. O(m * n) time and space |
| `differential.kara` | the three arms against a walking oracle (a direction flag that flips at each row end, recording every second cell visited), ten more properties, and the degenerate shapes on all three arms |

Idiomatic probing notes. `step_by(2)` works both on
a range (`(0..total).step_by(2)`, the star arm) and
at the end of an iterator chain (the solution arm),
`grid.iter().enumerate()` yields `(i, row)` pairs
that destructure in the closure, and
`row.iter().rev().collect()` reverses a row into a
fresh `Vec`. Vec equality (`a != b` on two
`Vec[i64]`) works, which is what the differential's
`eq_list` relies on. The gaps, all probed: there is
no `.flatten()` over borrowed rows —
`grid.iter().flatten()` gives `error[E0200]:
'flatten' needs items that are themselves iterators
... and 'ref Vec[i64]' is not one: write
'.flat_map(|v| v.iter())' in place of '.flatten()'`;
a `flat_map` closure must return an iterator, not a
collection — returning the reversed `Vec` directly
gives `error[E0200]: trait bound 'OutV: Iterator' is
not satisfied: 'Vec[i64]' is a collection, not an
'Iterator'; iterate it with '.into_iter()'`; and the
two branches of the odd/even choice cannot be
different iterator types — `if i % 2 == 1 {
row.into_iter().rev() } else { row.into_iter() }`
gives `error[E0212]: type mismatch in branches:
expected 'IterRev[VecIntoIter[i64]]', found
'VecIntoIter[i64]'`. That last gap is why the
solution arm materialises each row as a `Vec` first
(reversed or cloned) and only then flattens with
`flat_map(|row| row.into_iter())`, where both
branches have the same type.

All three arms print the same 3 lines: the examples
above plus `[]`, `[[]]`, `[[],[]]`, `[[7]]`,
`[[1,2]]`, `[[1],[2]]`, `[[1,2,3,4]]`,
`[[1],[2],[3],[4]]`, `[[1,2,3],[4,5,6]]`,
`[[1,2],[3,4],[5,6],[7,8]]`, `[[5,4,3,2,1]]`,
`[[1,2,3,4],[5,6,7,8],[9,10,11,12]]`,
`[[10,20],[30,40],[50,60]]`,
`[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]`,
`[[2,2],[2,2]]`, `[[9,8,7],[6,5,4]]`, and
`[[1,2,3,4,5],[6,7,8,9,10]]`, each answer printed in
the same list encoding (`[1,4] [2,1,2] [1,3,5,7,9]
[] [] [] [7] [1] [1] [1,3] [1,3] [1,3,5] [1,4,5,8]
[5,3,1] [1,3,8,6,9,11] [10,40,50] [1,3,5,7,9,11]
[2,2] [9,7,5] [1,3,5,9,7]`); a big case, the
constraint-maximum 50x50 grid holding `1..2500` in
row-major order, folded into a checksum rather than
printed (`big case: len 1250 checksum 943704007`);
and 2000 random cases from the LCG (1..7 rows of
1..7 columns, so the out-of-constraint single
row/column shapes are exercised, values 1..99)
(`2000 random cases: checksum 517192200`). Each
answer is folded in length-first, then value by
value, as `check = (check * 131 + got) % 1000000007`.
`zigzag_grid_traversal_with_skip.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a walking oracle: a cursor at `(0, 0)` with a
direction of `+1` steps cell by cell, flipping
direction and dropping to the next row whenever it
walks off either end, and records every second cell
visited. No arm walks: the star computes kept
positions by division and remainder, the solution
arm chains iterators over reversed rows, and the
brute materialises the order row by row. 1500 random
cases from the LCG (1..6 rows of 1..6 columns, values
1..99), plus the degenerate shapes `[]`, `[[]]`, and
`[[7]]` on the three arms before the loop.

| | property |
|---|---|
| P1 | the three arms equal the walking oracle |
| P2 | exactly `ceil(m * n / 2)` cells are kept |
| P3 | the first cell kept is the top-left corner |
| P4 | kept sum plus skipped sum (the odd zigzag positions) is the grid total exactly |
| P5 | scaling every value by 3 scales every kept value by 3 |
| P6 | adding 1000 to every value adds it to each kept value |
| P7 | a single row keeps its even-index cells |
| P8 | a single column keeps its even-index rows |
| P9 | pre-reversing every odd row turns the zigzag into row-major order: the answer is the even positions of the original grid flattened row by row |
| P10 | when `m * n` is odd the last kept cell is the final zigzag cell; when even, exactly half the cells are kept |
| P11 | the arms agree |

All 21,003 checks pass: `1500 cases: checksum
239340171, 21003 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 60 grids from the LCG,
each 300x300 with values 1..2500 — far beyond the
50x50 constraint maximum, for the bench only, so the
traversal itself is measurable — folding each
answer's length, then each kept value, into the
checksum. Every implementation prints
`60 grids: checksum 610923655`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

No timings have been measured for this kata yet.
The Go mirror is written but untested — no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 1.1-1.5, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 74 ms, Rust 65 ms, C 67 ms, Python 4.10 s. The Go mirror is written but untested -- no Go toolchain on this machine.
