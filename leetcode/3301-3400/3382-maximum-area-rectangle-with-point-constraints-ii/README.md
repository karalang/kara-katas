# 3382. Maximum Area Rectangle With Point Constraints II

You are given distinct points on a plane as two arrays, `xCoord` and
`yCoord`. Find the largest area of a rectangle with edges parallel to
the axes whose four corners are among the points and which holds no
other point, inside or on its edges. Return -1 if there is none.

```
xCoord = [1,1,3,3],     yCoord = [1,3,1,3]      ->  4
xCoord = [1,1,3,3,2],   yCoord = [1,3,1,3,2]    ->  -1
xCoord = [1,1,3,3,1,3], yCoord = [1,3,1,3,2,2]  ->  2
```

**Constraints:** `1 <= xCoord.length == yCoord.length <= 2 * 10^5`,
`0 <= xCoord[i], yCoord[i] <= 8 * 10^7`, the points distinct.

## Approaches

| file | mechanism |
|---|---|
| `rect.kara` ★ | the points swept column by column, a Fenwick tree over the ranks of the y values counting the points passed; a rectangle with nothing else on it has on its left and right edges two points next to each other in their column, so a `Map` keeps each such pair's last column and the count between its two y values by then, and the pair seen again makes a rectangle exactly when that count has not grown. O(n log n) |
| `rect_neighbours.kara` | every point's neighbour above in its column and to its right in its row, from the points sorted both ways; a corner whose neighbour above, then right, is its neighbour right, then above, fixes a rectangle, and every such rectangle's points are counted offline, four corner counts by inclusion and exclusion, the queries sorted and answered by a sweep with a Fenwick tree. O(n log n) |
| `rect_latest.kara` | no map: a segment tree over the y ranks, a `struct` with its own `impl`, holds the last column each y was seen in, and each y remembers the y above it there; a pair in the current column closes a rectangle when both were last seen next to each other in one column and the latest column over every y between them is that one. The columns read with `chunk_by` and the pairs with `windows(2)`. O(n log n) |
| `rect_merge.kara` | the candidates as in the sweep, each pair's last column kept in a `Map`, but each rectangle counted on its own, by a merge sort tree over the points sorted by x, each node's y values merged in order and counted by `partition_point` in O(log^2 n) nodes, through a closure. O(n log^2 n) |
| `rect_solution.kara` | a Rust solution as LeetCode's Rust users write it: the points as `(i32, i32)` sorted with `sort_unstable`, the y values ranked by `binary_search(&y).unwrap()`, a Fenwick tree of two `fn`s nested in the method stepping by `i & i.wrapping_neg()`, and a `HashMap<(usize, usize), (i32, i64)>` of each pair's last column and count; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (too few points, a rectangle with a point on its edge, and two
rectangles side by side), on one line; then `2 * 10^5` points, the
constraints' most, coordinates up to `8 * 10^7` (a 400 by 500 grid with
columns 1 to 200000 apart and rows 1 to 160000, a fifth of the places
on a 1000 by 1000 lattice 80000 apart, and two columns `8 * 10^7` apart
with 100000 points each, 1 to 799 apart), on one line; then 2000 random
sets of 1 to 12 points with coordinates up to a top of 1 to 6, folded
into a sum and a checksum. `rect.py` mirrors the ★ arm, and its output
is byte-identical.

