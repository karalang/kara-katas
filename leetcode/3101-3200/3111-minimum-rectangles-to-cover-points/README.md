# 3111. Minimum Rectangles to Cover Points

You are given a 2D integer array `points`, where `points[i] = [x_i,
y_i]`, and an integer `w`. Cover all the points with rectangles. Each
rectangle has its lower end at some point `(x1, 0)` and its upper end
at some point `(x2, y2)`, where `x1 <= x2`, `y2 >= 0`, and `x2 - x1 <=
w`. A point is covered by a rectangle if it lies within or on the
boundary of the rectangle.

Return the **minimum** number of rectangles needed so that each point
is covered by at least one rectangle. A point may be covered by more
than one rectangle.

```
points = [[2,1],[1,0],[1,4],[1,8],[3,5],[4,6]],        w = 1  ->  2
points = [[0,0],[1,1],[2,2],[3,3],[4,4],[5,5],[6,6]],  w = 2  ->  3
points = [[2,3],[1,2]],                                w = 0  ->  2
```

**Constraints:** `1 <= points.length <= 10^5`; `0 <= x_i, y_i <=
10^9`; `0 <= w <= 10^9`; all pairs `(x_i, y_i)` are distinct.

## Approaches

A rectangle's height is free, so only x matters: the task is to cover
the x values with the fewest intervals of width `w`. Sorted, the
leftmost x not yet covered has to start some interval, and starting it
exactly there reaches furthest.

| file | mechanism |
|---|---|
| `cover.kara` ★ | x sorted, then one pass: a value past the current reach opens a rectangle reaching `x + w`. O(n log n) |
| `cover_set.kara` | the distinct x in a `SortedSet`, walked with the same greedy, the reach an `Option` matched with a guard. O(n log n) |
| `cover_jump.kara` | x sorted, and from each rectangle's first value `partition_point` jumps past everything within `w`. O(n log n) |
| `cover_dp.kara` | dynamic programming from the right over sorted x: covering `i..` takes one rectangle plus the cover of everything past `xs[i] + w`, found by a pointer that only moves left. O(n log n) |
| `cover_solution.kara` | a Rust solution as LeetCode's Rust users write it: the x values `sort_unstable`d, the last right edge an `i32` starting at -1, `for &x in &xs`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
random points with x up to 10^9, for `w` = 0, 10^4 and 10^7; then 20000
random sets of 1 to 30 points with x and y below 50 and `w` from 0 to
10, the counts summed and a checksum. The random sets can repeat a
point, which the constraints rule out; a repeat is covered with its
twin. `cover.py` mirrors the ★ arm, and its output is byte-identical.

```
2 3 2
99996 49404 100
20000 random point sets: rectangle sum 129039, checksum 672245382
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a rectangle can always slide right until its left edge
meets a point, so every set of rectangles with left edges at the
points' x values is tried, and the smallest set covering every point is
kept. It draws 2000 random sets of 1 to 8 points with x and y below 20
and `w` from 0 to 6, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | every point moved right by 1000: the same count |
| P3 | every x mirrored to 100 - x: the same count |
| P4 | `w` made `2w + 1`: no more rectangles |
| P5 | every point listed twice: the same count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 point sets, rectangle sum 5649: checksum
880159345, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same sets, the smallest `k`
for which some `combinations` of `k` left edges covers every x, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a point on the right edge opens a new rectangle | P1 634, P5 300, P6 634 |
| M2 | ★: the x values never sorted | P1 1291, P3 1328, P6 1291 |
| M3 | set: a value on the right edge not counted as covered | P1 518, P6 518 |
| M4 | set: every rectangle of width 0 | P1 1174, P6 1174 |
| M5 | jump: each rectangle half as wide | P1 856, P6 856 |
| M6 | jump: one rectangle per point | P1 1385, P5 2000, P6 1385 |
| M7 | dp: a point on the right edge left past the rectangle | P1 634, P5 300, P6 634 |
| M8 | dp: each rectangle covering only its own point | P1 1385, P5 2000, P6 1385 |
| M9 | solution: the edge starts at 0, x = 0 taken as covered | P1 316, P2 316, P3 316, P6 316 |
| M10 | solution: each rectangle one wider | P1 546, P6 546 |

## Benchmarks

The bench runs the ★ arm on 12 sets of 200000 random points with x up
to 10^9, built first, each answered for `w` = 0 (every distinct x its
own rectangle) and `w` = 5000 (r + 1) for the r-th set, in all five
languages, every count folded into the checksum. Each language sorts
with its own library sort (`qsort` in C, `sort.Slice` in Go). Every
implementation prints `12 sets of 200000 points, 2 widths each:
checksum 552450629`.

BENCHTAB

## Verification

All five arms print the same output as `cover.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run of
19 fixes; a second run found nothing left. `struct Solution {}` was
added; `Vec<..>` became `Vec[..]`; `sort_unstable` became `sort`; `for
&x in &xs` became `for x in ref xs`; and in the glue `&Vec<..>` became
`ref Vec[..]`, `|&x|` became `|x|`, and
`Solution::min_rectangles_to_cover_points(p, w as i32) as i64` became
`Solution.min_rectangles_to_cover_points(p, w as i32)`.
