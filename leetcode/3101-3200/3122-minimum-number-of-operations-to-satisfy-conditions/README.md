# 3122. Minimum Number of Operations to Satisfy Conditions

You are given a 2D matrix `grid` of size `m x n`. In one operation you
can change the value of any cell to any non-negative number. You need
to perform some operations such that each cell `grid[i][j]` is:

- equal to the cell below it, if it exists (`grid[i][j] == grid[i + 1][j]`);
- different from the cell to its right, if it exists (`grid[i][j] != grid[i][j + 1]`).

Return the minimum number of operations needed.

```
grid = [[1,0,2],[1,0,2]]  ->  0
grid = [[1,1,1],[0,0,0]]  ->  3
grid = [[1],[2],[3]]      ->  2
```

**Constraints:** `1 <= m, n <= 1000`; `0 <= grid[i][j] <= 9`.

## Approaches

Each column ends up all one value and neighbouring columns differ, and
a value outside 0 to 9 is never cheaper than an unused digit, so the
work is choosing one digit per column.

| file | mechanism |
|---|---|
| `ops.kara` ★ | `best[v]`, the cheapest for the columns so far with the last one made all `v`, carried in a `[0; 10]` array: the next column's `best[v]` is its cells that are not `v` plus the cheapest `best[u]` with `u != v`. O(m n + 100 n) |
| `ops_two.kara` | only the cheapest and the second-cheapest (cost, value) of the column before kept, as tuples: a value takes the cheapest unless it is that value, and then the second. O(m n + 10 n) |
| `ops_memo.kara` | top down: the cheapest for the columns from `j` on when the column before was made `before`, memoized in a `Map` keyed by `(j, before)`. O(m n + 100 n) |
| `ops_fold.kara` | the columns folded left to right over a `Vec` of ten costs, each step built with iterator chains. O(10 m n + 100 n) |
| `ops_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![0; 10]; n]` table of digit counts per column and an `i32` `dp` table over columns and values; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a grid of
1000 x 1000 whose columns each lean to one digit half the time; then
5000 random grids of 1 to 6 rows and columns, leaning 0 to 10 in 10,
the operations summed and a checksum. `ops.py` mirrors the ★ arm, and
its output is byte-identical.

```
0 3 2
490921
5000 random grids: operation sum 23013, checksum 226732261
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of giving each column one digit with no two
neighbouring columns alike is formed, and the fewest cells changed to
make it wins. It draws 2000 random grids of 1 to 5 rows and 1 to 3
columns, digits below 1 to 10, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | every digit d written as (d + 3) % 10: the same count |
| P3 | no fewer than the cells off each column's commonest digit, nor more than every cell |
| P4 | the columns in reverse order: the same count |
| P5 | the grid stacked on itself: twice the count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, operation sum 5548: checksum
66750964, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same grids, every
`product` of column digits, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a column may take the value of the one before | P1 326, P6 326 |
| M2 | ★: a column pays for the cells it keeps | P1 1596, P3 1380, P6 1596 |
| M3 | two: the cheapest value taken even when it is the same | P1 326, P6 326 |
| M4 | two: the second cheapest never moved on from the start | P1 905, P2 65, P3 683, P4 335, P6 905 |
| M5 | memo: every value before looked up as 0 | P1 226, P2 262, P4 218, P6 226 |
| M6 | memo: a column pays for the cells it keeps | P1 1596, P3 1380, P6 1596 |
| M7 | fold: a column may take the value of the one before | P1 326, P6 326 |
| M8 | fold: the first row never counted | P1 1403, P3 1135, P5 1403, P6 1403 |
| M9 | solution: the first column made free | P1 1466, P3 1320, P4 456, P6 1466 |
| M10 | solution: two neighbouring columns may both be 0 | P1 203, P2 205, P6 203 |

## Benchmarks

The bench runs the ★ arm on 8 grids of 600 x 600, built first, whose
columns lean to a digit 0 to 7 times in 10, answered 15 rounds over, in
all five languages, every answer folded into the checksum. Every
implementation prints `8 grids of 600 x 600, 15 rounds: checksum
618645183`.

BENCHTAB

## Verification

All five arms print the same output as `ops.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The fold arm first started from `vec![0; 10]`; `karac check` passes it
with a deprecation warning that names `Vec.filled(n, v)`, and `karac
fix` made it `Vec.filled(10, 0)`. The differential's literal reading
first took `10.pow(j)` with an `i64` `j`; `karac check` refuses it
with E0200 (`pow` takes a `u32`), and `karac fix` added `as u32`. The
★, two and memo arms checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 21 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`;
`vec![vec![0; 10]; n]` became `Vec.filled(n, Vec.filled(10, 0i32))` and
`vec![vec![i32::MAX; 10]; n]` `Vec.filled(n, Vec.filled(10,
i32.MAX))`; the `&x` patterns became `x`; and in the glue `&Vec<..>`
became `ref Vec[..]`, `Solution::` became `Solution.`, and the `as
i64` on the result was dropped. The `as usize` index and the `*` on
`dp[n - 1].iter().min().unwrap()` were kept as written.
