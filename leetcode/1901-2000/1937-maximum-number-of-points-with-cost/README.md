# 1937. Maximum Number of Points with Cost

You are given an `m x n` integer matrix `points` (0-indexed). Starting
with 0 points, you want to maximize the number of points you can get
from the matrix. To gain points, you must pick one cell in each row.
Picking the cell at coordinates `(r, c)` will add `points[r][c]` to your
score. However, you will lose points if you pick a cell too far from the
cell that you picked in the previous row. For every two adjacent rows
`r` and `r + 1` (where `0 <= r < m - 1`), picking cells at coordinates
`(r, c1)` and `(r + 1, c2)` will subtract `abs(c1 - c2)` from your
score. Return the maximum number of points you can achieve.

```
points = [[1,2,3],[1,5,1],[3,1,1]]  ->  9
points = [[1,5],[2,3],[4,2]]        ->  11
```

**Constraints:** `m == points.length`, `n == points[r].length`, `1 <= m,
n <= 10^5`, `1 <= m * n <= 10^5`, `0 <= points[r][c] <= 10^5`.

The arms are `fn max_points(points: Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_points.kara` ★ | `dp[c]`, the most points with this row's pick at column `c`; the best from the row above, the most of `dp[k] - abs(c - k)`, comes from a sweep from the left and one from the right, each carrying its best less one a column. O(m n) |
| `max_points_prefix.kara` | the cost split at the column, a prefix best of `dp[k] + k` and a suffix best of `dp[k] - k` kept in arrays. O(m n) |
| `max_points_fold.kara` | the rows folded into the last row's best, the two sweeps `map`s whose closures carry a running best, met with the row by `zip`. O(m n) |
| `max_points_quadratic.kara` | every column of a row against every column of the row above. O(m n^2) |
| `max_points_solution.kara` | a Rust solution as LeetCode's Rust users write it (`left` and `right` arrays of `vec![0i64; n]` filled with `std::cmp::max`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`9 11`);
five edges, one cell, one row, one column, a move across the whole row
that pays, and a move that costs more than it gains (`7 9 6 18 5`); the
constraints' most, 10^5 cells of up to 10^5 points as one row, as one
column and as 400 rows of 250 (`the most: 100000 5006900112 39800169`);
and 3000 random cases of 1 to 5 rows of 1 to 5 columns, points 0 to 20
(`3000 random cases: checksum 99746616`). `max_points.py` mirrors the ★
arm, and its output is byte-identical; Python's literal reading, every
way to pick one cell in each row scored, agrees with it on every case.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and fold arms and the harness check clean as first
written, the fold arm's closures writing the running best they capture.
The prefix arm wrote `k as i64` and `c as i64` on indexes from `0..n`,
which are `i64` already; check warns each one a redundant cast, and
`karac fix` drops them, 4 fixes. The quadratic arm's `(c as i64 - k as
i64).abs()` takes the same, 2 fixes. The Rust solution takes 15 fixes by
`karac fix`'s count, and its diff is: `struct Solution {}` added;
`Vec<..>` to `Vec[..]`; `|&x|` to `|x|`; `vec![0i64; n]` to
`Vec.filled(n, 0)`; `std::cmp::max` to `max`; and `row[j] as i64` to
`row[j]`, as an `i32` widens to `i64` without a cast. Its
`points[0].iter().map(|x| x as i64)` and `*dp.iter().max().unwrap()`
stay as written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to pick one cell in each row tried by recursion,
each scored as its points less the columns between neighbouring rows'
picks. It runs 2000 random cases drawn as the harness's random ones are.
Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the rows in reverse order give the same answer |
| P3 | every row mirrored gives the same answer |
| P4 | three points more in every cell give three more for every row |
| P5 | no less than the best single column all the way down, no more than every row's best cell summed, and a row of zeros below changes nothing |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 443035693,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the sweep from the right overwriting the one from the left | P1 654, P2 870, P3 870, P6 2616 |
| M2 | ★: the sweep from the right started from the first column's best | P1 136, P2 196, P3 204, P6 544 |
| M3 | prefix: the prefix best of `dp[k] - k` | P1 303, P2 424, P3 530, P6 303 |
| M4 | prefix: the suffix best taken less the column, not plus | P1 319, P2 424, P3 510, P6 319 |
| M5 | fold: the sweep from the right left reversed | P1 813, P2 369, P3 499, P6 813 |
| M6 | fold: the sweep from the right started from the first column's best | P1 136, P2 196, P3 204, P6 136 |
| M7 | quadratic: only the columns up to this one tried | P1 690, P2 870, P3 870, P6 690 |
| M8 | quadratic: the cost without `abs`, so a pick to the right gains | P1 920, P2 935, P3 935, P5 1354, P6 920 |
| M9 | solution: the left sweep's best carried without the cost of a column | P1 780, P2 818, P3 818, P6 780 |
| M10 | solution: only the left sweep's best taken | P1 690, P2 870, P3 870, P6 690 |

## Benchmarks

The bench builds ten grids of 400 rows by 250 columns, points up to
10^5, once, and makes 500 calls of the ★ arm, each on the grid the
checksum so far picks. Every implementation makes the same two sweeps a
row; C keeps each grid in one flat array. Every implementation prints
`500 calls: checksum 808783699`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.17 s against Rust's 0.14 s (0.16 s with overflow checks
on), C's 0.12 s and Go's 0.18 s; Python takes 12.2 s.
