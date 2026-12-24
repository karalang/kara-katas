# 3446. Sort Matrix by Diagonals

Given an `n x n` square matrix of integers
`grid`, return the matrix such that the diagonals
in the bottom-left triangle (including the middle
diagonal) are sorted in non-increasing order and
the diagonals in the top-right triangle are sorted
in non-decreasing order.

```
grid = [[1,7,3],[9,8,2],[4,5,6]]
  -> [[8,2,3],[9,6,7],[4,5,1]]
grid = [[0,1],[1,2]] -> [[2,1],[1,0]]
grid = [[1]]         -> [[1]]
```

In the first example the main diagonal
`[1, 8, 6]` becomes `[8, 6, 1]`, the other
bottom-left diagonals `[9, 5]` and `[4]` are
already in order, and the top-right diagonal
`[7, 2]` becomes `[2, 7]` (`[3]` is unchanged).
In the second, `[0, 2]` becomes `[2, 0]`. A
single element is already in order.

**Constraints:** `grid.length == grid[i].length
== n`; `1 <= n <= 10`; `-10^5 <= grid[i][j] <=
10^5`. Each arm is
`fn sort_matrix_by_diagonals(grid: Vec[Vec[i64]])
-> Vec[Vec[i64]]` (the solution arm as
`Solution.sort_matrix_by_diagonals`; the brute arm
as `sort_matrix_by_diagonals_brute`). Outside the
constraints, an empty or non-square grid is
returned unchanged on all three arms.

A cell `(i, j)` lies on diagonal `d = i - j`.
The sign of `d` is the whole problem: `d >= 0`
is the bottom-left triangle including the main
diagonal, read top to bottom in non-increasing
order, and `d < 0` is the top-right triangle, in
non-decreasing order. Diagonals are independent
-- sorting one never touches another's cells --
so each arm is a different way of sorting every
diagonal in its direction while keeping every
value on its own diagonal.

## Approaches

| file | mechanism |
|---|---|
| `sort_matrix_by_diagonals.kara` ★ | group by diagonal: for each `d` in `1-n .. n`, collect the diagonal's cells stepping `(+1, +1)` from its first cell, sort the collected `Vec` with the standard library (`sort()` for `d < 0`, `sort_by(\|a, b\| b.cmp(a))` for `d >= 0`), and scatter it back along the same cells. `O(n^2 log n)` time, `O(n)` extra space |
| `sort_matrix_by_diagonals_solution.kara` | the Solution template's arm: in-place selection sort along each diagonal -- repeatedly scan the not-yet-placed tail for the extremum that belongs next (maximum for `d >= 0`, minimum for `d < 0`) and swap it into place. No diagonal is copied out. `O(n^3)` comparisons, `O(1)` extra space beyond the output copy |
| `sort_matrix_by_diagonals_brute.kara` | the literal definition by adjacent swaps: pass over every neighbouring diagonal pair `(i, j)` / `(i+1, j+1)`, swapping any pair that violates its triangle's order, and repeat whole passes until a pass swaps nothing. Each swap strictly reduces the out-of-order adjacent pairs on its diagonal, so this terminates sorted |
| `differential.kara` | the three arms against an insertion-built oracle (below), nine more properties, and fixed example / edge / extreme / empty / non-square cases |

