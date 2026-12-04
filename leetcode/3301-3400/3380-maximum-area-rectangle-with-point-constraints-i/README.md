# 3380. Maximum Area Rectangle With Point Constraints I

You are given distinct points on a plane. Find the largest area of a
rectangle with edges parallel to the axes whose four corners are among
the points and which holds no other point, inside or on its edges.
Return -1 if there is none.

```
points = [[1,1],[1,3],[3,1],[3,3]]              ->  4
points = [[1,1],[1,3],[3,1],[3,3],[2,2]]        ->  -1
points = [[1,1],[1,3],[3,1],[3,3],[1,2],[3,2]]  ->  2
```

**Constraints:** `1 <= points.length <= 10`, `0 <= x, y <= 100`, the
points distinct.

## Approaches

| file | mechanism |
|---|---|
| `rect.kara` ★ | a rectangle is fixed by its lower-left and upper-right corners; for each such pair of points the other two corners are looked up in a `Set[(i64, i64)]`, and the points on or inside the box counted with `filter(..).count()`, which must be exactly four; the largest area kept in an `Option`. O(n^3) |
| `rect_quads.kara` | every four points tried by four nested ranges: their x and their y each sorted must make two distinct pairs, all four must be corners, and no other point may lie in the box, checked with an `any` closure. O(n^5) |
| `rect_prefix.kara` | the points marked on a 102 by 102 grid turned into sums over every lower-left block, so a box's count comes from four of the sums through a closure; the corner pairs taken from the sorted, `dedup`ed distinct x and y. O(n^4 + 101^2) |
| `rect_columns.kara` | the points grouped into columns in a `SortedMap` from x to its sorted y values; a left edge is two y values next to each other in one column, read with `windows(2)`, and the right edge is the first column to the right touching that band, which must hold exactly those two. O(n^2) |
| `rect_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashSet<(i32, i32)>` of the points, two indexed loops over opposite corners, `set.contains(&(x1, y2))`, and a `filter(..).count()` of the points inside; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (too few points, a rectangle with a point on its edge, and two
rectangles side by side), on one line; then 10 points, the constraints'
most, coordinates up to 100 (the square's corners with points on its
edges and inside, a 2 by 5 grid, and 10 random points), on one line;
then 2000 random sets of 1 to 10 points with coordinates up to a top of
1 to 6, folded into a sum and a checksum. `rect.py` mirrors the ★ arm,
and its output is byte-identical.

```
[4, -1, 2, -1, -1, 8]
[2500, 2500, -1]
2000 random sets: sum -1066, checksum 911019500
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every box on the coordinate grid, `x1 < x2` and `y1 <
y2` from 0 to the top, kept when all four of its corners are points and
the points on it or inside it number exactly four; the largest area, or
-1. It draws 2000 random sets of 1 to 8 distinct points with coordinates
up to a top of 1 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1 or a positive area at most the top squared; with fewer than four points, -1 |
| P3 | the points listed in reverse: the same answer |
| P4 | every x mirrored to the top less x: the same answer |
| P5 | every point's x and y swapped: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 sets, sum -1328: checksum 582669161, 60000 checks over 5
arms: 0 failures` under every lane in Verification. A Python reading of
the same sets, every four points tried, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 first built the prefix sums without taking
off the corner counted twice, which no property could judge: the sums
then grow as fast as the number of paths to each cell, past what an
`i64` holds, and every lane stopped on an overflow. It was replaced by a
box's count with its corner left out.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a point on an edge not counted as in the way | P1 177, P6 177 |
| M2 | ★: one of the other two corners not checked | P1 198, P4 316, P5 332, P6 198 |
| M3 | quads: the box's crowding not checked | P1 200, P6 200 |
| M4 | quads: a point on an upright edge not taken as in the way | P1 86, P5 128, P6 86 |
| M5 | prefix: a box's count without its corner added back | P1 292, P6 292 |
| M6 | prefix: the box count allowed above four | P1 200, P6 200 |
| M7 | columns: a right column holding more than the two still taken | P1 36, P4 48, P5 54, P6 36 |
| M8 | columns: the search going on past the first column in the band | P1 115, P5 141, P6 115 |
| M9 | solution: the area measured one short in x | P1 292, P2 256, P5 60, P6 292 |
| M10 | solution: the points inside counted with strict bounds on y | P1 292, P5 1, P6 292 |

## Benchmarks

The bench runs the ★ arm on 10 points, the constraints' most, on a grid
from 0 to 4 so that rectangles are common, drawn once; then 300000
rounds, the r-th moving one point to a place no point holds and
answering again, in all five languages. Every implementation prints
`300000 rounds over 10 points: sum 97130, checksum 226752035`. Each call
builds a hash set of the points: Kāra's `Set`, Rust's `HashSet`, Go's
map, and in C a hash set of its own, open addressing, grown at half
full, made and freed each call.

BENCHTAB

## Verification

All five arms print the same output as `rect.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: a `Set[(i64, i64)]`
collected from a `map` and read with `contains((x1, y2))`, `best =
Some(best.map_or(area, |b| max(b, area)))`, `let four = [i, j, k, l];`
read with `four.iter().map(..)` and `four.contains(q)`, a block closure
`|q| { let p = points[q].clone(); .. }` inside `all`,
`Vec.filled(102, Vec.filled(102, 0))` updated by `+=` through two
indexes, a closure `point` that calls the closure `count`, `xs[i +
1..].iter()` inside a loop over `xs.iter().enumerate()`,
`columns.entry(p[0]).or_insert(Vec.new()).push(p[1])` on a `SortedMap`,
`for ys in columns.values_mut() { ys.sort(); }`, and `left.windows(2)`.
In the bench, `points[r % 10] = fresh(mut seed, points, 4);`, which
reads `points` on the right of a write to it, passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 27 fixes; a second run found nothing left. `use
std::collections::HashSet;` became `struct Solution {}`;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]` and `HashSet<(i32, i32)>`
`Set[(i32, i32)]`; `let mut ans = -1;` became `let mut ans: i32 = -1;`;
every `&&` became `and`; `set.contains(&(x1, y2))` lost its `&`; and in
the glue `&Vec<Vec<i64>>` became `ref`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`ans.max(..)` and `inside == 4` on a count passed as written.
