# 3212. Count Submatrices With Equal Frequency of X and Y

Given a 2D character matrix `grid`, where `grid[i][j]` is either `'X'`,
`'Y'`, or `'.'`, return the number of submatrices that contain:

- `grid[0][0]`
- an **equal** frequency of `'X'` and `'Y'`
- **at least** one `'X'`

```
grid = [["X","Y","."],["Y",".","."]]  ->  3
grid = [["X","X"],["X","Y"]]          ->  0
grid = [[".","."],[".","."]]          ->  0
```

**Constraints:** `1 <= grid.length, grid[i].length <= 1000`,
`grid[i][j]` is either `'X'`, `'Y'`, or `'.'`.

## Approaches

A submatrix holding `grid[0][0]` is fixed by its bottom-right cell, so
the answer counts the cells whose top-left block has as many X as Y,
and at least one X. The arms differ in how they keep the block counts.

| file | mechanism |
|---|---|
| `submatrices.kara` ★ | rows walked in order, each column keeping how many X and Y lie on and above the current row; summing those along the row gives the block counts at each cell. O(m * n) |
| `submatrices_table.kara` | two `(m + 1) x (n + 1)` prefix tables, of X and of Y, each cell filled by inclusion-exclusion from the three before it. O(m * n) |
| `submatrices_balance.kara` | one prefix of X less Y, zero when the counts are equal, and one of whether an X has been seen, an `or` of the cell above, the cell to the left and the cell itself; both kept only for the row above and the row being filled, the tallies taken with a `match` on the character. O(m * n) |
| `submatrices_columns.kara` | each row's running counts taken first as a `Vec` of `Tally` structs, then the grid walked column by column, summing those row prefixes down the column. O(m * n) |
| `submatrices_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![[0, 0]; n]` column pairs indexed by `(c as u8 & 1) as usize`, X being even and Y odd, with `s[0]` and `s[1]` summing along the row; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one X, an X beside a Y, and an X under a Y); 1000 x 1000, the
constraints' most (a checkerboard of X and Y, X down the first column
and Y elsewhere, and cells drawn with X and Y each 1 in 3); then 3000
random grids of 1 to 30 rows and columns, X and Y each 1 in 2 to 6,
folded into a checksum. `submatrices.py` mirrors the ★ arm, and its
output is byte-identical.

```
[3, 0, 0, 0, 1, 1]
[750000, 1000, 1885]
3000 random grids: count sum 61911, checksum 523141372
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every bottom-right cell, the X and Y in the block
above and left of it counted afresh, cell by cell. It draws 2000 random
grids of 1 to 8 rows and columns, X and Y each 1 in 2 to 5, all before
any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the grid transposed: the same count |
| P3 | X and Y swapped: the same count |
| P4 | at most `m * n`, and 0 when the grid holds no X |
| P5 | a row of `'.'` added below: no fewer, and at most `n` more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, count sum 6727: checksum
946800969, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same grids gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a submatrix with no X counted | P1 733, P4 88, P6 733 |
| M2 | ★: only the current column's counts taken | P1 1221, P2 1240, P3 1330, P6 1221 |
| M3 | table: the corner never taken back out | P1 999, P3 1041, P6 999 |
| M4 | table: X compared with the Y one row up | P1 1271, P2 1184, P3 1330, P6 1271 |
| M5 | balance: an X to the left never seen | P1 855, P2 1034, P3 961, P6 855 |
| M6 | balance: the balance row above never moved on | P1 1401, P2 1534, P3 745, P6 1401 |
| M7 | columns: each Y counted twice | P1 1456, P3 1426, P6 1456 |
| M8 | columns: only the current row's X taken | P1 1244, P2 1240, P3 1329, P6 1244 |
| M9 | solution: only X tallied | P1 1485, P6 1485 |
| M10 | solution: the Y total built from the X column | P1 1824, P3 1925, P6 1824 |

## Benchmarks

The bench runs the ★ arm on 3 grids of 1000 x 1000, the constraints'
most, X and Y each 1 in 2, 3 and 5; all drawn before any is answered,
each answered 8 rounds over, in all five languages. Every
implementation prints `3 grids of 1000 x 1000, 8 rounds: count sum
39216, checksum 37846405`.

BENCHTAB

## Verification

All five arms print the same output as `submatrices.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: a `Vec[Vec[char]]`
compared cell by cell with `'X'`, a `match` on a `char` with a `_` arm,
`Vec.filled` tables of `i64` and of `bool`, and a small `Tally` struct
with its fields updated through `running.x += 1`.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 16 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<char>>` became `Vec[Vec[char]]`;
`vec![[0, 0]; n]` became `Vec.filled(n, [0; 2])`; `(j, &c)` lost its
`&`; `c as u8` became `c as u32 as u8`, a `char` reaching `u8` through
its code point; `&&` became `and`; and in the glue `&Vec<Vec<char>>`
became `ref Vec[Vec[char]]`, the `grid.clone()` passed to the solution
became `grid`, `Solution::` became `Solution.` and the `as i64` on the
result was dropped. The `as usize` around the index and the arrays
`[0, 0]` as running sums passed as written.