Idiomatic probing notes. The natural forms all
work as written: `Vec[i64].sort()` ascending,
`sort_by(|a, b| b.cmp(a))` descending, nested
indexing and assignment `out[i][j] = v`, a deep
`grid.clone()` (mutating the clone's rows leaves
the original alone), `Vec[Vec[i64]]` equality
with `==`, `Vec.insert(pos, v)` (the oracle),
and `i0.max(j0)`. Two exact diagnostics from
probing, neither a gap: a subtraction comparator
`v.sort_by(|a, b| b - a)` is rejected with error
E0200 ("expected 'Ordering', found 'i64'" /
"expected 'Fn(i64, i64) -> Ordering', found
'Fn(i64, i64) -> i64'") -- the comparator must
return an `Ordering`, hence `b.cmp(a)`; and
returning the parameter itself in the
non-square guard, `return grid;`, is rejected
with error E0200 ("cannot give away parameter
`grid`: a bare parameter borrows ... Take it by
value with `grid: own Vec[Vec[i64]]`, or hand on
a copy with `.clone()`"), so the arms return
`grid.clone()`. No language gaps found.
`karac fmt` is applied to all five `.kara`
files.

All three arms print the same 3 lines: the three
examples above plus an already-in-order matrix
with negatives (`[[-1,-5],[3,-2]]`), an
already-sorted 3x3 (`[[9,1,2],[8,5,3],[7,6,1]]`),
a reverse-ordered 3x3 (`[[1,9,8],[2,3,7],
[4,5,6]]`), duplicates
(`[[2,2,1],[2,2,2],[1,2,2]]`), a descending
matrix (`[[5,4,3],[2,1,0],[-1,-2,-3]]`), a 4x4
with negatives, the extreme values
(`[[-100000,100000],[100000,-100000]]`), the
empty matrix and a non-square one
(`[[1,2,3],[4,5]]`, returned unchanged); a big
case at the constraint maximum, 10x10 with
`grid[i][j] = (i * 37 + j * 91 + 13) % 200001 -
100000` spanning the full value range, folded
into a checksum; and 2000 random cases from the
LCG (`n = 1..10`, values `-20..20`, so duplicates
and both triangles at every size occur). The
checksum folds each output cell in row-major as
`check = (check * 131 + cell + 100000) %
1000000007` (the offset keeps the folded value
nonnegative under the constraints).

```
[[8, 2, 3], [9, 6, 7], [4, 5, 1]] | [[2, 1], [1, 0]] | [[1]] | [[-1, -5], [3, -2]] | [[9, 1, 2], [8, 5, 3], [7, 6, 1]] | [[6, 7, 8], [5, 3, 9], [4, 2, 1]] | [[2, 2, 1], [2, 2, 2], [1, 2, 2]] | [[5, 0, 3], [2, 1, 4], [-1, -2, -3]] | [[4, -5, 6, 0], [9, 4, -3, 7], [1, 8, 3, -2], [0, -7, 5, 2]] | [[-100000, 100000], [100000, -100000]] | [] | [[1, 2, 3], [4, 5]]
big case: 10x10, checksum 470034141
2000 random cases: checksum 116431412
```

`sort_matrix_by_diagonals.py` mirrors the ★ arm
(group by diagonal, library sort, write back)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an oracle that shares no mechanism with
them: for each diagonal it inserts the values
one at a time into a fresh list, each at the
first position that keeps the list in the
diagonal's required order, then writes the list
back. So the library sort, the in-place
selection and the adjacent-swap definition are
all checked against insertion construction.
1500 random cases from the LCG (`n = 1..8`,
values `-9..9`, duplicates common), plus fixed
example, already-sorted, reverse-ordered,
duplicate, negative, 4x4, extreme-value, empty
and non-square cases on all three arms and the
oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the insertion oracle |
| P2 | every diagonal is in its required order |
| P3 | no value left its diagonal: per-diagonal sum and sum of squares preserved |
| P4 | idempotent: sorting a sorted matrix changes nothing |
| P5 | shifting every value by a constant shifts the output by the same constant |
| P6 | scaling by a positive factor scales the output |
| P7 | negating reverses each diagonal: the sorted negation is the diagonal-wise reversal of the negated sorted output |
| P8 | each diagonal starts and ends at its extrema, in its triangle's direction |
| P9 | the arms agree |
| P10 | a constant matrix is already sorted |

All 19,548 checks pass: `1500 cases: checksum
812440458, 19548 checks over 3 arms: 0
failures`. The checksum folds in each oracle
output cell, as in the harness.

## Benchmarks

The bench runs the ★ arm on 25 random 160x160
matrices from the LCG (beyond the constraint
maximum `n = 10`, so the sorting dominates),
values `-10000..10000`, folding every output
cell `+ 100000` into the checksum row-major.
Every implementation prints `25 queries:
checksum 811610514`; that sink was verified
identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region
for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 0.7--0.8 with sibling katas
running, so the medians are soft), one warmup
run then medians of 5 runs (Python median of
3): Kara 27 ms, Rust 33 ms, C 67 ms, Python
764 ms. The Go mirror is written but untested
-- no Go toolchain on this machine.
