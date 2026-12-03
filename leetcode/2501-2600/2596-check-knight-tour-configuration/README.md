# 2596. Check Knight Tour Configuration

There is a knight on an `n x n` chessboard. In a valid configuration,
the knight starts at the top-left cell of the board and visits every
cell on the board exactly once. You are given an `n x n` integer matrix
`grid` consisting of distinct integers from the range `[0, n * n - 1]`
where `grid[row][col]` indicates that the cell `(row, col)` is the
`grid[row][col]`th cell that the knight visited. The moves are 0-indexed.
Return true if `grid` represents a valid configuration of the knight's
movements, or false otherwise. A valid knight move consists of moving
two squares vertically and one square horizontally, or two squares
horizontally and one square vertically.

```
grid = [[0,11,16,5,20],[17,4,19,10,15],[12,1,8,21,6],[3,18,23,14,9],[24,13,2,7,22]]  ->  true
grid = [[0,3,6],[5,8,1],[2,7,4]]                                                    ->  false
```

**Constraints:** `n == grid.length == grid[i].length`; `3 <= n <= 7`;
`0 <= grid[row][col] < n * n`; all integers in `grid` are unique.

## Approaches

| file | mechanism |
|---|---|
| `knight.kara` ★ | every step's cell recorded by its number, then each pair of consecutive steps checked to be a knight's move apart: the rows and columns differ by 1 and 2 in some order, which is exactly when the two differences multiply to 2. The tour must also start in the top-left corner. O(n^2) |
| `knight_walk.kara` | the knight walked: from the top-left corner, each next step is looked for among the eight cells a knight can reach, and the tour fails the first time none of them holds it. O(n^2) |
| `knight_naive.kara` | for every step, the whole board searched for it and for the step before, and the two cells compared against the two shapes of a knight's move. O(n^4) |
| `knight_rec.kara` | the walk as recursion: from a cell holding one step, the tour goes on if one of the knight's eight cells holds the next step and the tour goes on from there, and it is done after the last step. n^2 deep |
| `knight_iter.kara` | iterators: every cell as (step, row, column), sorted by step, and every pair of neighbours in that order checked with `windows(2)` and `all` to be a knight's move apart, the first starting in the corner. O(n^2 log n) |
| `knight_solution.kara` | LeetCode's Rust template: `Vec<Vec<i32>>` in, each step's cell recorded as a `(usize, usize)`, and the differences taken through `i32` casts; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples, the first
transposed (still a tour) and with its last two steps swapped (no
longer one); then 40 random knight's tours on each board from 5 by 5 to
7 by 7 (by Warnsdorff's rule from the corner, ties broken at random),
each asked as it is, transposed, with two random steps swapped, with
steps k and k + 1 swapped, turned half round, and numbered backwards,
as a count of the valid ones of each kind and a checksum; and 500
random orders of the steps on boards from 3 by 3 to 7 by 7 with step 0
in the corner. `knight.py` mirrors the ★ arm and its output is
byte-identical. The mirror's harness was also run with its check
replaced by an independent one (each step's cell looked up and the move
to the next checked against the eight knight's moves), and printed the
same output.

## Check and fix

The arms share a harness whose Warnsdorff walk was first written with
Rust's tuple assignment `(r, c) = next;`. `check` reports it in every
arm (E_ASSIGN_TARGET_NOT_PLACE: a parenthesized tuple is a value, not a
place) and `karac fix` writes `r, c = next;`, Kāra's assignment to
several places. On the ★, naive and rec arms that is the one error and
the one edit.

The iter arm first wrote `cells.windows(2).all(..)`. `check` reports
E0236, that an iterator terminal needs an explicit `.into_iter()`, and
`karac fix` inserts it: two errors and two edits with the harness's.

The walk arm first wrote its eight moves as `const JUMPS: [(i64, i64);
8]`. `check` stops there with a parse error (E0001: `[T; N]` is Rust's
array type), and `karac fix` writes `Array[(i64, i64), 8]` and makes
three edits in all, the harness's among them.

The template wrote `Vec<Vec<i32>>`, `vec![(0usize, 0usize); n * n]`,
`for (j, &v) in`, `v as usize` as an index, `!`, `&&` and `||`, `struct
Solution;`, a `|&x|` closure and a `Solution::` call. `check` reports 10
errors and `karac fix` carries the arm in one call, reporting 19 edits:
the generic brackets take Kāra's spelling, the `vec!` becomes
`Vec.filled(n * n, (0, 0))`, the `&` leaves the patterns, the index
loses its cast, `!`, `&&` and `||` become `not`, `and` and `or`, the
struct gets its braces and the `::` path becomes `.`. The `as i32`
casts on the differences stand. A second call finds nothing on any arm.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every two cells whose steps follow one another, found by
trying every pair of cells, must be a knight's move apart, and step 0
must be in the top-left corner. It checks 400 grids on a 5 by 5 or 6 by
6 board, all drawn before any arm answers: a random knight's tour as it
is, transposed, with two cells swapped, numbered backwards, or with the
steps after 0 shuffled; or a walk from the corner over every cell but
one, which then holds the last step, so that only the last move can be
wrong; or a walk over every cell but the corner, which then holds step
0, so that only the first move can be wrong.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the grid transposed: the same answer |
| P3 | steps k and k + 1 swapped: never valid |
| P4 | the grid turned half round, step 0 leaving the corner: never valid |
| P5 | the tour the grid was made from: valid |
| P6 | each arm agrees with at least three of the other five |

The last two kinds of grid were added after a first run of the edits
below, in which every edit that leaves the first or the last move
unchecked survived: no tour, transposed, swapped or shuffled, is wrong
only at its first or last move. Each kind is drawn as a `loop` that
walks until a walk does not get stuck and then breaks with the grid,
one of them as `break grid.iter().map(..).collect()`. That did not
compile: a `break` value got no type from the loop's context, so the
`collect` had nothing to name its collection (E0516, UnsolvedParam
"C"). That was B-2026-12-02-264, fixed in the compiler: a `loop` checked
against a type now hands it to its `break` values, as a block hands it
to its tail, and a `match` arm that is such a loop takes its siblings'
type as a bare `collect` arm does.

The differential prints `400 grids, 152 valid: checksum 389045456,
14400 checks over 6 arms: 0 failures` under every lane in Verification.
Every one of the 400 grids and its literal answer was also printed and
checked in Python by an independent checker, which agreed on all of them
and on the count and checksum. On a failure it prints the first ten and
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
| M1 | ★: the corner not checked | P1 63, P4 215, P6 63 |
| M2 | ★: the differences summed to 3 | P1 9, P6 9 |
| M6 | ★: the first bad move ends the check as valid | P1 185, P3 323, P6 185 |
| M7 | walk: any later step taken as the next | P1 62, P2 11, P3 174, P6 62 |
| M10 | walk: the last step not looked for | P1 32, P6 32 |
| M11 | walk: the walk starting a row down | P1 155, P2 5, P5 400, P6 155 |
| M13 | naive: steps from 10 on not checked | P1 55, P3 133, P6 55 |
| M14 | naive: steps from 20 on not checked | P1 38, P3 62, P6 38 |
| M15 | naive: step 0 only checked to be in row 0 | P1 9, P2 13, P4 3, P6 9 |
| M18 | rec: the corner not checked | P1 63, P3 63, P4 273, P6 63 |
| M19 | rec: the first next step found taken as the rest | P1 81, P3 218, P6 81 |
| M20 | rec: the last column never entered | P1 152, P5 400, P6 152 |
| M23 | iter: pairs from the 15th on not checked | P1 42, P3 90, P6 42 |
| M24 | iter: a product of 2 or more accepted | P1 64, P3 51, P6 64 |
| M26 | iter: step 0 only checked to be in column 0 | P1 4, P2 13, P4 3, P6 4 |
| M29 | solution: the first move not checked | P1 46, P6 46 |
| M31 | solution: steps from 30 on not checked | P1 14, P3 16, P6 14 |

P1 and P6 kill all seventeen, P3 nine, P2 and P4 four each, and P5
two.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and each
fails with the same counts as a kept edit, because the same slip fails
alike in every arm: the corner not checked in the naive, iter and
template arms (M12, M22, M27, as M1); the first move not checked in the
★ arm (M3, as M29); the last move or step not checked in the ★, rec and
iter arms (M4, M17, M25, as M10); and seven edits that reject every
valid grid (M5, M8, M9, M16, M21, M28, M30), as M20.

Edits were replaced before this run so that the naive, iter and
template arms keep counts of their own. Six first edits there rejected
every valid grid and failed as M20 (two by two taken for two by one,
each step compared with two before, the last column not searched, the
cells left unsorted, a column taken for a row, and the row recorded as
the column too); a naive edit accepting a two by two move as well
survived, since no grid here is a tour but for one such move; and the
iter arm's pairs from the 20th on not checked failed as M14 does. Their
places went to M13, M14, M15, M23, M26 and M31.

## Verification

Every arm prints the same output as `knight.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.46 to 0.68 s under every lane (compile included where there is one);
the differential takes 0.7 s, 1.4 s under `karac __mir-llvm-asan` and
4.2 s under `karac __mir-run`.

## Benchmarks

The bench builds one 7 by 7 tour once, then makes 2000000 passes, each
swapping two cells the generator picks, asking the grid, swapping them
back and asking again, and folds both answers plus the pass into the
checksum. It uses the ★ arm's check in all five languages. Every
implementation prints `2000000 passes over one 7 by 7 tour: checksum
417449436`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
