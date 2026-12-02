# 3102. Minimize Manhattan Distances

You are given an array `points` representing integer coordinates of
some points on a 2D plane, where `points[i] = [xi, yi]`.

The distance between two points is defined as their Manhattan
distance.

Return *the **minimum** possible value for **maximum** distance between
any two points by removing exactly one point*.

```
points = [[3,10],[5,15],[10,2],[4,4]]  ->  12
points = [[1,1],[1,1],[1,1]]           ->  0
```

**Constraints:** `3 <= points.length <= 10^5`; `points[i].length ==
2`; `1 <= points[i][0], points[i][1] <= 10^8`.

## Approaches

Turned 45 degrees, `|x1 - x2| + |y1 - y2|` is the larger of `|s1 - s2|`
and `|d1 - d2|` with `s = x + y` and `d = x - y`, so the farthest pair
of a set is the larger of the spread of its s values and the spread of
its d values. Every arm measures spreads; they differ in how they find
them without each removed point.

| file | mechanism |
|---|---|
| `manhattan.kara` ★ | only removing a point at one of the four extremes (least and greatest s, least and greatest d) can shrink a spread, so those candidates, found with `min_by_key` and `max_by_key`, are each removed and the spreads measured again over the rest. O(n) |
| `manhattan_top2.kara` | the two least and two greatest of s and of d, each with its point, in a struct; removing point i leaves each extreme as the first of its pair unless that is i. Every removal in O(1). O(n) |
| `manhattan_multiset.kara` | s and d as two multisets, `SortedMap`s from value to count: each point is taken out of both, the spreads read from `first()` and `last()`, and the point put back. O(n log n) |
| `manhattan_brute.kara` | every removal tried: the other points collected as a `Vec[ref Vec[i64]]` by `filter` and `map`, and their s and d spreads measured. O(n^2). **It does not run**: B-2026-12-02-206, below |
| `manhattan_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(s, index)` and `(d, index)` pairs sorted, and for each removal each end read from the first or second entry, stepping past the removed point; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 2000 points
with coordinates from 1 to 10^8, and the same with one point moved to
(10^8, 1); then 5000 random sets of 3 to 30 points with coordinates
from 1 to 100, the answers summed and a checksum. `manhattan.py`
mirrors the ★ arm, and its output is byte-identical.

```
12 0
197259821 197259821
5000 random sets: distance sum 634849, checksum 787734706
```

**`manhattan_brute.kara` checks clean and does not run.** Its `map`
closure hands back `ref points[i]`, a borrow into the `Vec` the arm
itself only borrows, and every lane stops in the MIR borrow check of
the library's `IterMap.next`: "the result borrows (*_1).1, which the
receiver owns". That is the `ref` element form of kara
`B-2026-12-02-206` (found there with a `Str` view, and in kata 3093
with `filter_map`); three lines over a local `Vec` stop the same way.
The arm keeps the borrow, the natural form. Its logic was checked by a
copy made only for that, with `points[i].clone()` collected into a
`Vec[Vec[i64]]`, which prints the same output as the other arms; the
differential below fails to build for the same reason, and its results
here are from the same kind of copy.

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every point removed in turn, every pair of the rest
measured as `|x1 - x2| + |y1 - y2|`, the farthest kept, and the least
of those over the removals. It draws 2000 random sets of 3 to 9 points
with coordinates from 1 to 20, all before any arm answers.

| | property |
|---|---|
| P1 | the distance is the literal reading's |
| P2 | every point's x and y swapped: the same distance |
| P3 | every point moved by (1000, 7): the same distance |
| P4 | a copy of the first point added: no smaller |
| P5 | between 0 and the farthest pair of all the points |
| P6 | each arm agrees with at least three of the other four |

The differential's copy prints `2000 sets, distance sum 35214:
checksum 248960276, 60000 checks over 5 arms: 0 failures` under every
lane in Verification, and a Python reading of the same sets, every
pair for every removal, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. They ran on the differential's copy with the
brute arm's borrow copied, since the committed differential does not
build (B-2026-12-02-206). M3 first dropped the old smallest instead of
keeping it as the second, left the second at i64.MAX and stopped on an
integer overflow; it was replaced by the one listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the largest x - y never a candidate | P1 264, P2 527, P6 264 |
| M2 | ★: the point after the candidate skipped | P1 981, P2 67, P6 981 |
| M3 | top2: the new smallest written over the second as well | P1 874, P2 863, P6 874 |
| M4 | top2: the highest kept even when removed | P1 897, P2 861, P6 897 |
| M5 | multiset: a value left behind at count 0 | P1 1948, P6 1948 |
| M6 | multiset: only x + y measured | P1 1460, P6 1460 |
| M7 | brute: x + y spread taken down to the least x - y | P1 2000, P2 1900, P3 2000, P5 1763, P6 2000 |
| M8 | brute: the next point removed instead | P1 301, P6 301 |
| M9 | solution: the largest x + y kept even when removed | P1 493, P6 493 |
| M10 | solution: the low end of x - y read the wrong way round | P1 1161, P2 1048, P6 1161 |

## Benchmarks

The bench runs the ★ arm at the statement's size. It builds 20 sets of
100000 points with coordinates from 1 to 10^8, all first, then answers
each, in all five languages, every answer folded into the checksum. The
C and Go mirrors find the four candidates in one loop with the same
ties as `min_by_key` (the first least) and `max_by_key` (the last
greatest). Every implementation prints `20 sets of 100000 points:
checksum 905968310`.

BENCHTAB

## Verification

The four arms that run print the same output as `manhattan.py` under
`karac __mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error, and so does the copy of the brute arm described above. `karac
run` and a `karac build` binary print the same output for them, the
differential's copy and the bench. `karac check` reports nothing on any
of them, the brute arm and the committed differential included, and
`karac fix` has nothing left to change; the brute arm and the committed
differential stop in the MIR borrow check under every lane and in
`karac build` (B-2026-12-02-206). Checked at kara `a57395b39`.

## Writing it

The multiset arm first read its ends with Rust's `first_key_value()`
and `last_key_value()`; `karac check` refused both with E0236, naming
Kāra's `first()` and `last()` (`docs/library/collections.md`), and
`karac fix` wrote them. The other three arms of my own and the
differential checked clean as written.

LeetCode's Rust template took 21 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<..>` became `Vec[..]`,
and the pairs' `usize` index became `i64`; `i32::MAX` became
`i32.MAX`; in the glue `&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, the
inner closure's `|&x|` became `|x|`, `Solution::` became `Solution.`
and the `as i64` on the `i32` answer was dropped.
