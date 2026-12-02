# 3142. Check if Grid Satisfies Conditions

You are given a 2D matrix `grid` of size `m x n`. You need to check if
each cell `grid[i][j]` is: equal to the cell below it,
`grid[i][j] == grid[i + 1][j]` (if it exists); and different from the
cell to its right, `grid[i][j] != grid[i][j + 1]` (if it exists).
Return `true` if all the cells satisfy these conditions, otherwise
return `false`.

```
grid = [[1, 0, 2], [1, 0, 2]]  ->  true
grid = [[1, 1, 1], [0, 0, 0]]  ->  false
grid = [[1], [2], [3]]         ->  false
```

**Constraints:** `1 <= n, m <= 10`, `0 <= grid[i][j] <= 9`.

## Approaches

The two conditions together say every column is one digit repeated,
that is every row is the first row again, and the first row has no two
equal neighbours. Every arm looks at each cell a constant number of
times, so the work is O(m n) throughout; they differ in how the cells
are walked.

| file | mechanism |
|---|---|
| `grid.kara` ★ | every cell checked against the one below it and the one to its right, returning `false` at the first that fails. O(m n) |
| `grid_rows.kara` | the first row's neighbours checked with `all` over `1..n`, and every row compared whole with the first row (`row == first`). O(m n) |
| `grid_flat.kara` | the rows laid end to end in one `Vec`, so the cell below is `n` further on and the one to the right is the next, unless the cell ends its row (`(k + 1) % n == 0`). O(m n) |
| `grid_count.kara` | the vertical pairs that differ and the horizontal pairs that match each counted with `filter(...).count()` summed over the rows, and the grid holds when both are 0. O(m n) |
| `grid_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let (m, n) = (grid.len(), grid[0].len())` and index loops with `&&`, over `Vec<Vec<i32>>`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples; then 3000
random grids of 1 to 10 by 1 to 10 digits, each built to hold (a first
row with no two equal neighbours, copied down) and then, half the time,
changed in one cell to a random digit, which may or may not break it;
the grids that hold are counted and their indices folded into a
checksum. `grid.py` mirrors the ★ arm, and its output is
byte-identical.

```
true false false
3000 random grids: 1794 satisfy, checksum 807605532
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of cells is looked at, and a pair where the
second is directly below the first must hold equal digits, and a pair
where it is directly to the right must hold different ones. It draws
2000 random grids of 1 to 6 by 1 to 6 digits the same way as the arms'
harness, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the rows in reverse order: the same answer |
| P3 | every row reversed: the same answer |
| P4 | every digit renamed by `d -> (3 d + 7) % 10`: the same answer |
| P5 | the last row dropped, when there are two or more: `true` whenever the whole grid is |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, 1244 satisfy: checksum 977775768,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same grids, every column a single digit (a
`set` of size 1) and no row with two equal neighbours, gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last two rows never compared | P1 231, P2 238, P6 231 |
| M2 | ★: the last two columns never compared | P1 3, P3 7, P6 3 |
| M3 | rows: the first row's first pair never compared | P1 6, P3 7, P6 6 |
| M4 | rows: only the last row compared with the first | P1 312, P5 151, P6 312 |
| M5 | flat: each row's first pair never compared | P1 6, P3 7, P6 6 |
| M6 | flat: the cell below taken one too far on | P1 815, P6 815 |
| M7 | count: the vertical pairs that match counted | P1 969, P6 969 |
| M8 | count: the last row's horizontal pairs never counted | P1 18, P6 18 |
| M9 | solution: neighbours to the right required equal | P1 1031, P6 1031 |
| M10 | solution: the first row skipped | P1 306, P2 301, P6 306 |

## Benchmarks

The bench runs the ★ arm on 2000 grids of 10 by 10, the constraints'
largest, each a first row with no two equal neighbours copied down, so
every cell is checked, with one in four then changed in its bottom
right cell, the last one looked at; all drawn before any is answered,
each answered 200 rounds over, in all five languages. Every
implementation prints `2000 grids of 10 by 10, 200 rounds: 304800
satisfy, checksum 391503792`.

BENCHTAB

## Verification

All five arms print the same output as `grid.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 14 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; both
`&&` became `and`; and in the glue `Vec<Vec<i64>>` and `Vec<Vec<i32>>`
became `Vec[Vec[i64]]` and `Vec[Vec[i32]]`, `|&x|` became `|x|`, and
`Solution::` became `Solution.`. The tuple `let (m, n) = ...` and the
`as i32` cast were kept as written.
