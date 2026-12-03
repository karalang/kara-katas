# 3197. Find the Minimum Area to Cover All Ones II

You are given a 2D **binary** array `grid`. You need to find 3
**non-overlapping** rectangles having **non-zero** areas with
horizontal and vertical sides such that all the 1's in `grid` lie
inside these rectangles. Return the **minimum** possible sum of the
area of these rectangles. **Note** that the rectangles are allowed to
touch.

```
grid = [[1, 0, 1], [1, 1, 1]]        ->  5
grid = [[1, 0, 1, 0], [0, 1, 0, 1]]  ->  5
```

**Constraints:** `1 <= grid.length, grid[i].length <= 30`, `grid[i][j]`
is either 0 or 1; the input is generated such that there are at least
three 1's in `grid`.

## Approaches

Three rectangles that do not overlap can always be parted by two
straight cuts, so the grid splits into three regions in one of six
shapes: three strips across, three strips down, or one strip with the
rest cut in two, four ways. Each region costs the bounding box of its
ones. The arms differ in how they list the shapes and read the boxes.

| file | mechanism |
|---|---|
| `sum.kara` ★ | the six shapes written out as two loops over the first cut, across and down, each with every second cut; a region's box found by a scan with `min`/`max`, 0 when it holds no 1. O(rows * cols * (rows + cols) * rows * cols) |
| `sum_rotations.kara` | only two shapes, three strips across and a top strip over two parts, tried on the grid and on its three quarter turns, which give the other four. Same order |
| `sum_split.kara` | three rectangles as one cut then two on one side, two as one cut then one on each side: `three` and `two` over every cut of a `Region` struct, its parts made with struct update `Region { bottom: r, ..region }`. Same order |
| `sum_points.kara` | the ones gathered once as points with `flat_map`; every cut of every shape listed as an `Array` of three regions, and a region's box read off the points inside it with `filter`. O(shapes * ones) |
| `sum_solution.kara` | a Rust solution as LeetCode's Rust users write it: a closure `f(i1, j1, i2, j2)` over `usize` bounds returning the box's area, and the six shapes as `ans.min(..)` lines; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a row of three ones, a column of three ones, a 3 by 3 diagonal);
three grids of 30 by 30, the constraints' largest (all ones, ones 1 in
2, ones 1 in 60); then 1000 random grids of 1 to 10 by 1 to 10 cells,
at least three, ones 1 in 2 to 9 and cells set at random until three
are 1, folded into a checksum. `sum.py` mirrors the ★ arm, and its
output is byte-identical.

```
[5, 5, 3, 3, 3]
[900, 883, 270]
1000 random grids: area sum 14642, checksum 932849415
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, without cuts: each rectangle is at least the box of the
ones it covers, so every way to share the ones out into three groups,
none empty, is tried (the first 1 always in the first group), a sharing
counts when the three groups' boxes do not overlap, and the least sum
of their areas is the answer. It draws 2000 random grids of 1 to 5 by 1
to 5 cells, at least three, with 3 to 7 ones set at distinct cells, all
before any arm answers. The six shapes agreeing with it is the claim
that three rectangles can always be parted by cuts.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | the grid transposed: the same sum |
| P3 | the grid mirrored left to right: the same sum |
| P4 | the grid framed by a ring of zeros: the same sum |
| P5 | at least the count of ones and at most the box of all the ones, and 3 exactly when there are three ones |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, area sum 9828: checksum 990778981,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same grids, every labelling of the ones with
`product(range(3), ..)` tried, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: three strips across never with a middle strip one row high | P1 100, P2 198, P4 97, P5 97, P6 100 |
| M2 | ★: a box one column narrow | P1 2000, P2 867, P5 1998, P6 2000 |
| M3 | rotations: the last quarter turn never taken | P1 5, P2 13, P3 9, P6 5 |
| M4 | rotations: the grid transposed instead of turned | P1 34, P3 64, P5 5, P6 34 |
| M5 | split: two rectangles only after the cut, never before | P1 34, P3 64, P5 5, P6 34 |
| M6 | split: a region too small to cut costing nothing | P1 526, P4 526, P5 526, P6 526 |
| M7 | points: a region's bottom row left out | P1 2000, P2 988, P4 1044, P5 2000, P6 2000 |
| M8 | points: the left strip cut in two never listed | P1 5, P2 13, P3 9, P6 5 |
| M9 | solution: a region's last column never read | P1 2000, P2 988, P3 264, P4 1041, P5 2000, P6 2000 |
| M10 | solution: the left strip cut in two never tried | P1 5, P2 13, P3 9, P6 5 |

## Benchmarks

The bench runs the ★ arm on 4 grids of 30 by 30, the constraints'
largest, with ones 1 in 2, 5, 20 and 100, all drawn before any is
answered, each answered 10 rounds over, in all five languages. Every
implementation prints `4 grids of 30 by 30, 10 rounds: area sum 26840,
checksum 34767390`.

BENCHTAB

## Verification

All five arms print the same output as `sum.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three arms checked clean as written, the split arm's struct update
`Region { bottom: r, ..region }` and its `unwrap_or` on an empty `min`
included. The points arm was first written with Rust's array type,
`Vec[[(i64, i64, i64, i64); 3]]`; the check refused it (E0001: a
fixed-size array is `Array[T, N]`), and `karac fix` rewrote it to
`Vec[Array[(i64, i64, i64, i64), 3]]`, reporting 2 fixes for the one
change. The array literals `[(..), (..), (..)]` pushed into it passed
as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 32 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; the closure's
`-> i32` was refused (a closure does not declare its return type) and
removed; its `usize` parameters became `i64`, and `usize::MAX` became
`i64.MAX` with them; the two `let (mut x1, mut y1)` lines became `let
mut (x1, y1)`; `i32::MAX` became `i32.MAX`; and in the glue `&Vec<..>`
became `ref Vec[..]`, `|&x|` lost its `&`, `Solution::` became
`Solution.` and the `as i64` on the result was dropped. The `as i32`
casts and the `m - 1` bounds were kept as written.
