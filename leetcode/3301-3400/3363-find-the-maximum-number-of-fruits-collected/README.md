# 3363. Find the Maximum Number of Fruits Collected

An `n x n` grid of rooms holds `fruits[i][j]` fruits each. Three
children start in the corners `(0, 0)`, `(0, n - 1)` and `(n - 1, 0)`,
and each makes exactly `n - 1` moves to reach `(n - 1, n - 1)`: the
first to `(i + 1, j + 1)`, `(i + 1, j)` or `(i, j + 1)`; the second to
`(i + 1, j - 1)`, `(i + 1, j)` or `(i + 1, j + 1)`; the third to `(i -
1, j + 1)`, `(i, j + 1)` or `(i + 1, j + 1)`. A child takes all the
fruit in each room it enters, so a room entered twice gives its fruit
once. Return the most fruit the three can gather.

```
fruits = [[1,2,3,4],[5,6,8,7],[9,10,11,12],[13,14,15,16]]  ->  100
fruits = [[1,1],[1,1]]                                     ->  4
```

**Constraints:** `2 <= n == fruits.length == fruits[i].length <= 1000`,
`0 <= fruits[i][j] <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `fruits.kara` ★ | the child from the top left can only walk the diagonal, `n - 1` steps for `n - 1` rows and columns; the child from the top right moves down a row each step and can only stand where it can still reach the corner, on or above the diagonal, so its best is a walk down the rows keeping the best for each column; the child from the bottom left is the same walk over the grid transposed. The diagonal's rooms are the first child's. O(n^2) |
| `fruits_memo.kara` | the diagonal for the first child, and the other two by recursion with a memo: from a room, the best the rest of the walk gathers is the room's fruit and the best of the three rooms it can step to, -1 where the corner is out of reach; one function serves both children, the one from the bottom left reading the grid across through a `bool`. O(n^2) |
| `fruits_layers.kara` | each child, the first too, walked as the statement gives its moves, passed as an `Array[(i64, i64), 3]`, the rooms it may stand in after each step kept in a `SortedMap[(i64, i64), i64]` from the room to the most gathered there; a room farther from the corner than the steps left is dropped, and a closure gives the second and third children nothing on the diagonal. O(n^2 log n) |
| `fruits_sides.kara` | each child walked on its own side of the diagonal, with no grid transposed: the one from the top right row by row, the one from the bottom left column by column, each a `struct Side` stepped through `mut ref self`, each room's best the largest of a slice of the step before, `*self.best[..].iter().max().unwrap()`. O(n^2) |
| `fruits_solution.kara` | a Rust solution as LeetCode's Rust users write it: the diagonal summed into `ans`, a closure `dp` over `&Vec<Vec<i32>>` walking the rows above the diagonal from a `vec![i32::MIN; n]` row, and the grid transposed in place between its two calls; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (all 0s, the smallest grid, and 1 to 9, where only the rooms
holding 2 and 4 are missed), on one line; then 1000 by 1000 grids, the
constraints' most (every room 1000, random values up to 1000, and the
same with the diagonal empty), on one line; then 2000 random grids of 2
to 12 rooms a side, values from 0 to a top of 0 to 9, folded into a sum
and a checksum. `fruits.py` mirrors the ★ arm, and its output is
byte-identical.

```
[100, 4, 0, 12, 39]
[2998000, 2105234, 1613242]
2000 random grids: sum 105014, checksum 614489236
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way each child can make its `n - 1` moves, the
moves read from the digits of a number in base 3, kept when it stays in
the grid and ends in the bottom right room, as the `SortedSet` of rooms
it enters; every choice of one kept walk per child; the fruit of the
rooms in the three sets joined, each counted once; and the most over
all choices. It draws 2000 random grids of 2 to 6 rooms a side, values
from 0 to a top of 0 to 9, each with one room to raise, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no less than the diagonal's fruit, no more than the whole grid's |
| P3 | the grid transposed: the same answer |
| P4 | every value doubled: twice the answer |
| P5 | one room raised by 5: from 0 to 5 more, exactly 5 more when the room is on the diagonal |
| P6 | each arm agrees with at least three of the other four |

