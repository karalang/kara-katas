# 3033. Modify the Matrix

Given a **0-indexed** `m x n` integer matrix `matrix`, create a new
**0-indexed** matrix called `answer`. Make `answer` equal to `matrix`,
then replace each element with the value `-1` with the **maximum**
element in its respective column.

Return *the matrix* `answer`.

```
matrix = [[1, 2, -1], [4, -1, 6], [7, 8, 9]]  ->  [[1, 2, 9], [4, 8, 6], [7, 8, 9]]
matrix = [[3, -1], [5, 2]]                    ->  [[3, 2], [5, 2]]
```

**Constraints:** `2 <= m, n <= 50`; `-1 <= matrix[i][j] <= 100`; the
input is generated such that each column contains at least one
non-negative integer.

## Approaches

| file | mechanism |
|---|---|
| `modify.kara` ★ | each column's largest value found in one pass over the rows, then a copy of the matrix with every -1 replaced by its column's largest. O(m n) |
| `modify_columns.kara` | the matrix turned so each column is a row, each turned row's -1s replaced by its own `max`, and the result turned back. O(m n) |
| `modify_cells.kara` | cell by cell, without a table: each -1 looks down its whole column for the largest value there. O(m^2 n) |
| `modify_fold.kara` | the column maxima as one `fold` over the rows, each row zipped against the running maxima, then every row mapped through `zip` with them. O(m n) |
| `modify_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut matrix: Vec<Vec<i32>>` changed in place, each column's largest taken with `(0..m).map(\|i\| matrix[i][j]).max().unwrap()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's two examples; a 50 by 50
matrix, LeetCode's largest, with every cell -1 but one per column, as
its cells' sum and a checksum; then the cells' sum and a checksum over
20000 random matrices of 2 to 50 by 2 to 50 with values up to 3, 20 or
100, each cell -1 one time in 1, 3 or 8. `modify.py` mirrors the ★ arm
and its output is byte-identical.

```
[[1, 2, 9], [4, 8, 6], [7, 8, 9]]
[[3, 2], [5, 2]]
122500 727429843
20000 random matrices: cells sum 316771293, checksum 309420247
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: answer starts as a copy of the matrix, and each -1 is
replaced by the first of its column's values sorted from the largest
down. It draws 2000 random matrices of 2 to 6 by 2 to 6 with values up
to 3 or 10, each cell -1 one time in 1, 2 or 4, every column keeping a
value, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the rows given upside down: the answer upside down |
| P3 | the columns given in reverse: the answer's columns reversed |
| P4 | every value that is not -1 plus 5: every value of the answer plus 5 |
| P5 | no -1 left, and every value that was not -1 where it was |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 matrices, cells sum 111487: checksum
285604030, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same matrices gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each column's value taken from the last row, not the largest | P1 1743, P2 1808, P4 1522, P5 1522, P6 1743 |
| M2 | ★: a -1 filled from the next column | P1 1731, P3 1427, P6 1731 |
| M3 | columns: a -1 filled one below the largest | P1 1914, P5 478, P6 1914 |
| M4 | columns: the columns turned back upside down | P1 1274, P5 1274, P6 1274 |
| M5 | cells: only the rows above looked at | P1 1671, P2 1904, P4 1519, P5 1519, P6 1671 |
| M6 | cells: the largest starting at 5 | P1 1509, P4 1509, P6 1509 |
| M7 | fold: the running maxima replaced by each row | P1 1743, P2 1808, P4 1522, P5 1522, P6 1743 |
| M8 | fold: every cell set to its column's largest | P1 1302, P5 1302, P6 1302 |
| M9 | solution: each column's least taken | P1 1914, P4 1914, P5 1914, P6 1914 |
| M10 | solution: a 0 filled as well as a -1 | P1 967, P4 967, P5 967, P6 967 |

## Benchmarks

The bench draws 2000 matrices of 50 by 50, LeetCode's largest, with
values -1 to 100, a quarter of them -1, all first, then answers each
10 times by the ★ arm in all five languages, each answer's cells'
sum folded into the checksum. Every implementation prints `2000
matrices of 50 by 50, 10 rounds: checksum 876504077`.

BENCHTAB

## Verification

All five arms print the same output as `modify.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own check clean: `Vec.filled(n, -1)` with
`largest[j].max(row[j])`, `iter_mut()` over the copy's rows, nested
`(0..n).map(..).collect()` to turn the matrix, and a `fold` whose
accumulator is a `Vec` rebuilt by `zip`.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the
`mut matrix: Vec<Vec<i32>>` parameter became `matrix: own
Vec[Vec[i32]]` with a `let mut matrix = matrix;` at the top of the
body; every `Vec<..>` became `Vec[..]`; the `&Vec<Vec<i64>>` parameter
became `ref Vec[Vec[i64]]`; `Solution::` took `.`, and the `|&x|`s
lost their `&`. `(0..m).map(|i| matrix[i][j]).max().unwrap()` and
`matrix[i][j] = top` on the moved-in matrix passed as written.
