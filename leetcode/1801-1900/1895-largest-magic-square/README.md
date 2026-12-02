# 1895. Largest Magic Square

A `k x k` magic square is a `k x k` grid filled with integers such that
every row sum, every column sum, and both diagonal sums are all equal.
The integers in the magic square do not have to be distinct. Every `1 x
1` grid is trivially a magic square.

Given an `m x n` integer `grid`, return the size (i.e., the side length
`k`) of the largest magic square that can be found within this grid.

```
grid = [[7,1,4,5,6],[2,5,1,6,4],[1,5,4,3,2],[1,2,7,3,4]]  ->  3
grid = [[5,1,3,1],[9,3,3,1],[1,3,3,8]]                      ->  2
```

**Constraints:** `m == grid.length`, `n == grid[i].length`, `1 <= m, n
<= 50`, `1 <= grid[i][j] <= 10^6`.

The arms are `fn largest_magic_square(grid: Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `largest_magic_square.kara` ★ | running sums along each row, column and both diagonals, so every line of a square is one subtraction; the sizes tried largest first, the first magic square found the answer. O(m n min(m, n)^2) |
| `largest_magic_square_brute.kara` | every square, largest sizes first, each line summed cell by cell and the sums compared with `all`. O(m n min(m, n)^3) |
| `largest_magic_square_rowcol.kara` | running sums along rows and columns only, checked by `all`; a square's two diagonals summed directly, and only once its rows and columns agree. O(m n min(m, n)^2) |
| `largest_magic_square_iter.kara` | a closure that tests one square with its lines as iterator sums, every size tried, and the largest magic one kept by `filter` and `max`. O(m n min(m, n)^3) |
| `largest_magic_square_solution.kara` | a Rust solution as LeetCode's Rust users write it (row and column running sums, diagonals summed directly, sizes largest first), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`3 2`);
seven edges, one cell, a 2 by 2 of equal cells and one of four
different, the Lo Shu square alone and set in a border of ones, one row,
and a 2 by 2 whose rows and columns agree while its diagonals do not (`1
2 1 3 3 1 1`); the constraints' most, 50 by 50 of one value, 50 by 50 at
random up to 10^6, and 50 by 50 at random from 1 to 2 (`the most: 50 1
4`); and 3000 random cases of 1 to 5 by 1 to 5, every value from 1 to 3
(`3000 random cases: 2663 with none larger than 1, checksum 843238541`).
`largest_magic_square.py` mirrors the ★ arm, and its output is
byte-identical; Python's check of every line of every square agrees with
it on 2000 more random cases. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, brute and rowcol arms and the harness check clean
as first written. The iter arm first wrote its closure `|i: i64, j: i64,
k: i64| -> bool { .. }`, refused with E0001, as a Kāra closure does not
declare its return type, and `karac fix` took the `-> bool` off (1 fix).
The Rust solution takes 28 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]`;
`vec![vec![0i64; ..]; ..]` to `Vec.filled(.., Vec.filled(.., 0))` twice;
`0i64` to `0` twice; four `as i64` casts dropped, as an `i32` widens to
`i64` by itself; `!ok` to `not ok` twice; `&&` to `and`; and in the
harness, `Vec<..>` to `Vec[..]` twice, `|&x|` to `|x|`, `Solution::` to
`Solution.`, and the `as i64` on the answer dropped. Its
`(2..=m.min(n)).rev()`, `0..=m - k` and `k as i32` are Kāra as written.
The solution takes `i32`s, so its harness narrows the grid. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every `k` by `k` subgrid, each row, each column and both
diagonals summed cell by cell, and the largest `k` whose sums are all
one. It runs 2000 random cases of 1 to 5 by 1 to 5, every value from 1
to 3: one in four with a Lo Shu square set at a random place, and one in
four with a Latin square of 2 to 4 set there, each row a shift of the
one above it, so every row and column agrees and only one diagonal can
tell it from a magic square. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the grid seen across its diagonal has the same largest square |
| P3 | the grid seen in a mirror has the same largest square |
| P4 | every value five higher keeps every magic square magic and makes none |
| P5 | between 1 and the smaller side, and no larger once the last row is gone |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 652229534, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

The cases were first drawn with the Lo Shu square alone, and the first
round of mutants showed it: an edit that never checks the second
diagonal failed only 3 cases in 2000, as a random grid of small values
rarely has a square whose rows, columns and one diagonal agree. The
Latin squares were added for that, and the edits below ran against the
cases as they are now.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Two arms'
first edits were replaced. The first two M7s, the sizes tried stopping
one short of the smaller side and each size's last column of squares
never tried, each left a one-cell grid with no size and stopped at
`max().unwrap()` on `None`, a crash. The first M9, the solution checking
every row but the last, survived and is equivalent: once the other rows
and every column agree, the columns' total fixes the last row's sum.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the second diagonal never checked | P1 42, P3 90, P6 168 |
| M2 | ★: every column taken as matching | P1 230, P2 338, P6 920 |
| M3 | brute: the second diagonal read down the square's last column | P1 42, P3 90, P6 42 |
| M4 | brute: each column summed along a row instead | P1 230, P2 338, P6 230 |
| M5 | rowcol: the second diagonal never checked | P1 42, P3 90, P6 42 |
| M6 | rowcol: squares touching the bottom row never tried | P1 202, P2 193, P6 202 |
| M7 | iter: the target taken from the second diagonal, which then always matches it | P1 48, P3 90, P6 48 |
| M8 | iter: every column summed down the square's first column | P1 2, P2 5, P3 4, P6 2 |
| M9 | solution: the target read from the first row less its first cell | P1 412, P6 412 |
| M10 | solution: the second diagonal summed down the first | P1 42, P3 90, P6 42 |

## Benchmarks

The bench builds 20 grids of 50 by 50 at random from 1 to 2 once, each
with a largest magic square of 3 or 4, and makes 2000 calls of the ★
arm, each call's grid drawn from the checksum so far. Each call is
handed the grid itself, not a copy, and builds its four tables of
running sums. C keeps the tables in four flat arrays and leaves its
loops by a flag where the others return. It checks clean as first
written. Every implementation prints `2000 calls: checksum 286617559`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.47 s against Rust's 0.49 s (0.53 s with
overflow checks on), C's 0.29 s and Go's 0.78 s; Python takes 15.7 s.
