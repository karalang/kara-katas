# 3025. Find the Number of Ways to Place People I

You are given a 2D array `points` of size `n x 2` representing integer
coordinates of some points on a 2D plane, where `points[i] = [xi,
yi]`.

Count the number of pairs of points `(A, B)`, where

- `A` is on the **upper left** side of `B`, and
- there are no other points in the rectangle (or line) they make
  (**including the border**).

Return the count.

```
points = [[1, 1], [2, 2], [3, 3]]  ->  0
points = [[6, 2], [4, 4], [2, 6]]  ->  2
points = [[3, 1], [1, 3], [1, 1]]  ->  2
```

**Constraints:** `2 <= n <= 50`; `points[i].length == 2`; `0 <=
points[i][0], points[i][1] <= 50`; all `points[i]` are distinct.

Upper left takes in the same column and the same row: `A.x <= B.x` and
`A.y >= B.y`, as LeetCode's third example shows.

## Approaches

| file | mechanism |
|---|---|
| `place.kara` ★ | the points sorted by x rising and, at one x, y falling, so every point B that can sit lower right of A comes after it. Walking on from A, a point no higher than A counts when it stands above every such point already passed, since any of those would sit in the rectangle; the highest passed is all that needs keeping. O(n^2) |
| `place_brute.kara` | every ordered pair tried as it is asked: A upper left of B, then every other point looked at to see whether it lies in the rectangle, the border included. O(n^3) |
| `place_grid.kara` | the points marked on the 51 by 51 grid and summed into a two-dimensional prefix table, so any rectangle's count is four lookups through a closure; a pair counts when its rectangle holds exactly the two of them. O(n^2 + 51^2) |
| `place_frontier.kara` | for each A, the points lower right of it gathered first; a point in the rectangle of A and B is one of those that sits upper left of B, so B counts when no other gathered point does: the frontier, found with `filter` and `any`. O(n^3) |
| `place_solution.kara` | a Rust solution as LeetCode's Rust users write it: `points.sort_unstable_by(|a, b| a[0].cmp(&b[0]).then(b[1].cmp(&a[1])))` and the highest y passed starting at `i32::MIN`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
points, LeetCode's most, down a staircase and then up one line; then
the pairs' sum and a checksum over 20000 random sets of 2 to 30
distinct points on a grid of side 3, 8 or 51. `place.py` mirrors the ★
arm and its output is byte-identical.

```
0 2 2
49 49
20000 random sets: 373560 pairs, checksum 866197104
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the points put in a `Set[(i64, i64)]`, and for every
ordered pair with A upper left of B, every lattice cell of their
rectangle, the border included, looked up, the pair counted when only
A and B are found. It draws 2000 random sets of 2 to 10 distinct points
on a grid of side 3, 6 or 40, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the points given in reverse order: the same answer |
| P3 | every point (x, y) moved to (50 - y, 50 - x), which keeps upper left upper left: the same answer |
| P4 | every point moved 7 right and 3 up: the same answer |
| P5 | 0 <= the answer <= n (n - 1) / 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 sets, 11697 pairs: checksum 615537919,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same sets gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M6 first left the corner term out of the prefix
table: the sums then double along every row and column until they pass
the range of `i64`, and both lanes stopped on the overflow check, a kill
by crash. It was replaced with the edit in the table, which leaves an answer
to compare.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: at one x, the lower point sorted first | P1 868, P3 895, P6 868 |
| M2 | ★: the highest passed never raised | P1 1498, P6 1498 |
| M3 | brute: a point on the left border not in the rectangle | P1 895, P3 829, P6 895 |
| M4 | brute: B counted as a point inside | P1 1918, P6 1918 |
| M5 | grid: the top row of the rectangle left out | P1 1913, P3 801, P6 1913 |
| M6 | grid: the points with x = 0 never summed into the table | P1 516, P3 516, P4 516, P6 516 |
| M7 | frontier: points straight below A not gathered | P1 1183, P3 1066, P6 1183 |
| M8 | frontier: a point straight above B not in the way | P1 906, P3 811, P6 906 |
| M9 | solution: a point level with A not counted | P1 1164, P3 1066, P6 1164 |
| M10 | solution: the highest passed starting at 0 | P1 1012, P3 1012, P4 1012, P6 1012 |

## Benchmarks

The bench draws 20000 sets of 50 distinct points on the 51 by 51 grid,
LeetCode's most, all first, then answers each 5 times by the ★ arm in
all five languages, every answer folded into the checksum. Kāra, Rust,
Go and Python hold each point as a two-element list, as LeetCode gives
it, and copy the set before sorting; C holds a point as a struct of
two `int64_t` and copies the set with `memcpy`. Every implementation
prints `20000 sets of 50 points, 5 rounds: checksum 763553387`.

BENCHTAB

## Verification

All five arms print the same output as `place.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The harness first built its points with Rust's `vec![x, y]`; the check
refused it and `karac fix` rewrote each to `[x, y]`, three edits, which
`push` and `collect` take into a `Vec[Vec[i64]]`. The grid arm wrote
its rectangle lookup as `|x0: i64, y0: i64, x1: i64, y1: i64| -> i64
{ .. }`; the check refused the closure's return type (E0001) and `karac
fix` took the `-> i64` off. The other three arms checked clean as
written: `sort_by` with `a[0].cmp(b[0]).then(b[1].cmp(a[1]))`, `break`
out of an inner loop, and `filter` with `any` over a `Vec` of tuples
compared with `!=`.

LeetCode's Rust template took 21 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `mut
points: Vec<Vec<i32>>` became `points: own Vec[Vec[i32]]` with a `let
mut points = points`; `sort_unstable_by` became `sort_by`, and the
`&b[0]` and `&a[1]` inside `cmp` lost their `&`; `i32::MIN` and
`Solution::` took `.`; `&&` became `and`; `Vec<..>` became `Vec[..]`,
the `&Vec<Vec<i64>>` parameter `ref Vec[Vec[i64]]`, the `|&x|` lost its
`&`, and the final `as i64` went.
