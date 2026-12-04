# 3311. Construct 2D Grid Matching Graph Layout

You are given an undirected graph of `n` nodes, numbered from 0 to `n -
1`, and its `edges`. Construct a 2D grid that holds every node exactly
once, in which two nodes are side by side, horizontally or vertically,
exactly when an edge joins them. The edges are guaranteed to admit such
a grid; return any one.

```
n = 4, edges = [[0,1],[0,2],[1,3],[2,3]]          ->  [[3,1],[2,0]]
n = 5, edges = [[0,1],[1,3],[2,3],[2,4]]          ->  [[4,2,3,1,0]]
n = 9, edges = [[0,1],[0,4],[0,5],[1,7],[2,3],[2,4],[2,5],[3,6],[4,6],[4,7],[6,8],[7,8]]
                                                  ->  [[8,6,3],[7,4,2],[1,0,5]]
```

**Constraints:** `2 <= n <= 5 * 10^4`, `1 <= edges.length <= 10^5`,
`edges[i] = [u, v]` with `u != v`, no edge appears twice, and the
edges can form a grid.

## Approaches

| file | mechanism |
|---|---|
| `grid.kara` ★ | a corner of the fewest neighbours; the first row walked from it, each step to the unplaced neighbour of fewest neighbours, until a node with as few as the corner closes it; each later row, under each node of the row above, its one unplaced neighbour. O(n + m) |
| `grid_distances.kara` | coordinates from two corners: a breadth-first search from corner `a` finds the nearest other corner `b`, and a second from `b`; a node's distances `r + c` and `r + width - 1 - c` fix its row and column. O(n + m) |
| `grid_common.kara` | cell by cell: the first row as the ★ arm finds it, with `min_by_key`; below it, each cell the unplaced node joined both to the cell above and to the cell on its left, each join looked up in a `Set[(i64, i64)]` of the edges. O(n + m) |
| `grid_layers.kara` | by layers: a search from corner `a` with parents gives the one shortest path to the nearest other corner, a side of the grid; a second search, from every node of that side at once, gives each node its row, and its distance from `a` less its row is its column. O(n + m) |
| `grid_solution.kara` | a Rust solution as LeetCode's Rust users write it: `deg_to_node`, one node for each count of neighbours, decides between one row, two rows and a walk along the nodes with three; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Any turn or flip of the layout is an answer, so the harness prints each
grid as `canonical` makes it: of its eight turns and flips, the one no
taller than wide that reads smallest row by row. Every arm prints the
same 7 lines: LeetCode's three examples and two more (two nodes, and a
2 by 2 square with its edges out of order), each with whether it is a
valid layout; then 50000 nodes, the constraints' most, as one row, two
rows, and 200 by 250, each checked and folded into a checksum; then
2000 random grids of 1 to 6 rows and 1 to 8 columns, labels shuffled
and edges in a random order, each written either way round, folded the
same way. `grid.py` mirrors the ★ arm, and its output is
byte-identical.

```
[[0, 1], [2, 3]] true
[[0, 1, 3, 2, 4]] true
[[1, 0, 5], [7, 4, 2], [8, 6, 3]] true
[[0, 1]] true
[[0, 1], [2, 3]] true
1x50000 true checksum 157048988; 2x25000 true checksum 823884352; 200x250 true checksum 235439656
2000 random grids: 2000 laid out, checksum 433448179
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every shape of `n` cells with as many sides as there
are edges, and in each the nodes placed cell by cell, row by row, by
backtracking, a node allowed where an edge joins it to the cell on its
left and the cell above, until every cell is filled. It draws 2000
random grids of 1 to 6 rows and 1 to 8 columns, all before any arm
answers, and compares grids after `canonical`.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every node once, and two side by side exactly when an edge joins them |
| P3 | the edges in reverse order, each written the other way round: the same grid |
| P4 | every label `x` written `n - 1 - x`: the same grid, relabelled back |
| P5 | as many rows by columns as the grid drawn, either way round |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 grids: checksum 403187897, 60000 checks over 5 arms: 0
failures` under every lane in Verification. A Python reading of the
same grids, by its own backtracking over a set of the edges, gives the
same checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Five edits tried first (in the common arm, the
first row's last node dropped, the first row closed early, and each row
below the first one cell short; in the layers arm, a side read without
its last node; in the solution arm, a single row started at a node with
two neighbours) stopped on an index out of bounds or an `unwrap()` of
`None`, and were replaced.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each node below taken as its first neighbour, placed or not | P1 1507, P2 1507, P3 1512, P4 1183, P6 1507 |
| M2 | ★: the first row closed at a node with one neighbour more than the corner | P1 1431, P2 1431, P3 1020, P4 1429, P5 1431, P6 1431 |
| M3 | distances: each cell given its distance from a, not its node | P1 1885, P2 1885, P4 1512, P6 1885 |
| M4 | distances: a taken as its own nearest corner | P1 1512, P2 1512, P4 1512, P5 1512, P6 1512 |
| M5 | common: the last row left off | P1 1512, P2 1512, P3 1057, P4 1183, P5 1512, P6 1512 |
| M6 | common: each row below the first laid down mirrored | P1 1512, P2 1512, P3 1057, P4 542, P6 1512 |
| M7 | layers: a node's column its distance from a, its row not taken off | P1 1512, P2 1512, P4 1512, P6 1512 |
| M8 | layers: each node written as n - 1 - x | P1 1805, P2 1805, P6 1805 |
| M9 | solution: two rows taken as one column too many | P1 492, P2 492, P3 189, P4 492, P5 406, P6 492 |
| M10 | solution: each later row's cells left 0 | P1 1923, P2 1923, P3 1057, P4 1923, P6 1923 |

## Benchmarks

The bench runs the ★ arm on 18 grids of 50000 nodes, the constraints'
most, three each of 1 by 50000, 2 by 25000, 10 by 5000, 50 by 1000, 100
by 500 and 200 by 250, labels shuffled and edges in a random order, all
drawn before any is answered, in all five languages. Every
implementation prints `18 grids of 50000 nodes: 900000 cells, checksum
995031122`. The C version keeps the neighbours in four slots per node
and the grid in one array, since no node has more than four.

BENCHTAB

## Verification

All five arms print the same output as `grid.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `(0..n).min_by_key(|x|
near[x].len())`, `.iter().filter(..).min_by_key(..)` and
`.iter().find(..)` unwrapped, a `Set[(i64, i64)]` read with
`contains((left, y))`, `near.iter().map(|ys| ys.len()).min()`, a
struct of two `Vec`s returned from a search and read as `walk.dist[y]`,
`Vec.filled(n / width, Vec.filled(width, 0))` written by `grid[r][c] =
x`, and a `loop` left by `break`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 46 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `let n = n as
usize;` and `(e[0] as usize, e[1] as usize)` became `as i64`; `vec![..]`
became `Vec.filled(..)` or `Vec.new()`; `for e in &edges` and `for &y in
&g[..]` became `for .. in ref ..`; the `as usize` casts inside the index
brackets were dropped; `!` and `&&` became `not` and `and`; and in the
glue `&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&x|` lost its `&`
and `Solution::` became `Solution.`. `deg_to_node[to.len()] = x as i32`
over `g.iter().enumerate()`, `y as i32 != pre`, and `g[x]` indexed with
the `i32` `x` passed as written.
