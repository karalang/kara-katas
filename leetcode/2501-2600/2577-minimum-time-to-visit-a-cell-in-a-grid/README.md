# 2577. Minimum Time to Visit a Cell In a Grid

You are given an `m x n` matrix `grid` of non-negative integers, where
`grid[row][col]` is the earliest time at which the cell can be entered.
You start in the top-left cell at time 0 and must move to an adjacent
cell (up, down, left or right) every second; staying put is not
allowed. Return the earliest time you can be in the bottom-right cell,
or `-1` if you never can.

```
grid = [[0,1,3,2],[5,1,2,5],[4,3,8,6]]  ->  7
grid = [[0,2,4],[3,2,1],[1,0,4]]        ->  -1
```

**Constraints:** `2 <= m, n <= 1000`; `4 <= m * n <= 10^5`;
`0 <= grid[i][j] <= 10^5`; `grid[0][0] == 0`.

## Approaches

| file | mechanism |
|---|---|
| `visit.kara` ★ | unless both cells next to the start open after time 1, the walk can always step back and forth to pass time, two seconds a bounce, so a cell reached early is entered at its own time, or one later to match the parity; Dijkstra over the cells with a `PriorityQueue` of (time, row, column). O(mn log mn) |
| `visit_sorted.kara` | Dijkstra with a `SortedSet` of (time, row, column) as the frontier: a better time for a cell takes its old entry out, so each cell is in the set at most once and `pop_first` always settles one. O(mn log mn) |
| `visit_naive.kara` | relaxation to a fixed point: sweep every cell and every neighbour, lowering a neighbour's time whenever this cell gives a better one, with the wait counted out two seconds at a time, until a whole sweep lowers nothing. O((mn)^2) at worst |
| `visit_rec.kara` | recursion: Dijkstra's loop written as a function that settles the earliest cell on the queue, pushes its neighbours, and calls itself for the next. One call per pop, so as deep as the pops |
| `visit_iter.kara` | iterators: Dijkstra with a `PriorityQueue`, each cell's neighbours `map`ped from the four steps, `filter`ed to the grid and `map`ped to their arrival, the wait before an early cell `max(0, open - t - 1)` rounded up to even. O(mn log mn) |
| `visit_solution.kara` | LeetCode's Rust template: a `BinaryHeap` of `Reverse((time, row, column))` over `usize` indices, `vec![vec![i32::MAX; n]; m]` for the best times, and `while let Some(Reverse((t, r, c))) = heap.pop()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, among them a grid whose walk must wind left round two walls;
then 1000 random grids of 2 to 6 rows and columns with times to 8, and
10 of 2 to 40 with times to 1600, each set as a total of the reachable
answers, the count that cannot be reached, and a checksum. Three
random grids in four have the start's right neighbour open at 0 or 1,
since with times to 8 the start is otherwise closed in most of them.
`visit.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against the statement read literally (the set of
cells the walk can be in, second by second) on 3000 random grids of 2
to 6 rows and columns with times to 2, 5, 12 or 40, and the two agreed
on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote the `use std::cmp::Reverse;` and `use
std::collections::BinaryHeap;` lines, `struct Solution;`, `Vec<..>` in
angle brackets, `vec![vec![i32::MAX; n]; m]`, `BinaryHeap::new`,
`Reverse(..)` around every pushed tuple and in the `while let`, the
`usize` indices and casts, `for &(dr, dc) in &dirs`, two `&&`, three
`||` and a `Solution::` call. `check` reports 14 errors and `karac fix`
carries the arm in one call, reporting 27 edits: both `use` lines go,
since a `PriorityQueue` pops the smallest first, and every `Reverse`
with them; `BinaryHeap::new()` becomes `PriorityQueue.new()`;
`vec![..]` becomes `Vec.filled(..)` and `i32::MAX` `i32.MAX`; the
`0usize` literals become plain `0` and the `as usize` casts `as i64`;
`for (dr, dc) in ref dirs`; `and` and `or`; the struct gets its
braces; and the wrapper's `as i64` widening goes. The `i32` offsets of
the directions stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the set of cells the walk can be in at each second, from the
start alone at second 0, each second's set every neighbour of the last
one's that is open by then, until the corner is in it or the set is
empty. It checks 400 random grids, all drawn before any arm answers:
one in three a maze of 2 by 2 to 4 by 4 rooms, cut by a depth-first
walk, whose walls open only at 60, so a fast walk must follow its
corridors up and left as well as down and right; the rest 2 to 6 rows
and columns with times to 2, 5 or 12, the start's right neighbour open
at 0 or 1 three times in four.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the grid transposed: the same answer |
| P3 | a reached corner's time has the parity of m + n |
| P4 | one cell's time raised: an answer no earlier (unreachable counts as latest) |
| P5 | unreachable exactly when both of the start's neighbours open after second 1; otherwise no earlier than the corner's own time or m + n - 2 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 3242: checksum 318431360,
14400 checks over 6 arms: 0 failures` under every lane in Verification
(the total counts an unreachable grid as -1); the total and checksum of
the literal answers were checked against a Python reading of the
statement over the same grids. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the closed start not refused | P1 27, P5 27, P6 27 |
| M3 | ★: the parity taken the wrong way | P1 71, P3 71, P4 1, P6 71 |
| M4 | ★: the walk only right and down | P1 48, P6 48 |
| M7 | sorted: the arrival without the bounce | P1 55, P3 55, P6 55 |
| M8 | sorted: a cell open a second early | P1 34, P5 6, P6 34 |
| M9 | sorted: the steps without the left one | P1 38, P2 44, P6 38 |
| M14 | naive: the bottom row never swept | P1 118, P2 200, P6 118 |
| M15 | naive: a cell entered only after its time | P1 88, P6 88 |
| M16 | naive: the start at second 1 | P1 373, P3 373, P6 373 |
| M18 | rec: the corner taken on its row or column | P1 373, P3 123, P5 330, P6 373 |
| M19 | rec: the step up never tried | P1 25, P2 44, P6 25 |
| M20 | rec: the closed start tested on one neighbour | P1 76, P2 287, P5 76, P6 76 |
| M23 | iter: the wait never 0 | P1 369, P6 369 |
| M24 | iter: column 0 filtered out | P1 111, P2 266, P6 111 |
| M25 | iter: the step down missing | P1 373, P3 266, P6 373 |
| M27 | solution: only the lower neighbour tested | P1 211, P2 287, P5 211, P6 211 |
| M29 | solution: the corner on the last column alone | P1 283, P2 342, P3 118, P5 238, P6 283 |

