# 2387. Median of a Row Wise Sorted Matrix

Given an `m x n` matrix `grid` containing an **odd** number of
integers where each row is sorted in **non-decreasing** order,
return the **median** of the matrix. You must solve the problem
in less than `O(m * n)` time complexity.

Constraints: `1 <= m, n <= 500`, `m` and `n` are both odd,
`1 <= grid[i][j] <= 10^6`, and each row is sorted in
non-decreasing order.

```
grid = [[1,1,2],[2,3,3],[1,3,4]]  ->  2
grid = [[1,1,3,3,4]]              ->  3
```

The elements of the first in sorted order are
`1,1,1,2,2,3,3,3,4`, whose middle is `2`; the second's are
`1,1,3,3,4`, whose middle is `3`. With `m * n` odd, the median
is the `k`-th smallest element for `k = (m * n + 1) / 2`, and
the star arm finds it without touching every element by binary
searching the *value* instead of a position: the median is the
smallest `x` such that at least `k` elements are `<= x`. That
count is cheap because each row is sorted -- the number of
elements `<= x` in a row is the row's upper bound for `x`, one
binary search per row. The search itself is bracketed for free:
the global minimum must sit in column `0` and the global maximum
in the last column.

Duplicates are where this formulation earns its keep. The count
of elements `<= x` is a step function that jumps at values that
actually occur, so the smallest `x` whose count reaches `k` is
exactly a matrix element -- the `k`-th smallest -- even when a
whole plateau of equal values straddles the middle. Searching
for a count of *exactly* `k`, or counting elements `< x`
instead, breaks precisely on those plateaus.

Each arm is `fn matrix_median(grid: Vec[Vec[i64]]) -> i64` (the
solution arm as `Solution.matrix_median`; the brute arm as
`matrix_median_brute`). The empty matrix, outside the stated
constraints, returns 0 in all three arms so they agree on it
too; the arms also agree on negative values, which the value
search handles because its bracket comes from the grid itself,
not from the constraint range.

## Approaches

| file | mechanism |
|---|---|
| `matrix_median.kara` ★ | binary search the value in `[min of column 0, max of last column]` for the smallest `x` with at least `k` elements `<= x`, counting each row by its upper bound. O(m log n log(max - min)), O(1) extra |
| `matrix_median_solution.kara` | the Solution template's arm: a k-way merge -- a min-heap seeded with each row's first element, take the smallest and advance that row, stop after `k` takes. O(k log m), O(m) extra |
| `matrix_median_brute.kara` | flatten the whole matrix, sort it, take the middle element; the row order is thrown away. O(m n log(m n)) |
| `differential.kara` | the three arms against a counting-definition oracle (the candidate value with fewer than `k` elements below it and at least `k` at or below), seven more properties |

Probing notes: the idiomatic forms all work as written -- a
`PriorityQueue` of `(value, row, col)` tuples pops smallest-first
with tuple order breaking ties, walked with
`while let Some((value, row, col)) = heap.pop()`; `row.sort()`
sorts a harness row in place and `flat.sort()` the brute arm's
flattened list; `grid.clone()` is deep enough that bumping
`bumped[0][n - 1]` leaves the original untouched; nested literals
like `[[1, 1, 2], [2, 3, 3]]` pass straight where a
`Vec[Vec[i64]]` is expected, as do cloned rows in a literal
(`[rows[i].clone(), rows[j].clone(), rows[l].clone()]`); and
`lo.min(...)` / `hi.max(...)` fold the bracket in one pass. No
language gap had to be worked around in any arm.

The three arms print the same 3 lines: the examples above plus
a single `1`, a single `10^6`, a column, a textbook 3x3, an
all-equal matrix, plateaus of `1`s and of `10^6`s straddling the
middle, a matrix with negative values, a single sorted row, a
descending column, a duplicate plateau at the median, another
3x3, and the empty matrix
(`2 3 1 1000000 4 5 7 1 1000000 2 3 3 3 6 0`); every 3x3 matrix
whose rows are non-decreasing triples over `{1, 2, 3}` -- 10
possible rows, 1000 matrices (`big sweep: 1000 combos, 2000
median in all, checksum 404423005`); and 2000 random cases from
the LCG (odd `m` and `n` in 1..9, values 1..20, rows sorted, so
duplicates are the norm) (`2000 random cases: 20933 median in
all, checksum 409293489`). Every checksum folds in the answer
via `(check * 131 + got) % 1000000007`. `matrix_median.py`
mirrors the ★ arm (counting rows with `bisect_right`), and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
counting-definition oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the counting-definition oracle |
| P2 | the answer occurs in the grid, between the smallest first-column and largest last-column elements |
| P3 | reversing the row order changes nothing |
| P4 | adding 7 to every element shifts the median by 7 |
| P5 | scaling every element by 3 scales the median by 3 |
| P6 | raising the first row's last element by 10 moves the median up by between 0 and 10 |
| P7 | fewer than `k` elements lie below the answer and at least `k` at or below it |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 318897694, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on one 499x499 row-sorted grid built
from the LCG (each row starts at a value under 1000 and steps up
by under 2000 per column, so values reach roughly `5 * 10^5`),
queried 200 times; building the grid once keeps generation from
swamping the search being measured. Every implementation prints
`200 queries on a 499x499 grid: checksum 607472766`.

BENCHTAB

Measured by hand under the build lock (load average about
1.3-1.7 from sibling kata work; mins in parentheses), whole-
process medians of 15 runs after 2 warmups: Kāra 29.5 ms (min
27.6 ms), Rust 27.9 ms (min 27.5 ms), C 37.7 ms (min 31.6 ms;
built with `cc -O2`, its grid is one flat static array where the
others allocate a vector per row), and Python 626 ms (min
614 ms, median of 3 after 1 warmup; it counts rows with the
C-implemented `bisect_right`, so most of its time is the 499-row
loop around it, repeated for every step of the value search).
The Go mirror is written but untested -- no Go toolchain on this
machine.
