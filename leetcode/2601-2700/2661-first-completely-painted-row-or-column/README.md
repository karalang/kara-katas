# 2661. First Completely Painted Row or Column

You are given a 0-indexed integer array `arr` and an `m x n` integer
matrix `mat`. `arr` and `mat` both contain all the integers in the range
`[1, m * n]`. Go through each index `i` in `arr` starting from index 0
and paint the cell in `mat` containing the integer `arr[i]`. Return the
smallest index `i` at which either a row or a column will be completely
painted in `mat`.

```
arr = [1,3,4,2], mat = [[1,4],[2,3]]                      ->  2
arr = [2,8,7,4,1,3,5,6,9], mat = [[3,2,5],[1,4,6],[8,7,9]]  ->  3
```

**Constraints:** `m == mat.length`; `n = mat[i].length`;
`arr.length == m * n`; `1 <= m, n <= 10^5`; `1 <= m * n <= 10^5`;
`1 <= arr[i], mat[r][c] <= m * n`; all the integers of `arr` are unique,
as are all the integers of `mat`.

## Approaches

| file | mechanism |
|---|---|
| `paint.kara` ★ | each number's row and column looked up from where it sits in `mat`; painting it adds one to both counts, and the first index at which a row reaches n painted cells or a column m is the answer. O(m n) |
| `paint_time.kara` | each number's painting time recorded; a row or column is done when its last cell is painted, the largest time among its cells, and the answer is the smallest of those finishes. O(m n) |
| `paint_naive.kara` | the painting done as the statement says, on a grid of flags: at each index the cell holding the number found by a scan and painted, and every row and column then checked whole. O((m n)^2) |
| `paint_rec.kara` | recursion: a recursion over the indices carries the counts of painted cells per row and per column and stops at the first one that fills. Depth: the answer |
| `paint_iter.kara` | iterators: the painting times from `enumerate`, each row's and each column's finish the `max` of its cells' times, the two joined with `chain`, and the earliest the `min` |
| `paint_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `Vec<Vec<i32>>` in, `i32` out, `vec![(0, 0); m * n + 1]` for where each number sits, `let (mut rows, mut cols)`, `for (i, &a) in arr.iter().enumerate()` and `unreachable!()` after the loop; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one cell, one row, one column, and a column finished before any row),
then 2000 random grids of 1 to 6 rows and columns and 3 of 40 by 40,
each holding a shuffle of 1 to m n and painted in another, as a total of
the answers and a checksum. `paint.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against painting the cells one
by one and testing every row and column whole, on 4000 random grids of 1
to 6 rows and columns, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `Vec<i32>` and `Vec<Vec<i32>>`, `vec![(0, 0); m * n +
1]`, `let (mut rows, mut cols) = (vec![0; m], vec![0; n])`, `for (i, &a)`,
`||`, `unreachable!()`, `struct Solution;`, two `|&x|` closures and a
`Solution::` call. `check` reports 13 errors and `karac fix` carries the
arm in one call, reporting 24 edits. The generic brackets take Kāra's
spelling and `vec![..; k]` becomes `Vec.filled(k, ..)`; the two `mut`s
leave the pattern for one `let mut (rows, cols)`, as Kāra's `mut` goes
before the whole pattern; the `&`s leave the loop pattern and the
closures; `||` becomes `or`; `unreachable!()` becomes the function
`unreachable()`; the struct gets its braces and the `::` path becomes
`.`. The `as usize` casts on the indices stand as Rust wrote them, and
the adapter's `as i64` goes, as the `i32` result widens. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each index i, a row or column is completely painted when
every number in it is among `arr[0..=i]`, each looked for in turn, and
the answer is the first i at which one is. It checks 400 random grids of
1 to 5 rows and columns, each holding a shuffle of 1 to m n and painted
in another, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | `mat` transposed: the same answer |
| P3 | `mat`'s rows in reverse order: the same answer |
| P4 | every number x renamed m n + 1 - x in both `arr` and `mat`: the same answer |
| P5 | a new first row of m n + 1 to m n + n, painted first: n - 1 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 1374: checksum 662454242,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
same rule applied in Python. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: one index past | P1 400, P5 400, P6 400 |
| M5 | ★: column counts doubled | P1 233, P2 367, P5 61, P6 233 |
| M6 | ★: arr painted backwards | P1 148, P5 238, P6 148 |
| M7 | time: columns never looked at | P1 180, P2 371, P6 180 |
| M8 | time: rows' finishes started at the end | P1 191, P2 371, P5 400, P6 191 |
| M10 | time: the best started at 0 | P1 257, P5 318, P6 257 |
| M12 | naive: every smaller number painted too | P1 232, P4 205, P5 318, P6 232 |
| M13 | naive: the last row never checked | P1 65, P2 114, P3 112, P6 65 |
| M14 | naive: the first column never checked | P1 48, P2 95, P6 48 |
| M17 | rec: the lengths swapped | P1 183, P5 253, P6 183 |
| M19 | rec: the rows counted from 1 | P1 278, P2 362, P5 400, P6 278 |
| M21 | rec: every cell in the first column | P1 193, P2 185, P5 98, P6 193 |
| M23 | iter: the latest finish kept | P1 387, P5 400, P6 387 |
| M24 | iter: the last column never looked at | P1 49, P2 114, P6 49 |
| M25 | iter: each cell timed by the number one smaller | P1 137, P2 228, P4 130, P5 318, P6 137 |
| M27 | solution: columns measured against n | P1 209, P2 331, P6 209 |
| M29 | solution: row counts doubled | P1 244, P2 367, P5 400, P6 244 |

P1 and P6 kill all seventeen, P5 twelve, P2 eleven, P4 two and P3 one.
Transposing swaps rows and columns, so P2 catches an edit that treats
the two differently; P3 and P4 keep every row and column whole and catch
only an edit that looks at a row's place or a number's value.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Twelve fail with the same counts as a kept edit, because the same slip
fails alike in every arm: the columns never checked or never counted
(M1, M20, M30, as M7); the rows never checked, or their times one late
(M2, M26, as M8); the lengths swapped in the ★ arm (M3, as M17); the
answer one index off (M9, M18, M28, as M4); `arr` painted backwards
(M11, M31, as M6); and a row finished at its first cell (M22, as M10).
The naive arm's row full with its last cell unpainted and each step
painting the number one larger (M15, M16) fail in ways of their own but
were left over once that arm had its three.

Three edits were replaced before the merged run. The naive arm's cell
painted at the mirrored column survived, and could not do otherwise:
mirroring every painted cell mirrors the whole grid, and a row or column
is full in the mirror exactly when it is full in the grid. The iter
arm's columns never looked at and times doubled failed as M7 and M10,
and left that arm short of three distinct failures; their places went to
M24 and M25.

## Verification

Every arm prints the same output as `paint.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.36 to 0.66 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-llvm-asan`, 1.25 s, and under
`karac __mir-run`, 6.4 s; the differential takes 0.72 to 1.06 s.

## Benchmarks

The bench builds a 500 by 500 grid holding a shuffle of 1 to 250000 and
an order of painting, another shuffle, once from its own generator, then
makes 80 passes, each swapping 1000 pairs of places in the order the
generator picks and asking for the answer, and folds every answer plus
the pass into the checksum. It uses the ★ arm's lookup of each number's
place and count per row and column in all five languages. Every
implementation prints `80 passes over a 500 by 500 grid: checksum
745574301`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
