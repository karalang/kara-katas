# 2684. Maximum Number of Moves in a Grid

You are given a 0-indexed `m x n` matrix `grid` of positive integers.
You can start at any cell in the first column, and from a cell `(row,
col)` you can move to `(row - 1, col + 1)`, `(row, col + 1)` or `(row +
1, col + 1)`, provided the value of the cell you move to is strictly
bigger than the value of the cell you are in. Return the maximum number
of moves you can perform.

```
grid = [[2,4,3,5],[5,4,9,3],[3,4,2,11],[10,9,13,15]]  ->  3
grid = [[3,2,4],[2,1,9],[1,1,7]]                      ->  0
```

**Constraints:** `2 <= m, n <= 1000`; `4 <= m * n <= 10^5`;
`1 <= grid[i][j] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `moves.kara` ★ | the rows the walk can stand on carried a column at a time: a row of the next column is reachable from a reachable row one up, level or one down with a smaller value; the moves are the columns reached past the first. O(m n) |
| `moves_dp.kara` | a table filled from the last column back: the most moves from a cell is one more than the most from any of the three cells it can step to, 0 when it can step to none; the best cell of the first column answers. O(m n) |
| `moves_naive.kara` | every walk followed from every cell of the first column, all three steps tried at each cell and nothing remembered, the longest kept. O(3^n m) at worst |
| `moves_rec.kara` | recursion with a memo: the most moves from a cell is one more than the most from the best cell it can step to, each cell's answer kept once found, -1 standing for not yet found. Depth: n |
| `moves_iter.kara` | iterators: the reachable rows a list carried column to column, the next column's rows `filter`ed to those with a reachable row one up, level or one down holding a smaller value, found with `any`; the columns reached counted with `take_while` and `count` |
| `moves_solution.kara` | LeetCode's Rust template: `Vec<Vec<i32>>` in, `i32` out, a `vec![vec![0; n]; m]` table filled from the last column back with `usize` rows checked by `r > 0 &&` and `r + 1 < m &&`, and the best of the first column taken with `max().unwrap()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one row rising, one column, a walk that must change rows, and two
rows rising opposite ways), then 2000 random grids of 1 to 6 rows and
columns with values from 1 to 12 and 3 of up to 40 by 40 with values up
to 10^6, as the total of the answers and a checksum. The big cases are
40 by 40, not 10^5 cells, because the naive arm follows every walk.
`moves.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a search over every walk, on 4000 random
grids, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<Vec<i32>>` twice, `vec![vec![0; n]; m]`, `&&`
twice, `struct Solution;`, a `|&x|` closure and a `Solution::` call.
`check` reports 7 errors and `karac fix` carries the arm in one call,
reporting 15 edits. The nested `vec!` becomes `Vec.filled(m,
Vec.filled(n, 0i32))`, the `0` suffixed `i32` as the table's values are
returned as the function's `i32`; `&&` becomes `and`; the generic
brackets, the struct, the closure's `&` and the `::` path take Kāra's
spelling; and the adapter's `as i64` goes, as the `i32` result widens.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every cell a walk can reach is found by a search that starts
from every cell of the first column and takes each step up, level or
down into the next column onto a strictly larger value; as every step is
one column, the moves are the furthest column reached. It checks 400
random grids of 1 to 5 rows and columns with values from 1 to 9, all
drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the rows in reverse order: the same answer |
| P3 | every value v made 2v + 1: the same answer |
| P4 | a column of 0s placed in front: the answer plus 1 |
| P5 | the last column dropped, for two columns or more: the answer, or n - 2 if that is less |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 440: checksum 360218459, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against the
search applied in Python. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: only the first row starting | P1 115, P2 142, P4 79, P6 115 |
| M4 | ★: the walk not stopping at a dead column | P1 180, P6 180 |
| M6 | ★: the last row never stepped onto | P1 72, P2 81, P4 83, P6 72 |
| M8 | dp: the table filled from the front | P1 122, P4 274, P6 122 |
| M10 | dp: each step worth 2 | P1 274, P4 400, P5 147, P6 274 |
| M11 | dp: each step compared with the first column | P1 108, P4 94, P6 108 |
| M12 | naive: the last column never reached | P1 133, P4 87, P5 130, P6 133 |
| M13 | naive: the first row never a start | P1 43, P2 50, P4 86, P6 43 |
| M16 | naive: smaller values stepped onto | P1 187, P4 400, P6 187 |
| M17 | rec: the memo taken as found from the start | P1 274, P4 400, P6 274 |
| M18 | rec: the memo kept one too high | P1 177, P2 16, P4 334, P5 97, P6 177 |
| M19 | rec: the walks started from the second column | P1 264, P4 194, P5 129, P6 264 |
| M22 | iter: only the even rows starting | P1 47, P2 46, P4 47, P6 47 |
| M25 | iter: a column of one row a dead end | P1 126, P4 66, P6 126 |
| M26 | iter: each step needing a rise of 2 | P1 68, P3 68, P4 37, P6 68 |
| M29 | solution: a step down not counted | P1 39, P2 47, P5 6, P6 39 |
| M31 | solution: the values halved | P1 40, P3 40, P4 37, P6 40 |

P1 and P6 kill all seventeen, P4 fifteen, P2 six, P5 five and P3 two.
A column of 0s in front catches nearly every slip, as it makes every
first-column cell a start of a longer walk and moves each walk one
column on; reversing the rows catches the slips that favour one end of
the column, and doubling the values those that read the values
themselves rather than their order.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Six fail with the same counts as another edit: the walks started from
the second column (M30, as M19); no step counted (M14, as M17, whose
memo answers 0 for every cell); the last row the only start (M9 and
M21); and no level step (M20 and M24). The other eight (M1, M2, M5, M7,
M15, M23, M27, M28) fail in ways of their own but would leave their arm
with four, or the template arm with three.

One edit was replaced. The rec arm's memo always set to 0 survived: the
first visit to a cell finds its full answer and the walk through it is
counted then, so later visits answering 0 only shorten walks already
counted. It is equivalent, and the memo kept one too high (M18) took its
place.

## Verification

Every arm prints the same output as `moves.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.27 to 0.55 s under every lane (compile included where there is one);
the differential takes 0.68 to 0.90 s.

## Benchmarks

The bench builds one 300 by 300 grid rising to the right, the value at
column c drawn from 4c to 4c + 5, once from its own generator, then
makes 600 passes, each drawing 300 cells the generator picks again and
asking for the most moves, and folds every answer plus the pass into
the checksum. Some walk always crosses the grid, so every pass answers
299 and carries the walk through all 300 columns. It uses the ★ arm's walk in all five
languages. Every implementation prints `600 passes over a 300 by 300
grid: checksum 513981172`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
