# 3235. Check if the Rectangle Corner Is Reachable

You are given two positive integers `xCorner` and `yCorner`, and a 2D
array `circles`, where `circles[i] = [x_i, y_i, r_i]` denotes a circle
with center at `(x_i, y_i)` and radius `r_i`. There is a rectangle in
the coordinate plane with its bottom left corner at the origin and top
right corner at the coordinate `(xCorner, yCorner)`. You need to check
whether there is a path from the bottom left corner to the top right
corner such that the entire path lies inside the rectangle, does
**not** touch or lie inside **any** circle, and touches the rectangle
**only** at the two corners. Return `true` if such a path exists, and
`false` otherwise.

```
xCorner = 3, yCorner = 4, circles = [[2, 1, 1]]            ->  true
xCorner = 3, yCorner = 3, circles = [[1, 1, 2]]            ->  false
xCorner = 3, yCorner = 3, circles = [[2, 1, 1], [1, 2, 1]] ->  false
xCorner = 4, yCorner = 4, circles = [[5, 5, 1]]            ->  true
```

**Constraints:** `3 <= xCorner, yCorner <= 10^9`, `1 <= circles.length
<= 1000`, `circles[i].length == 3`, `1 <= x_i, y_i, r_i <= 10^9`.

## Approaches

The corners are cut off from each other exactly when a circle covers
one of them, or a chain of circles, each touching the next at a point
inside the rectangle, joins the left or top side to the right or bottom
side. Two circles that touch are tested for a meeting point inside the
rectangle at the point on the segment between their centres weighted
by the radii, `x1 * r2 + x2 * r1 < (r1 + r2) * xCorner`, and the same
for `y`, all in integers.

| file | mechanism |
|---|---|
| `corner.kara` ★ | union-find over the circles with two extra nodes, one for the left and top sides and one for the right and bottom; the corners are cut off when the two land in one set. O(n^2 a(n)) |
| `corner_bfs.kara` | a breadth-first search over the circles seeded with every circle touching the left or top side, stopping at one touching the right or bottom side. O(n^2) |
| `corner_labels.kara` | label propagation over adjacency lists built once: each pass lowers a circle's label to its least neighbour's until a pass changes nothing; one label held on both pairs of sides cuts the corners off. O(n^2 + n * passes) |
| `corner_flags.kara` | union by size over the circles alone, each root carrying a flag for each pair of sides, merged as the sets are. O(n^2 log n) |
| `corner_solution.kara` | a Rust solution as LeetCode's Rust users write it: `in_circle` and a recursive `dfs` declared inside the method, a `vis` vector, and the whole test in one `if` of `&&` and `||`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's four examples and four
more (a circle in the middle, a chain of three that just misses, the
same chain touching, and two circles meeting only outside the
rectangle past its far corner); 1000 circles, the constraints' most,
with coordinates up to 10^9 (a chain of touching circles from the
bottom side to the top, the same chain with one circle a unit smaller,
and 1000 small circles scattered); then 3000 random rectangles of 3 to
20 a side holding 1 to 8 circles of radius 1 to 6, folded into a
checksum. `corner.py` mirrors the ★ arm, and its output is
byte-identical.

