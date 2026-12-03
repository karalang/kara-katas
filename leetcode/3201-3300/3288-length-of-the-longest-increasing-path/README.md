# 3288. Length of the Longest Increasing Path

You are given a 2D array of integers `coordinates` of length `n` and an
integer `k`, where `0 <= k < n`. `coordinates[i] = [xi, yi]` indicates
the point `(xi, yi)` in a 2D plane. An increasing path of length `m` is
defined as a list of points `(x1, y1), (x2, y2), ..., (xm, ym)` such
that `xi < xi + 1` and `yi < yi + 1` for all `i` where `1 <= i < m`,
and `(xi, yi)` is in the given coordinates for all `i`. Return the
maximum length of an increasing path that contains `coordinates[k]`.

```
coordinates = [[3,1],[2,2],[4,1],[0,0],[5,3]], k = 1  ->  3
coordinates = [[2,1],[7,0],[5,6]], k = 2              ->  2
```

**Constraints:** `1 <= n == coordinates.length <= 10^5`,
`coordinates[i].length == 2`, `0 <= coordinates[i][0],
coordinates[i][1] <= 10^9`, all elements in `coordinates` are distinct,
`0 <= k <= n - 1`.

## Approaches

Before point k a path holds only points below and left of it, after it
only points above and right of it, so the answer is a longest
increasing chain on each side plus one; or, over every point, the
longest chain ending at k plus the longest starting at k, less one.

| file | mechanism |
|---|---|
| `path.kara` ★ | the two sides split out, each sorted by x with ties by y falling, and patience sorting on y by `partition_point`. O(n log n) |
| `path_fenwick.kara` | the longest chain ending at every point from a Fenwick tree of prefix maxima over the ranked y values, a whole group of one x answered before any of it is stored; the same walk on the points turned around for the longest starting. O(n log n) |
| `path_sorted.kara` | the same split, the patience tails in a `SortedSet`: each y replaces the smallest tail at or above it, and the set's size is the chain. O(n log n) |
| `path_ends.kara` | patience sorting over every point, the slot a point takes giving the longest chain ending at it, by a hand-written binary search; once forward and once turned around. O(n log n) |
| `path_solution.kara` | a Rust solution as LeetCode's Rust users write it: the two sides into `vec![]`s and a nested `fn lis` by `partition_point`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one point, a diagonal of ten, and a column of three through k
that a path can use only once), on one line; 100000 points, the
constraints' most, with coordinates up to 10^9, asked at two k, and
about 100000 more on a narrow band along the diagonal, on one line;
then 2000 random sets of 1 to 12 points with coordinates 0 to 9, so
that equal x and equal y are common, folded into a sum and a checksum.
`path.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 2, 1, 10, 3]
[531, 563, 73049]
2000 random sets: length sum 4747, checksum 880766217
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subset of the points, by bitmask, taken in order
of x, counted when it holds point k and both x and y rise strictly
along it, and the largest such count. It draws 2000 random sets of 1
to 8 distinct points with coordinates 0 to 5, with k among them, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer is at least 1 and at most the number of distinct x values and of distinct y values |
| P3 | the points listed in reverse, k following its point: the same answer |
| P4 | the points transposed: the same answer |
| P5 | the points mirrored to (5 - x, 5 - y): the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 sets, length sum 3740: checksum 78755311, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same sets, over every subset, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: ties of x ordered by y rising | P1 222, P2 32, P4 343, P6 222 |
| M2 | ★: a point of k's own x let in before it | P1 277, P2 35, P4 490, P5 526, P6 277 |
| M3 | fenwick: the query reaching the point's own y | P1 748, P2 174, P4 953, P6 748 |
| M4 | fenwick: the starting walk with x not turned around | P1 908, P2 14, P4 1136, P5 1377, P6 908 |
| M5 | sorted: only a tail strictly above y given up | P1 70, P4 92, P5 88, P6 70 |
| M6 | sorted: ties of x ordered by y rising | P1 222, P2 32, P4 343, P6 222 |
| M7 | ends: the binary search passing equal tails | P1 748, P2 174, P4 953, P6 748 |
| M8 | ends: the backward walk with y not turned around | P1 932, P2 12, P4 1136, P5 1401, P6 932 |
| M9 | solution: partition_point passing equal tails | P1 209, P2 45, P4 343, P6 209 |
| M10 | solution: a point of k's own y let in after it | P1 341, P2 50, P4 540, P5 552, P6 341 |

## Benchmarks

The bench runs the ★ arm on 10 sets of 100000 points, the constraints'
most, x distinct by construction and out of order, y up to 10^9, each
set asked at 8 k, all drawn before any is answered, in all five
languages. Every implementation prints `10 sets of 100000 points, 8 k
each: length sum 44082, checksum 385590942`.

BENCHTAB

## Verification

All five arms print the same output as `path.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

Three arms of my own checked clean as written: `partition_point` on a
`Vec[i64]`, a `sort_by` comparing x and then y falling, a Fenwick tree
of prefix maxima with `at & -at`, slices `order[start..stop]`, and a
hand-written binary search. In the sorted arm, `tails.range(y..)`,
Rust's open range, was refused (E0202, `range` takes both ends) with the
advice to write `range_inclusive(y, i64.MAX)`, and `karac fix` made that
edit.

In the harness, a `collect()` inside the second element of an array
literal, `((0..10).map(..).collect(), 4)`, was refused with E0516 "an
expression whose type does not lower (UnsolvedParam("C")) is not lowered
yet": the type the first element fixes does not reach it, where rustc
infers it. It is written `Vec[Vec[i64]].from_iter(..)`, the spelling
`karac fix` gives a turbofish `collect`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 29 fixes; a second run found nothing left. The nested `fn lis`
was moved to the top level, its `mut v: Vec<(i32, i32)>` becoming `v:
own Vec[(i32, i32)]` with `let mut v = v;`; `struct Solution {}` was
added; `vec![]` became `Vec.new()`; `for c in &coordinates` became `for
c in ref coordinates`; `&&` became `and`; `sort_unstable_by` became
`sort_by` and `cmp(&..)` lost its `&`; `|&t|` lost its `&`; and in the
glue `&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `Solution::` became
`Solution.` and the closing `as i64` was dropped. `let k = k as usize;`,
`.then(..)` on an ordering and `d.len() as i32` passed as written.
