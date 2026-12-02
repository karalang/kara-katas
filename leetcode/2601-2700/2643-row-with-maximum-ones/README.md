# 2643. Row With Maximum Ones

Given a `m x n` binary matrix `mat`, find the 0-indexed position of the
row that contains the maximum count of ones, and the number of ones in
that row. If there are several such rows, the one with the smallest row
number is selected. Return an array holding the index of the row and the
number of ones in it.

```
mat = [[0,1],[1,0]]          ->  [0,1]
mat = [[0,0,0],[0,1,1]]      ->  [1,2]
mat = [[0,0],[1,1],[0,0]]    ->  [1,2]
```

**Constraints:** `m == mat.length`; `n == mat[i].length`;
`1 <= m, n <= 100`; `mat[i][j]` is either `0` or `1`.

## Approaches

| file | mechanism |
|---|---|
| `ones.kara` ★ | each row's ones are counted by summing it, the cells being 0 or 1, and a row is kept only when its count is strictly larger, so a tie keeps the earlier row. O(mn) |
| `ones_sort.kara` | each row becomes the pair (minus its count of ones, its index), and the smallest pair after a sort is the row with the most ones, the earliest of a tie. O(mn + m log m) |
| `ones_naive.kara` | a row is the answer when no row before it has as many ones and no row after it has more, every count taken afresh by visiting each cell, and the first row that passes is returned. O(m^2 n) |
| `ones_rec.kara` | recursion: a row's ones are a recursion over its cells, and the best row from i on a recursion over the rows, row i winning unless the best after it has strictly more. Depth: n, and m |
| `ones_iter.kara` | iterators: `enumerate` pairs each row with its index, `filter` and `count` give its ones, and `min_by_key` on (minus the count, the index) picks the row |
| `ones_solution.kara` | LeetCode's Rust template: `Vec<Vec<i32>>` in, `Vec<i32>` out, `0usize` for the row, `.iter().enumerate()` with a `\|&x\|` sum, and `vec![idx as i32, max]`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (one 0, a grid of zeros, a tie between the first and last rows, and
the most ones in the last row), then 2000 random grids of 1 to 6 rows and
columns, each with its own share of ones, and 3 of 100 by 100, as a total
of the rows and counts and a checksum. `ones.py` mirrors the ★ arm and
its output is byte-identical. The mirror was checked against a brute
force that counts every cell equal to 1 and takes the first row no other
row exceeds, on 5000 random grids of 1 to 7 rows and columns, and the two
agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `Vec<Vec<i32>>` and `Vec<i32>`, `0usize`, a `|&x|`
closure three times, `vec![idx as i32, max]`, `struct Solution;` and a
`Solution::` call. `check` reports 8 errors and `karac fix` carries the
arm in one call, reporting 15 edits: the generic brackets take Kāra's
spelling, the `&` leaves the closures, the struct gets its braces and the
`::` path becomes `.`, and on its second round the `usize` suffix goes
and the `vec!` becomes an array literal. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every row's ones counted a cell at a time, and the first row
that no other row beats. It checks 400 random grids of 1 to 6 rows and
columns, each with its own share of ones, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the columns in reverse order: the same answer |
| P3 | a copy of the answer's row added below the grid: the same answer |
| P4 | a 1 added to the end of every row: the same row, one more one |
| P5 | the rows above the answer's row taken away: row 0, the same count |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 1130: checksum 479973200,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie kept by the later row | P1 220, P3 400, P6 220 |
| M2 | ★: the row counted from 1 | P1 400, P3 101, P5 400, P6 400 |
| M3 | ★: every cell counted | P1 274, P6 274 |
| M7 | sort: the fewest ones first | P1 338, P4 400, P6 338 |
| M8 | sort: the largest pair taken | P1 337, P3 400, P6 337 |
| M10 | sort: the rows never sorted | P1 133, P6 133 |
| M12 | naive: a later tie beating the row | P1 178, P3 160, P4 220, P6 178 |
| M14 | naive: the first row's count answered | P1 133, P5 133, P6 133 |
| M16 | naive: each row's last cell skipped | P1 266, P2 138, P4 198, P6 266 |
| M18 | rec: each count one more | P1 400, P6 400 |
| M20 | rec: the last row counted as none | P1 81, P3 81, P4 63, P6 81 |
| M21 | rec: the later best's count kept | P1 128, P3 87, P6 128 |
| M23 | iter: the zeros counted | P1 397, P4 400, P6 397 |
| M25 | iter: each row's first cell skipped | P1 265, P2 138, P6 265 |
| M26 | iter: the row and count swapped | P1 303, P3 145, P4 400, P5 328, P6 303 |
| M28 | solution: the best starting at 1 | P1 95, P4 95, P6 95 |
| M31 | solution: the first row skipped | P1 267, P3 63, P4 63, P5 337, P6 267 |

P1 and P6 kill all seventeen, P3 and P4 eight, P5 four and P2 two.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Two fail in ways of their own but would leave their arm with four: the
★ arm answering the row's length rather than its count (M5), and the rec
arm searching the last row only (M19). Twelve fail with the same counts
as a kept edit, mostly because the same slip fails alike in every arm: a
tie kept by the later row (M17, M22, M27, as M1); the first row skipped
(M4, as M31); each row's first cell skipped (M6, M13, as M25); the zeros
counted (M9, M30, as M23); the row with the fewest ones kept (M24, as
M8); and the first row always answered (M15, M29, as M10). The sort
arm's count answered negative (M11) fails with the same counts as its
fewest ones first (M7), though by a different slip.

One edit was replaced before the final run because it survived by
changing nothing: the naive arm never comparing a row with the one just
above it. If that row has as many ones, it has as many as every row the
lower one beats, so it or an earlier row passes first. Its place went to
M16.

## Verification

Every arm prints the same output as `ones.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.27 to 0.53 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 1.5 s, and the
differential 0.65 to 0.84 s.

## Benchmarks

The bench builds a 300 by 300 grid of 0s and 1s once from its own
generator, then makes 15000 passes, each flipping 100 cells the
generator picks and asking for the row with the most ones, and folds the
row, the count and the pass into the checksum. It uses the ★ arm's
summing in all five languages, the grid one array in C and nested
vectors or lists in the rest. Every implementation prints `15000 passes
over a 300 by 300 grid: checksum 846920152`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