```
[true, false, false, true, true, true, false, true]
[false, true, true]
3000 random rectangles: reachable 746, checksum 505839146
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a path looked for on a lattice a quarter unit apart,
each step to one of the eight neighbours, kept only when the segment
it walks stays clear of every circle (tested exactly, in integers) and
lands strictly inside the rectangle or on the far corner. It draws 2000
random rectangles of 3 to 5 a side holding 1 to 5 circles of radius 1
to 3, centres up to one past the far sides, all before any arm answers.
A draw in which two circles miss each other by less than one unit is
drawn again: without it, a gap of about an eighth of a unit can open
that the lattice cannot pass, and a Python prototype without the
redraw found one such rectangle in 3000, where the lattice said no and
the ★ arm yes.

| | property |
|---|---|
| P1 | the answer is the lattice reading's |
| P2 | everything mirrored across the diagonal: the same answer |
| P3 | every coordinate and radius doubled: the same answer |
| P4 | the last circle taken away, when there are two or more: a reachable corner stays reachable |
| P5 | the circles in reverse order: the same answer; a circle over the near corner added: not reachable |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 rectangles, reachable 285: checksum
70982958, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same rectangles gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: two circles that only touch left apart | P1 1, P6 1 |
| M2 | ★: the bottom side forgotten | P1 30, P2 40, P6 30 |
| M3 | bfs: the left side forgotten | P1 40, P2 40, P6 40 |
| M4 | bfs: the first circle never a seed | P1 78, P2 23, P5 29, P6 78 |
| M5 | labels: the right or bottom circle read by its own index, not its label | P1 18, P2 31, P5 38, P6 18 |
| M6 | labels: a side marked on the circle, not its label | P1 19, P2 31, P5 30, P6 19 |
| M7 | flags: the left and top flag not carried in a merge | P1 16, P2 34, P4 6, P5 24, P6 16 |
| M8 | flags: the larger set hung under the smaller | P1 34, P5 44, P6 34 |
| M9 | solution: the search never ends at the bottom side | P1 30, P2 40, P6 30 |
| M10 | solution: no search starts from the left side | P1 40, P2 40, P6 40 |

Two mutants of the first draft survived and were replaced. Dropping the
`y` half of the meeting test in the BFS arm changed no answer, and looks
equivalent: a circle reaching above the top side, left of the right
side, either touches the top side already, lies wholly above the
rectangle and touches no side, or covers the far corner, so a join made
above the top never links the left or top side to the right or bottom
side. The same holds for the `x` half with the sides swapped; the harness's eighth case needs one half or the other, not both. Cutting
the label arm to a single pass changed no answer in the 2000 rectangles,
though it is wrong: circles 0, 2 and 1 in a chain, in that order, leave
circle 1 its own label after one pass.

## Benchmarks

The bench runs the ★ arm on 40 rectangles of 5 * 10^8 to 10^9 a side,
each holding 1000 circles, the constraints' most, of radius up to a
40th of the shorter side, a circle over a corner drawn again so that no
answer comes early; all drawn before any is answered, in all five
languages. Every implementation prints `40 rectangles of 1000 circles:
reachable 14, checksum 928960410`.

BENCHTAB

## Verification

All five arms print the same output as `corner.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: tuple patterns over
`Vec[i64]` rows (`let (x, y, r) = (c[0], c[1], c[2])`), a union-find
with path halving through `mut ref Vec[i64]`, a queue kept as a `Vec`
and a head index, `next_to[i].push(j)` into a `Vec[Vec[i64]]`, `swap(mut
a, mut b)` for union by size, and `not (0..n).any(...)` for the answer.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 46 fixes; a second run found nothing left. The two functions
declared inside the method, `in_circle` and the recursive `dfs`, were
moved out to the top level, since Kāra has no nested functions. `struct
Solution {}` was added; `Vec<..>` became `Vec[..]`; every `&&` became
`and`, `||` became `or` and `!` became `not`; `i: usize` became `i:
i64`; `&Vec<Vec<i32>>` became `ref Vec[Vec[i32]]` and `&mut Vec<bool>`
became `mut ref Vec[bool]`; `vec![false; circles.len()]` became
`Vec.filled(circles.len(), false)`; the call `dfs(i, ..., &circles, &mut
vis)` became `dfs(i, ..., circles, mut vis)`; and in the glue
`&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&v|` lost its `&` and
`Solution::` became `Solution.`. The `as i64` and `as i32` casts,
`.abs()`, `circles.iter().enumerate()`, and the long conditions that
lean on `and` binding tighter than `or` passed as written.
