# 3128. Right Triangles

You are given a 2D boolean matrix `grid`. A collection of 3 elements
of `grid` is a **right triangle** if one of its elements is in the
same row as another element and in the same column as the third
element; the three elements need not be next to each other. Return an
integer that is the number of right triangles that can be made with 3
elements of `grid` such that all of them have a value of 1.

```
grid = [[0,1,0],[0,1,1],[0,1,0]]          ->  2
grid = [[1,0,0,0],[0,1,0,1],[1,0,0,0]]    ->  0
grid = [[1,0,1],[1,0,0],[1,0,0]]          ->  2
```

**Constraints:** `1 <= grid.length <= 1000`; `1 <= grid[i].length <=
1000`; `0 <= grid[i][j] <= 1`.

## Approaches

A triangle has exactly one corner that shares a row with one of the
others and a column with the other, so each triangle is counted once at
that corner: a 1 is the corner of (ones in its row less itself) x (ones
in its column less itself) triangles.

| file | mechanism |
|---|---|
| `right.kara` ★ | the ones per row and per column counted first into `Vec.filled` tables, then the corner product summed over the ones. O(rows cols) |
| `right_chain.kara` | iterator chains: the row counts as `sum`s, the column counts `fold`ed over the rows with `zip`, and the corners summed through `enumerate` and `filter`. O(rows cols) |
| `right_scan.kara` | no tables: for each 1, the other ones in its row and in its column counted by walking them. O(rows cols (rows + cols)) |
| `right_pairs.kara` | counted by pairs: every pair of ones in a row closes a triangle with each other 1 in the column of either end. O(rows k^2) for k ones a row |
| `right_solution.kara` | a Rust solution as LeetCode's Rust users write it: `rows` and `cols` counts in `vec![0i64; ..]`, filled through `enumerate` over the rows and cells; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a grid of
200 x 200, half ones; then 3000 random grids of 1 to 8 rows and
columns, ones 0 to 10 in 10, the triangles summed and a checksum.
`right.py` mirrors the ★ arm, and its output is byte-identical.

```
2 0 2
194387828
3000 random grids: triangle sum 354605, checksum 536495612
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every three cells holding 1 are taken together, and
they count when one of them shares its row with a second and its
column with the third. It draws 2000 random grids of 1 to 5 rows and
columns, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the grid transposed: the same count |
| P3 | the rows in reverse order: the same count |
| P4 | a column of zeros added: the same count |
| P5 | no fewer than none, nor more than the ways to choose three ones |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, triangle sum 39130: checksum
631811404, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same grids, every
`combinations` of three ones, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a 1 counts itself in its row | P1 1043, P2 1096, P5 348, P6 1043 |
| M2 | ★: the column counts take each row's first cell only | P1 640, P2 590, P5 110, P6 640 |
| M3 | chain: the corners counted at the zeros | P1 1520, P4 1702, P5 880, P6 1520 |
| M4 | chain: the column counts start from 1 | P1 1079, P2 1096, P5 395, P6 1079 |
| M5 | scan: the 1 counted among its own row | P1 1043, P2 1096, P5 348, P6 1043 |
| M6 | scan: across and down added, not multiplied | P1 1267, P5 608, P6 1267 |
| M7 | pairs: each pair counted twice | P1 825, P5 156, P6 825 |
| M8 | pairs: only the first of the pair taken as the corner | P1 767, P2 472, P6 767 |
| M9 | solution: the column less itself taken twice | P1 1079, P2 1096, P5 468, P6 1079 |
| M10 | solution: the column counts never filled | P1 1079, P2 1096, P5 1079, P6 1079 |

## Benchmarks

The bench runs the ★ arm on 8 grids of 1000 x 1000 with ones 1 to 8 in
10, drawn first, counted 3 rounds over, in all five languages, every
answer folded into the checksum. Every implementation prints `8 grids
of 1000 x 1000, 3 rounds: checksum 648368860`.

BENCHTAB

## Verification

All five arms print the same output as `right.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The pairs arm first filtered the columns with `grid[i][*j] == 1`;
`karac check` refuses the `*` on a copied `i64` with E0209, and
`karac fix` dropped it. The ★, chain and scan arms and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 22 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`;
`vec![0i64; n]` became `Vec.filled(n, 0)` and `0i64` a plain `0`;
the `&x` patterns became `x` and the `x as i64` widenings were
dropped; and in the glue `&Vec<..>` became `ref Vec[..]`, `|&x|`
became `|x|` and `Solution::` became `Solution.`.
