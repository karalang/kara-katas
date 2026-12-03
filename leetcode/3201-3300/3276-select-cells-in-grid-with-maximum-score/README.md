# 3276. Select Cells in Grid With Maximum Score

You are given a 2D matrix `grid` consisting of positive integers. You
have to select one or more cells from the matrix such that no two
selected cells are in the same row of the matrix, and the values in the
set of selected cells are unique. Your score will be the sum of the
values of the selected cells. Return the maximum score you can achieve.

```
grid = [[1,2,3],[4,3,2],[1,1,1]]  ->  8
grid = [[8,7,6],[8,3,2]]          ->  15
```

**Constraints:** `1 <= grid.length, grid[i].length <= 10`, `1 <=
grid[i][j] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | over the values, with the rows used kept as a mask: `best[mask]` the largest score using exactly those rows, each value given to one free row that holds it or to none. O(V 2^R R) |
| `score_memo.kara` | the same choice top down: the best from the values below `v` with the rows in `used` taken, remembered in a `Map` keyed by `(v, used)`. O(V 2^R R) |
| `score_flow.kara` | a min-cost flow: source to each row, row to each distinct value it holds, value to sink at a cost of minus the value; successive shortest paths by Bellman-Ford over a `Vec` of `Edge` structs, stopped at the first path that would not lower the cost. O(R E V) |
| `score_hungarian.kara` | an assignment: each row to one column, the columns being the distinct values plus one "skip" column per row, solved by the Hungarian algorithm with potentials on the negated earnings. O(R^2 C) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: `f[i][j]` the best from the values up to `i` with at most the rows in mask `j`, over a 101 by 2^m table of which row holds which value; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one value everywhere, a row that must give up its largest, and a
single column), on one line; three 10 by 10 grids, the constraints'
most, with values from 1 to 100, from 1 to 12 so that rows compete, and
from 91 to 100, on one line; then 2000 random grids of 1 to 6 rows and
columns with values from 1 to 10, folded into a sum and a checksum.
`score.py` mirrors the ★ arm, and its output is byte-identical.

```
[8, 15, 5, 19, 7]
902 75 955
2000 random grids: score sum 48535, checksum 983666378
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every nonempty set of cells, by bitmask, kept when no
two share a row and no two share a value, and the largest sum of a kept
set. It draws 2000 random grids of 1 to 4 rows and 1 to 3 columns with
values from 1 to 5, so that rows compete for values, all before any arm
answers.

| | property |
|---|---|
| P1 | the score is the literal reading's |
| P2 | the score lies between the largest cell and the sum of each row's largest |
| P3 | the rows in reverse order, and each row's cells in reverse order: the same score |
| P4 | a row `[99]` added, a value no other cell holds: the score plus 99 |
| P5 | each row alone: its largest value |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 grids, score sum 15425: checksum 709166853, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same grids, over every set of cells, gives the
same sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one value given to several rows | P1 626, P6 626 |
| M2 | ★: a used row taken again | P1 1005, P2 731, P5 1275, P6 1005 |
| M3 | memo: a value never skipped | P1 712, P4 2000, P6 712 |
| M4 | memo: a remembered result looked up under the rows shifted down one | P1 766, P2 528, P3 521, P4 757, P5 1275, P6 766 |
| M5 | flow: each value one less on its edge to the sink | P1 2000, P2 697, P4 2000, P5 2000, P6 2000 |
| M6 | flow: no residual edge given back | P1 240, P3 402, P6 240 |
| M7 | hungarian: a row earning one less from each value | P1 2000, P2 697, P4 2000, P5 2000, P6 2000 |
| M8 | hungarian: the first column left out of the score | P1 1052, P2 266, P5 985, P6 1052 |
| M9 | solution: a value never skipped | P1 712, P4 2000, P6 712 |
| M10 | solution: the largest value never recorded | P1 2000, P2 2000, P4 2000, P5 2000, P6 2000 |

M4 first stored each result under `(v, 0)` rather than `(v, used)`.
The lookups still asked for `(v, used)`, so only the one call with no
rows used could find a stored result, and that one is computed before
anything else overwrites it: an equivalent mutant, which no property
can kill. It was replaced by the lookup edit above.

## Benchmarks

The bench runs the ★ arm on 100 grids of 10 by 10, the constraints'
most, with values from 1 to 100, all drawn before any is answered, in
all five languages. Each language copies the row-mask table before each
value, as the Kāra arm does. Every implementation prints `100 grids of
10 by 10: score sum 90030, checksum 426516666`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own check clean: `holders[v] |= 1 << r` on a
`Vec[i64]`, the row masks tested with `>> r & 1 == 1 and ... == 0`; a
`Map[(i64, i64), i64]` memo passed down as `mut ref`; a `struct Edge`
pushed into a `Vec` with its reverse edge and updated through
`edges[e].capacity -= 1`; and the Hungarian algorithm's `loop` with
`i64.MAX / 4` as infinity.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 20 fixes; a second run found nothing left. `struct Solution {}`
was added; `vec![vec![false; m]; 101]` became `Vec.filled(101,
Vec.filled(m, false))`, and the score table's `vec![vec![0; 1 << m]; mx
+ 1]` became `Vec.filled(mx + 1, Vec.filled(1 << m, 0i32))`, the element
type made explicit; `for &x in row` lost its `&`, the index `x as usize`
went, and `mx = mx.max(x as usize)` became `mx.max(x as i64)`; `&&`
became `and`; and in the glue `&Vec<Vec<i64>>` became `ref
Vec[Vec[i64]]`, `|&v|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` went.