```
[4, -1, 2, -1, -1, 8]
[31715320032, 192000000000, 63920000000]
2000 random sets: sum -904, checksum 108024272
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every box on the coordinate grid, `x1 < x2` and `y1 <
y2` from 0 to the top, kept when all four of its corners are points and
the points on it or inside it number exactly four; the largest area, or
-1. It draws 2000 random sets of 1 to 10 distinct points with
coordinates up to a top of 1 to 6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1 or a positive area at most the top squared; with fewer than four points, -1 |
| P3 | the points listed in reverse: the same answer |
| P4 | every y mirrored to the top less y: the same answer |
| P5 | every x doubled and every y tripled plus `7 * 10^7`: six times the answer, or -1 still |
| P6 | each arm agrees with at least three of the other four |

P5 moves the points near the top of the constraints' range, where the
ranks the sweeps use stand for values far apart. It prints `2000 sets,
sum -1083: checksum 195476773, 60000 checks over 5 arms: 0 failures`
under every lane in Verification. A Python reading of the same sets,
every four points tried, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a pair's count stored before its column is added | P1 364, P6 364 |
| M2 | ★: the count between a pair taken without its lower y | P1 404, P4 86, P6 404 |
| M3 | neighbours: the fourth corner not checked from both sides | P1 94, P4 182, P6 94 |
| M4 | neighbours: the count's left side taken at x1, not before it | P1 364, P6 364 |
| M5 | latest: the y above not checked | P1 42, P6 42 |
| M6 | latest: the latest column read over the pair's ends alone | P1 6, P6 6 |
| M7 | merge: a run of x taken without its last column | P1 383, P6 383 |
| M8 | merge: a pair's last column never updated | P1 4, P6 4 |
| M9 | solution: the area measured one short in y | P1 364, P2 307, P5 364, P6 364 |
| M10 | solution: a column cut where y changes, not x | P1 368, P2 4, P4 5, P6 368 |

## Benchmarks

The bench runs the ★ arm on `2 * 10^5` points, the constraints' most, a
fifth of the places on a 1000 by 1000 lattice 80000 apart, drawn once;
then 5 rounds, the r-th moving one point off the lattice to a y of its
own and answering again, in all five languages. Every implementation
prints `5 rounds over 200000 points: sum 960000000000, checksum
718368399`. Kāra, Rust and Go keep the pairs in their own hash maps, as
the ★ arm does, and draw the points through a hash set; C keeps the
pairs in a table of its own, open addressing, grown at half full, and
marks the places drawn in an array of `10^6` flags.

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

Two arms of my own checked clean as written: `i & -i` on an `i64`,
`order.sort_by_key(|i| (x_coord[i], y_coord[i]))`,
`ys.partition_point(|y| y < y_coord[i])` inside a `map` over
`order[start..end].iter()`, `if let Some((x0, seen)) = last.get((lo,
hi))` with both read as numbers, `last[(lo, hi)] = (x, ..)` on a `Map`
keyed by a tuple, a `Vec[(i64, i64, i64, i64)]` of queries sorted with
`sort()` and walked as `for (x, y, k, sign) in queries.iter()`, and a
`zip(..).filter(|(_, c)| c == 4).map(..).max().unwrap_or(-1)`. The other
two were written with Rust's patterns: `fn set(mut self, ..)` drew
E0001, a receiver that writes being `mut ref self`, and `let (mut l, mut
r) = ..` and `let (mut i, mut j) = ..` drew E0001, `mut` going before
the whole pattern; `karac fix` rewrote them, reporting 4 fixes in the
segment tree arm and 3 in the merge arm. Their `points.chunk_by(|a, b|
a.0 == b.0)`, `column.windows(2)`, an `if .. else` as the value
assigned to `above[rank]`, `Vec.filled(2 * size, Vec.new())` of
`Vec[i64]`, `(1..size).rev()`, and a closure `count` that reads the
tree and calls `partition_point` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 65 fixes; a second run found nothing left. The two `fn`s nested
in the method were moved out to the top level, their `mut i: usize`
parameters becoming `i: i64` with `let mut i = i;`, `&mut Vec<i64>`
becoming `mut ref Vec[i64]` and `&Vec<i64>` `ref Vec[i64]`; `use
std::collections::HashMap;` became `struct Solution {}`; `Vec<i32>`
became `Vec[i32]`, `Vec<(i32, i32)>` `Vec[(i32, i32)]` and `Vec<usize>`
`Vec[i64]`; both `sort_unstable`
became `sort`; `vec![0i64; m + 1]` became `Vec.filled(m + 1, 0)`;
`HashMap<(usize, usize), (i32, i64)>` became `Map[(i64, i64), (i32,
i64)]` and `HashMap::new()` `Map.new()`; `&&` became `and`; `|&(_, y)|`
and `binary_search(&y)` lost their `&`; `if let Some(&(px, c)) =
last.get(&(lo, hi))` became `if let Some((px, c)) = last.get((lo,
hi)).cloned()`; `sum(&bit, ..)` became `sum(bit, ..)`, `for &r in &col`
became `for r in ref col` and `add(&mut bit, r)` `add(mut bit, r)`; and
in the glue `&Vec<i64>` became `ref`, `|&x|` and `|&y|` lost their `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`i & i.wrapping_neg()`, `ys.binary_search(y).unwrap()` (Kāra's returns
an `Option`, which `unwrap` reads the same as Rust's `Ok`), `pts[i..j]`
and `(x - px) as i64 * (ys[hi] - ys[lo]) as i64` passed as written.