P3 holds because transposing swaps the second child's moves for the
third's and leaves the first's as they were. It prints `2000 grids, sum
50603: checksum 633818224, 60000 checks over 5 arms: 0 failures` under
every lane in Verification. A Python reading of the same grids, the
same walks and sets of rooms, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M8 was first "a walk let in one room past the
diagonal" (`for k in along..n` made `along - 1..n` in `Side.step`). No
property failed: the room one past the diagonal gets a best, but the
next step reads only the rooms from `along` on, so the best is never
read, and the answer cannot change. It was replaced by "a walk's first
room left out" (`best[n - 1] = first;` made `= 0;`).

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the walk from the top right counting the diagonal's rooms too | P1 1601, P2 542, P5 311, P6 1601 |
| M2 | ★: the step from the column on the right never taken | P1 902, P6 902 |
| M3 | memo: the step down and to the left never taken | P1 902, P6 902 |
| M4 | memo: the walk from the bottom left reading the grid unturned | P1 1563, P2 167, P3 1563, P5 427, P6 1563 |
| M5 | layers: the diagonal's rooms counted for every child | P1 1601, P2 542, P5 311, P6 1601 |
| M6 | layers: a room kept at the least gathered, not the most | P1 1409, P6 1409 |
| M7 | sides: the walk from the bottom left reading rows, not columns | P1 1199, P2 14, P3 1199, P5 226, P6 1199 |
| M8 | sides: a walk's first room left out | P1 1702, P6 1702 |
| M9 | solution: the walk gathering nothing after its first room | P1 1415, P6 1415 |
| M10 | solution: the grid turned twice over, so not turned at all | P1 1563, P2 167, P3 1563, P5 427, P6 1563 |

## Benchmarks

The bench runs the ★ arm on a 1000 by 1000 grid, the constraints'
most, with values up to 1000 drawn once; then 12 rounds, the r-th
setting one room to `37r % 1001` and answering again, in all five
languages. Every implementation prints `12 rounds over 1000 by 1000
rooms: sum 25261416, checksum 421544537`. Each call builds the
transposed grid and a fresh row of bests for each row, as the ★ arm
does; C mallocs and frees its own.

BENCHTAB

## Verification

All five arms print the same output as `fruits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `(0..n).map(|i|
fruits[i][i]).sum()` typed `i64`, a transpose as nested `map` and
`collect`, `max(j - 1, 0)..min(j + 2, n)` as a range, a recursive
function writing a memo through `mut ref Vec[Vec[i64]]`, `if .. else if
transposed { .. } else { .. }` as a value, a `struct` with an
associated `start` and a `step(mut ref self, ..)` method, a slice of a
field read with `*self.best[a..b].iter().max().unwrap()`, and
`fruits.iter().enumerate().map(|(i, row)| row[i]).sum()`. The layers
arm, written with the parameter `moves: [(i64, i64); 3]`, drew E0001,
`[T; N]` being Rust's array type; `karac fix` wrote `Array[(i64, i64),
3]`. Its closure `room` capturing a `bool` parameter and the grid, a
`SortedMap` keyed by tuples walked with `for ((i, j), gathered) in
layer.iter()`, `next.get((a, b)).map_or(true, |seen| total > seen)` and
`layer[(n - 1, n - 1)]` passed as written. In the differential, `let
(mut i, mut j) = start;` drew E0001 twice, and `karac fix` wrote `let
mut (i, j) = start;`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 25 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; the parameter `mut
fruits` became `own` with `let mut fruits = fruits;` as the body's
first line; `let mut ans = 0;` was given `: i32`; the closure
`|f: &Vec<Vec<i32>>| -> i32` became `|f: ref Vec[Vec[i32]]|`, losing its
return type; both `vec![i32::MIN; n]` became `Vec.filled(n, i32.MIN)`;
both `dp(&fruits)` became `dp(fruits)`; and in the glue `&Vec<Vec<i64>>`
became `ref`, `|&x|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` was dropped. `(n - 1 - i).max(i + 1)..n`,
`best.max(prev[j - 1])`, and the transpose in place through a `let t`
between the closure's two calls passed as written.
