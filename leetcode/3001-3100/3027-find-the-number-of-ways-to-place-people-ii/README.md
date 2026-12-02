# 3027. Find the Number of Ways to Place People II

You are given a 2D array `points` of size `n x 2` representing integer
coordinates of some points on a 2D plane, where `points[i] = [xi,
yi]`.

We define the **right** direction as positive x-axis (**increasing
x-coordinate**) and the **left** direction as negative x-axis
(**decreasing x-coordinate**). Similarly, we define the **up**
direction as positive y-axis (**increasing y-coordinate**) and the
**down** direction as negative y-axis (**decreasing y-coordinate**).

You have to place `n` people, including Alice and Bob, at these points
such that there is **exactly one** person at every point. Alice wants
to be alone with Bob, so Alice will build a rectangular fence with
Alice's position as the **upper left corner** and Bob's position as the
**lower right corner** of the fence (**Note** that the fence **might
not** enclose any area, i.e. it can be a line). If any person other
than Alice and Bob is either **inside** the fence or **on** the fence,
Alice will be sad.

Return *the number of **pairs of points** where you can place Alice and
Bob, such that Alice **does not** become sad on building the fence*.

```
points = [[1, 1], [2, 2], [3, 3]]  ->  0
points = [[6, 2], [4, 4], [2, 6]]  ->  2
points = [[3, 1], [1, 3], [1, 1]]  ->  2
```

**Constraints:** `2 <= n <= 1000`; `points[i].length == 2`; `-10^9 <=
points[i][0], points[i][1] <= 10^9`; all `points[i]` are distinct.

The same question as 3025 with n up to 1000 and coordinates across
±10^9, so neither 3025's O(n^3) arms nor its 51 by 51 grid carry over.

## Approaches

| file | mechanism |
|---|---|
| `people.kara` ★ | the points sorted by x rising and, at one x, y falling, so every point B that can sit lower right of A comes after it. Walking on from A, a point no higher than A counts when it stands above every such point already passed, the highest passed starting at `i64.MIN`. O(n^2) |
| `people_rows.kara` | the same walk turned on its side: sorted by y falling and, at one y, x rising; walking on from A over `rows[i + 1..]`, a point no further left than A counts when it stands left of every such point already passed. O(n^2) |
| `people_grid.kara` | the coordinates squeezed to their ranks with `sort`, `dedup` and `partition_point`, so the plane becomes an n by n grid, summed into a two-dimensional prefix table; a pair counts when its rectangle holds exactly the two of them. O(n^2) |
| `people_scan.kara` | the ★'s inner walk as an iterator: the points no higher than A kept with `filter`, `scan` carrying the highest passed and yielding whether each point rose above it, and `filter` with `count` adding up the ones that did. O(n^2) |
| `people_solution.kara` | a Rust solution as LeetCode's Rust users write it: `points.sort_by_key(|p| (p[0], -p[1]))` on a tuple key, and the highest y passed as an `Option<i32>` tested with `map_or`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
points, LeetCode's most, down a staircase, up one line, and scattered
over the whole plane; then the pairs' sum and a checksum over 20000
random sets of 2 to 30 distinct points on a grid of side 3, 8 or 2 *
10^9 + 1 centred on 0. `people.py` mirrors the ★ arm and its output is
byte-identical.

```
0 2 2
999 999 5571
20000 random sets: 378954 pairs, checksum 275728691
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every ordered pair with A upper left of B, and every
other point asked with `any` whether it lies in their rectangle, the
border included, the pair counted when none does. It draws 2000 random
sets of 2 to 12 distinct points on a grid of side 3, 6 or 2001 centred
on 0, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the points given in reverse order: the same answer |
| P3 | every point (x, y) moved to (-y, -x), which keeps upper left upper left: the same answer |
| P4 | every point moved 999990000 right and as far down, near the corner of LeetCode's range: the same answer |
| P5 | 0 <= the answer <= n (n - 1) / 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 sets, 13351 pairs: checksum 606369062,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same sets gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the highest passed raised by every point no higher than A | P1 881, P3 439, P6 881 |
| M2 | ★: a point level with A not counted | P1 1038, P3 819, P6 1038 |
| M3 | rows: at one y, x sorted falling | P1 769, P3 685, P6 769 |
| M4 | rows: a point level with the leftmost passed counted | P1 806, P3 659, P6 806 |
| M5 | grid: the prefix table's first row never summed | P1 628, P3 617, P6 628 |
| M6 | grid: the rectangle's left column left out | P1 1911, P3 617, P6 1911 |
| M7 | scan: the highest passed never raised | P1 1492, P6 1492 |
| M8 | scan: points higher than A let through | P1 1301, P3 1082, P6 1301 |
| M9 | solution: at one x, y sorted rising | P1 711, P3 685, P6 711 |
| M10 | solution: the highest passed kept at the first point | P1 871, P3 848, P6 871 |

## Benchmarks

The bench draws 20 sets of 1000 distinct points, LeetCode's most,
scattered over its whole range, all first, then answers each 5 times
by the ★ arm in all five languages, every answer folded into the
checksum. Kāra, Rust, Go and Python hold each point as a two-element
list and keep the drawn points distinct with a set; C holds a point as
a struct of two `int64_t` and checks each new point against those
drawn. Every implementation prints `20 sets of 1000 points, 5 rounds:
checksum 998489399`.

BENCHTAB

## Verification

All five arms print the same output as `people.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: a slice
`rows[i + 1..].iter()` inside `enumerate`, tuples of ranks compared
with `==` and destructured in `for (ax, ay) in ranked.iter()`,
`partition_point` inside a `map` closure, and a `scan` whose closure
returns `Some((state, item))` as Kāra's `scan` takes it, with
`i64.MIN` as its start. The harness's `Set[(i64, i64)]` of drawn
points and `side * side` at 2 * 10^9 + 1, about 4 * 10^18, passed too.

LeetCode's Rust template took 19 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `mut
points: Vec<Vec<i32>>` became `points: own Vec[Vec[i32]]` with a `let
mut points = points`; `Option<i32>` and `Vec<..>` took brackets; `&&`
became `and`; the `&Vec<Vec<i64>>` parameter became `ref
Vec[Vec[i64]]`, the `|&x|` lost its `&`, `Solution::` took `.` and the
final `as i64` went. `sort_by_key` with a tuple key holding `-p[1]`
and `highest.map_or(true, |h| y > h)` passed as written.
