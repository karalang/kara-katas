# 3127. Make a Square with the Same Color

You are given a 2D matrix `grid` of size 3 x 3 consisting only of
characters `'B'` and `'W'`. Your task is to change the color of at
most one cell so that the matrix has a 2 x 2 square where all cells are
of the same color. Return `true` if it is possible to create a 2 x 2
square of the same color, otherwise return `false`.

```
grid = [["B","W","B"],["B","W","W"],["B","W","B"]]  ->  true
grid = [["B","W","B"],["W","B","W"],["B","W","B"]]  ->  false
grid = [["B","W","B"],["B","W","W"],["B","W","W"]]  ->  true
```

**Constraints:** `grid.length == 3`; `grid[i].length == 3`;
`grid[i][j]` is either `'W'` or `'B'`.

## Approaches

A square can be made one colour with one change unless it holds two
cells of each colour.

| file | mechanism |
|---|---|
| `square.kara` ★ | each of the four squares has its black cells counted over a list of four offsets; anything but two is enough. O(1) |
| `square_mask.kara` | the grid packed into nine bits, and each square a fixed four-bit mask; the count of ones in the grid AND the mask. O(1) |
| `square_chain.kara` | iterator chains: the four corners in an `any`, each square's cells as a `flat_map`, the white ones counted. O(1) |
| `square_match.kara` | each square's other three cells compared with its corner; three or four alike, or a lone one, is enough. O(1) |
| `square_solution.kara` | a Rust solution as LeetCode's Rust users write it: `Vec<Vec<char>>`, the four corners walked and each square's white and black cells counted; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples; then
every one of the 512 grids asked 200 rounds over, the ones that can be
made counted and a checksum over their numbers. `square.py` mirrors
the ★ arm, and its output is byte-identical.

```
true false true
512 grids, 200 rounds: 99600 can be made, checksum 564276457
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the grid as it is and each of the nine grids with one
cell changed are looked at, and the answer is whether any of them has a
2 x 2 square of one colour. It asks every one of the 512 grids, so all
14 grids that cannot be made are among them.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the colours swapped: the same answer |
| P3 | the grid transposed: the same answer |
| P4 | the grid turned a quarter: the same answer |
| P5 | the grid mirrored left to right: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `512 grids, 498 can be made: checksum
547297825, 15360 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same grids, every one-cell
change tried, gives the same count and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: three black cells taken as the unfixable count | P1 22, P2 16, P6 22 |
| M2 | ★: the bottom-right cell read as the bottom-left | P1 14, P3 8, P4 8, P5 4, P6 14 |
| M3 | mask: the top-right square's mask one cell off | P1 14, P3 28, P4 28, P5 20, P6 14 |
| M4 | mask: three black cells taken as unfixable | P1 181, P2 362, P6 181 |
| M5 | chain: only the first three corners tried | P1 18, P4 36, P5 36, P6 18 |
| M6 | chain: a square with one or no white cells taken as unfixable | P1 181, P2 362, P6 181 |
| M7 | match: the corner not counted with its likes | P1 18, P4 8, P5 8, P6 18 |
| M8 | match: the bottom-right cell swapped for the corner | P1 14, P4 4, P5 4, P6 14 |
| M9 | solution: three alike not enough, four needed | P1 308, P6 308 |
| M10 | solution: the white cells counted twice | P1 14, P6 14 |

## Benchmarks

The bench runs the ★ arm on every one of the 512 grids, built first,
asked 10000 rounds over, in all five languages, the grid's number and
the round folded into the checksum for every grid that can be made.
Every implementation prints `512 grids, 10000 rounds: checksum
36685736`.

BENCHTAB

## Verification

All five arms print the same output as `square.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The chain arm was first written with `map(move |c| grid[r][c])` inside
the `flat_map`, as Rust needs; `karac check` refuses `move` with
E_MOVE_NOT_USED, saying a closure's captures are inferred, and `karac
fix` deleted it. The match arm first compared `**cell == corner`;
`karac check` refuses the second `*` on a copied `char` with E0209,
and `karac fix` dropped it. The ★ and mask arms checked clean as
written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 11 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<char>>` became `Vec[Vec[char]]`;
`||` became `or`; and in the glue `&Vec<..>` became `ref Vec[..]`,
`Solution::` became `Solution.`, and the `.clone()` of the grid was
dropped.