P1 and P6 kill all seventeen, P2 seven, P3 and P5 six each, and P4
one.

The first differential drew only open random grids, and five edits
survived it: the ★ arm's walk only right and down, the sorted arm's
and the template's left step missing, the rec arm's step up never
tried, and the naive arm's single sweep. On small random grids the
fastest walk almost never needs to go up or left, since waiting is
free by bouncing; a Python model of the ★ arm found a left or up step
mattered on 2 of 400 such grids, and on 0 to 3 of 400 with random
walls. The mazes made it matter on about a quarter of them, and with
the mazes in, all thirty-one first edits are killed, so none was
replaced. None crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Ten fail exactly as a kept
edit: the ★ arm's wait not rounded to the parity, the naive arm's wait
stepping by one, the rec arm's wait without the parity and the iter
arm's wait not rounded up (M2, M12, M17, M22, as M7); the sorted arm's
start at second 1 (M10, as M16); the naive arm's one sweep only (M13,
as M4); the rec arm's step taking 3 seconds (M21, as M23); the iter
arm's start pushed at second 1 (M26, as M25); the template's wait
parity flipped (M28, as M3); and its left step missing (M30, as M9).
Four fail their own way and are left out because their arm already has
its share: the ★ arm's step taking no time and last row taken as the
corner (M5, M6), the sorted arm's start refused when either neighbour
is closed (M11), and the template's step taking 2 seconds (M31).

## Verification

Every arm prints the same output as `visit.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.5 to 0.9 s, the naive arm 1.2 s and the
differential 2.9 s; under `karac __mir-llvm-asan` (compile included)
the arms take 0.5 to 0.7 s and the differential 1.1 s.

## Benchmarks

The bench builds 10 grids of 200 by 200 with times to 2000 once from
its own generator, the start's right neighbour open at 1, then makes
10 passes. Each pass sets one cell of every grid (picked by the
generator, never the start or its right neighbour) to a new time, then
asks every grid, starting at an offset the checksum so far picks, and
folds each answer plus the pass into the checksum. The bench uses the
★ arm in all five languages: Rust with a `BinaryHeap` of `Reverse`, C
with a hand-written binary heap, Go with `container/heap`, Python with
`heapq`. Every implementation prints `10 passes over 10 grids of 200
by 200: checksum 32915861`.

BENCHTAB
