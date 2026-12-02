# 1914. Cyclically Rotating a Grid

You are given an `m x n` integer matrix `grid`, where `m` and `n` are
both even, and an integer `k`. The matrix is made of several layers: the
outermost ring of cells is the first layer, the ring inside it the
second, and so on. A cyclic rotation of the matrix turns every layer
once counter-clockwise: each number in a layer takes the place of its
neighbour in the counter-clockwise direction. Return the matrix after
`k` cyclic rotations.

```
grid = [[40,10],[30,20]], k = 1                                        ->  [[10,20],[40,30]]
grid = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]], k = 2        ->  [[3,4,8,12],[2,11,10,16],[1,7,6,15],[5,9,13,14]]
```

**Constraints:** `2 <= m, n <= 50`, `m` and `n` are even, `1 <=
grid[i][j] <= 5000`, `1 <= k <= 10^9`.

The arms are `fn rotate_grid(grid: Vec[Vec[i64]], k: i64) ->
Vec[Vec[i64]]`.

## Approaches

| file | mechanism |
|---|---|
| `rotate_grid.kara` ★ | each layer's cells listed clockwise from its top-left corner, and each cell given the number `k` places on along the list, as a counter-clockwise turn moves each number one place back along the clockwise walk. O(m n) |
| `rotate_grid_steps.kara` | each layer turned one place at a time in place, `k` modulo its length times: the top row moves left, the right column up, the bottom row right and the left column down. O(m n (m + n)) |
| `rotate_grid_index.kara` | each place along a layer mapped to its cell by arithmetic, with no list of the cells, and the number `k` places on copied in. O(m n) |
| `rotate_grid_reverse.kara` | each layer's numbers read into a list, turned left by three reversals (the first `k` places, the rest, then the whole), and written back along the same walk. O(m n) |
| `rotate_grid_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ list of cells, `..=` ranges, `enumerate`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 5 lines: LeetCode's two examples (`[[10, 20],
[40, 30]] [[3, 4, 8, 12], [2, 11, 10, 16], [1, 7, 6, 15], [5, 9, 13,
14]]`); the edges, 2 x 2 turned a whole turn and 10^9 times, one layer 2
x 6 and 6 x 2 turned 3 times, a 4 x 4 turned 12 times, a whole turn of
its outer layer and three of its inner one, and a 4 x 6 turned 5 times
(two lines); the constraints' most, 50 x 50 numbers at random up to 5000
turned 10^9 times and once, each grid folded to a checksum (`the most:
603025543 685439021`); and 3000 random cases of 2 to 8 rows and columns,
both even, numbers from 1 to 9, turned 1 to 40 times (`3000 random
cases: 184 left as they were, checksum 146561281`). `rotate_grid.py`
mirrors the ★ arm, and its output is byte-identical; a Python check that
turns every number one place counter-clockwise, `k` times, agrees with
it on 5000 more random cases. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 27 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<..>` to `Vec[..]`;
`std::cmp::min(m, n)` to `min(m, n)`; `Vec::new()` to `Vec.new()`;
`|&(i, j)|` to `|(i, j)|` and `for (idx, &(i, j)) in` to `for (idx, (i,
j)) in`; `k as usize % len` to `k % len`, as an index is an `i64`; and
in the harness, the same spellings, `|&x|` to `|x|` and `Solution::` to
`Solution.`. The solution takes `i32`s, so its harness narrows the grid
and widens the answer. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: one cyclic rotation at a time, `k` times, each number moved
to its counter-clockwise neighbour in its layer, a cell's layer being
its distance to the nearest edge. It runs 2000 random cases of 2 to 8
rows and columns, both even, numbers every second case from 1 to 4 and
the rest from 1 to 99, turned 1 to 40 times. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | turned `k` times and then 1 to 20 more is turned `k` plus that many times |
| P3 | every number stays in its own layer |
| P4 | every number one higher makes every number of the answer one higher |
| P5 | a half turn of the grid, which keeps each layer and its direction, commutes with the rotations |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 216331747, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each layer turned clockwise | P1 1729, P6 6916 |
| M2 | ★: the innermost layer left as it is | P1 1748, P6 6992 |
| M3 | steps: the corner's number lost, its right-hand neighbour copied in its place | P1 1872, P2 1111, P3 1772, P5 1880, P6 1872 |
| M4 | steps: the bottom-left corner never moved up the left column | P1 1442, P2 813, P3 1442, P5 1452, P6 1442 |
| M5 | index: each layer turned one place too far | P1 1997, P2 1997, P6 1997 |
| M6 | index: the bottom row walked left to right | P1 1865, P2 1645, P3 1647, P5 1878, P6 1865 |
| M7 | reverse: the second of the three reversals left out | P1 1857, P2 1995, P5 1613, P6 1857 |
| M8 | reverse: each layer turned one place too far | P1 1997, P2 1997, P6 1997 |
| M9 | solution: each layer turned one place short | P1 1997, P2 1997, P6 1997 |
| M10 | solution: each layer turned clockwise | P1 1729, P6 1729 |

## Benchmarks

The bench builds 20 grids of 50 x 50 numbers up to 5000, the
constraints' most, once, and makes 20000 calls of the ★ arm, each call's
grid and its `k`, up to 10^9, drawn from the checksum so far. Each call
is handed the grid itself, not a copy, and returns a new one; C's grid
is an array of row pointers, as LeetCode's C signature takes it. It
checks clean as first written. Every implementation prints `20000 calls:
checksum 68634598`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.24 s against Rust's 0.30 s (0.39 s with
overflow checks on), C's 0.17 s and Go's 3.1 s; Python takes 7.8 s. Go's
time is mostly its collector: each call allocates its answer and a list
of cells per layer, about 180 KB, and with collection off (`GOGC=off`)
the same binary used 1.0 s of CPU against 2.5 s.
