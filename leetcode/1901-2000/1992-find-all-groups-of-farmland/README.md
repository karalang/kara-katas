# 1992. Find All Groups of Farmland

You are given a 0-indexed `m x n` binary matrix `land` where a 0
represents a hectare of forested land and a 1 represents a hectare of
farmland. To keep the land organized, there are designated rectangular
areas of hectares that consist entirely of farmland. These rectangular
areas are called groups. No two groups are adjacent, meaning farmland in
one group is not four-directionally adjacent to another farmland in a
different group. `land` can be represented by a coordinate system where
the top left corner of `land` is `(0, 0)` and the bottom right corner of
`land` is `(m-1, n-1)`. Find the coordinates of the top left and bottom
right corner of each group of farmland. A group of farmland with a top
left corner at `(r1, c1)` and a bottom right corner at `(r2, c2)` is
represented by the 4-length array `[r1, c1, r2, c2]`. Return a 2D array
containing the 4-length arrays described above for each group of
farmland in `land`. If there are no groups of farmland, return an empty
array. You may return the answer in any order.

```
land = [[1,0,0],[0,1,1],[0,1,1]]  ->  [[0,0,0,0],[1,1,2,2]]
land = [[1,1],[1,1]]              ->  [[0,0,1,1]]
land = [[0]]                      ->  []
```

**Constraints:** `m == land.length`; `n == land[i].length`; `1 <= m, n
<= 300`; `land` consists of only 0's and 1's; groups of farmland are
rectangular in shape.

The arms are `fn find_farmland(land: Vec[Vec[i64]]) -> Vec[Vec[i64]]`.
As any order is an answer, the harness sorts each one before it prints
it.

## Approaches

| file | mechanism |
|---|---|
| `find_farmland.kara` ★ | the grid scanned row by row; the first cell of a group met is its top left corner, as the groups are rectangles, and the group runs down and right from it while the land does; its cells are marked seen, so no other cell of it starts a group. O(mn) |
| `find_farmland_dfs.kara` | each group flooded from its first cell by a depth-first search on a stack of cells, its corners the least and greatest row and column the flood reaches; the land is copied and each cell cleared as it is taken. O(mn) |
| `find_farmland_bfs.kara` | each group flooded by a breadth-first search on a `VecDeque`, with a grid of cells seen, its corners the least and greatest row and column reached. O(mn) |
| `find_farmland_union.kara` | union-find over the cells, each land cell joined with the land right of it and below it, the roots found with path halving; then each set's corners gathered in a `Map` from its root through `entry` and `or_insert`. O(mn α(mn)) |
| `find_farmland_solution.kara` | a Rust solution as LeetCode's Rust users write it (a cell is a top left corner when it is land with no land above it or left of it, and the group runs down and right from it, with no marks), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples
(`[[0,0,0,0],[1,1,2,2]] [[0,0,1,1]] []`); five edges, one cell of land,
a row of land, a column of land, land on the diagonal, which touches
only at the corners, and four single cells round an empty middle
(`[[0,0,0,0]] [[0,0,0,4]] [[0,0,2,0]] [[0,0,0,0],[1,1,1,1],[2,2,2,2]]
[[0,0,0,0],[0,2,0,2],[2,0,2,0],[2,2,2,2]]`); the constraints' most, 300
by 300, all land, land on every other cell of every other row, 22500
groups of one, and up to 3000 random rectangles placed where each
touches no other, each list of groups folded to one number (`the most:
[[0,0,299,299]] 22500 groups to 398450352, 509 groups to 78482659`); and
3000 random cases of 1 to 8 rows of 1 to 8 columns (`3000 random cases:
4702 groups, checksum 892337504`). `find_farmland.py` mirrors the ★ arm,
and its output is byte-identical; Python's literal reading, every
rectangle of the grid tried and those all of land with no land beside
them kept, agrees with it on 3000 random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 21 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `Vec<Vec<i32>>` to
`Vec[Vec[i32]]`; `vec![]` to `Vec.new()` and `vec![i as i32, ...]` to
`[i as i32, ...]`; each `&&` and `||` to `and` and `or`; and in the
adapter, `|&x|` to `|x|` and `Solution::` to `Solution.`. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every rectangle of the grid tried, and those all of land with
no land just above, below, left or right of them are the groups. Each
arm's answer is sorted before it is compared. It runs 2000 random cases
of 1 to 6 rows of 1 to 6 columns, up to 6 rectangles of sides up to 4
placed where each touches no other. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the grid transposed gives each group transposed |
| P3 | each row reversed gives each group's columns reversed |
| P4 | a frame of water round the grid moves every group one down and one right |
| P5 | the groups' areas add up to the land, and each group's corners are in the grid and are land |
| P6 | the ★ arm's answer |

As first written, check gave it one error, `row.iter().sum::<i64>()`,
Rust's turbofish, which Kāra does not have, and `karac fix` drops it, 1
fix. All 60,000 checks pass on every arm: `2000 cases: checksum
970982545, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum. P5 first indexed a
group's corners without asking whether they were in the grid, and two of
the mutants below made it read past the grid; it now asks first.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Two first
edits were set aside as equivalent: the floods' step up, or step left,
made a step nowhere, since each flood starts at its group's top left
corner and never needs to go up or left.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each group run down while the cell above the next is land | P1 856, P2 1258, P4 1557, P5 856, P6 3424 |
| M2 | ★: only a group's first cell marked seen | P1 1558, P3 1073, P5 1558, P6 6232 |
| M3 | dfs: the bottom row taken from the columns reached | P1 1469, P2 1738, P3 1122, P5 1469, P6 1469 |
| M4 | dfs: the step right made a step nowhere | P1 1073, P2 1558, P6 1073 |
| M5 | bfs: the left column taken as the rightmost reached | P1 1073, P2 1558, P3 1073, P5 1073, P6 1073 |
| M6 | bfs: cells already seen starting groups of their own | P1 1558, P3 1073, P5 1558, P6 1558 |
| M7 | union: each cell joined to itself in place of the land right of it | P1 1073, P2 1558, P6 1073 |
| M8 | union: the right column taken from the rows reached | P1 1520, P2 1738, P3 1756, P5 1516, P6 1520 |
| M9 | solution: a top left corner asked to have land left of it | P1 1602, P2 1797, P3 1560, P4 1010, P5 1394, P6 1602 |
| M10 | solution: each group run right while the cell before the next is land | P1 831, P2 1258, P3 1480, P4 1575, P5 831, P6 831 |

## Benchmarks

The bench draws ten 300 by 300 grids once, each with up to 3000 random
rectangles of land of sides up to 20 placed where each touches no other,
and makes 600 calls of the ★ arm, each on the grid the checksum so far
picks, the groups folded into the checksum in the order found. Each call
allocates its grid of marks: a `Vec[Vec[bool]]`, a `Vec<Vec<bool>>`, a C
array from `calloc` freed after it, Go slices and Python lists. Every
implementation prints `600 calls: checksum 362475455`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.18 s against Rust's 0.20 s (0.24 s with
overflow checks on), C's 0.15 s and Go's 0.27 s; Python takes 3.9 s.
