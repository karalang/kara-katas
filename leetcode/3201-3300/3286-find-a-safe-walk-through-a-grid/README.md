# 3286. Find a Safe Walk Through a Grid

You are given an `m x n` binary matrix `grid` and an integer `health`.
You start on the upper-left corner `(0, 0)` and would like to get to the
lower-right corner `(m - 1, n - 1)`. You can move up, down, left, or
right from one cell to another adjacent cell as long as your health
remains positive. Cells `(i, j)` with `grid[i][j] = 1` are considered
unsafe and reduce your health by 1. Return `true` if you can reach the
final cell with a health value of 1 or more, and `false` otherwise.

```
grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]], health = 1                      ->  true
grid = [[0,1,1,0,0,0],[1,0,1,0,0,0],[0,1,1,1,0,1],[0,0,1,0,1,0]], health = 3  ->  false
grid = [[1,1,1],[1,0,1],[1,1,1]], health = 5                                  ->  true
```

**Constraints:** `1 <= m, n <= 50`, `2 <= m * n`, `1 <= health <= m +
n`, `grid[i][j]` is 0 or 1.

## Approaches

Health only falls, so a walk is safe exactly when the least health it
can lose on the way, the first cell included, is below `health`.

| file | mechanism |
|---|---|
| `walk.kara` ★ | 0-1 breadth-first search over a `VecDeque`: a step onto a safe cell costs nothing and goes to the front, onto an unsafe one costs 1 and goes to the back. O(m n) |
| `walk_dijkstra.kara` | Dijkstra with a min-first `PriorityQueue` of (health lost, row, column), stopping when the corner is settled. O(m n log(m n)) |
| `walk_sweep.kara` | relaxation sweeps, as Bellman-Ford: every cell takes the least through any neighbour, and the sweeps repeat until one changes nothing. O((m n)^2) at worst |
| `walk_health.kara` | the walk as told: the health left carried along and a walk ended at 0, a cell entered again only with more health than any walk before, from a stack of cells in no particular order. O(m n health) |
| `walk_solution.kara` | a Rust solution as LeetCode's Rust users write it: the least cost relaxed from a plain `VecDeque` queue, the four directions as `dirs = [-1, 0, 1, 0, -1]`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (a single unsafe cell with health 1, and with health 2), on one
line; two 50 by 50 grids, the constraints' most, a third and a half of
the cells unsafe, each asked with every health from 1 to 100 and the
safe ones counted, on one line; then 2000 random grids of 1 to 8 rows
and columns, 40 in 100 cells unsafe, with health from 1 to 10, folded
into a count and a checksum. The single cell, and the healths above `m +
n`, are outside the constraints; every arm answers them the same way.
`walk.py` mirrors the ★ arm, and its output is byte-identical.

```
[true, false, true, false, true]
[99, 88]
2000 random grids: 1623 safe, checksum 399852936
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every walk from the top left to the bottom right that
visits no cell twice, the health falling by 1 on each unsafe cell
entered, the first included, and the walk safe when one of them ends
with health 1 or more. It draws 2000 random grids of 1 to 3 rows and 1
to 4 columns, half the cells unsafe, with health from 1 to 6, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | one more health keeps a safe walk safe, one less keeps an unsafe one unsafe |
| P3 | the grid transposed: the same answer |
| P4 | the grid turned half a turn, start and end swapped: the same answer |
| P5 | health above the number of cells: safe |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 grids, 1484 safe: checksum 245361258, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same grids, over every walk, gives the same count and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first cell free | P1 181, P4 166, P6 181 |
| M2 | ★: each step charged for the cell it leaves | P1 154, P4 317, P6 154 |
| M3 | dijkstra: a walk ending on health 0 called safe | P1 307, P6 307 |
| M4 | dijkstra: every step free | P1 341, P4 152, P6 341 |
| M5 | sweep: a step down charging nothing | P1 178, P3 216, P4 106, P6 178 |
| M6 | sweep: an unreached cell costing only 3 | P1 4, P6 4 |
| M7 | health: the first cell free | P1 181, P4 166, P6 181 |
| M8 | health: the corner needing health 2 | P1 334, P5 217, P6 334 |
| M9 | solution: the first cell free | P1 181, P4 166, P6 181 |
| M10 | solution: a walk ending on health 0 called safe | P1 307, P6 307 |

## Benchmarks

The bench runs the ★ arm on 600 grids of 50 by 50, the constraints'
most, with 30 to 59 in 100 cells unsafe, all drawn before any is
answered, each asked with health 10, 15, 20 and 25, in all five
languages. Rust and Python use their `VecDeque` and `deque`; C and Go a
ring buffer allocated per call, with the cost table. Every
implementation prints `600 grids of 50 by 50, 4 healths: 2059 safe,
checksum 451886604`.

BENCHTAB

## Verification

All five arms print the same output as `walk.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written: `while let Some((r,
c)) = deque.pop_front()` with `push_front` and `push_back` on a
`VecDeque[(i64, i64)]`; a `PriorityQueue[(i64, i64, i64)]` popped
smallest first; a `while changed` sweep with four guarded `min`s; and a
`Vec[(i64, i64)]` used as a stack through `while let Some(..) =
stack.pop()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 18 fixes; a second run found nothing left. The `use
std::collections::VecDeque;` line gave way to `struct Solution {}`;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `vec![vec![i32::MAX; n]; m]`
became `Vec.filled(m, Vec.filled(n, i32.MAX))`; `VecDeque::new()` became
`VecDeque.new()`; `&&` became `and`; and in the glue `&Vec<Vec<i64>>`
became `ref Vec[Vec[i64]]`, `|&v|` lost its `&` and `Solution::` became
`Solution.`. The `(0usize, 0usize)` suffixes, `x as i32 + dirs[i]`, `nx
as usize` and the `let (nx, ny) = (nx as usize, ny as usize)` shadowing
passed as written.
