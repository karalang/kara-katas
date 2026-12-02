# 1970. Last Day Where You Can Still Cross

There is a 1-based binary matrix where `0` represents land and `1`
represents water. You are given integers `row` and `col` representing
the number of rows and columns in the matrix, respectively. Initially on
day `0`, the entire matrix is land. However, each day a new cell becomes
flooded with water. You are given a 1-based 2D array `cells`, where
`cells[i] = [r_i, c_i]` represents that on the `i`th day, the cell on
the `r_i`th row and `c_i`th column will be covered with water. You want
to find the last day that it is possible to walk from the top to the
bottom by only walking on land cells. You can start from any cell in the
top row and end at any cell in the bottom row. You can only travel in
the four cardinal directions. Return the last day where it is possible
to walk from the top to the bottom by only walking on land cells.

```
row = 2, col = 2, cells = [[1,1],[2,1],[1,2],[2,2]]  ->  2
row = 2, col = 2, cells = [[1,1],[1,2],[2,1],[2,2]]  ->  1
row = 3, col = 3,
cells = [[1,2],[2,1],[3,3],[2,2],[1,1],[1,3],[2,3],[3,2],[3,1]]  ->  3
```

**Constraints:** `2 <= row, col <= 2 * 10^4`; `4 <= row * col <= 2 *
10^4`; `cells.length == row * col`; `1 <= r_i <= row`; `1 <= c_i <=
col`; all the values of `cells` are unique.

The arms are `fn latest_day_to_cross(row: i64, col: i64, cells:
Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `latest_day_to_cross.kara` ★ | the days run backwards, each cell turned back to land and joined to its land neighbours in a union-find with two more nodes for the top and the bottom row; the first day, counted back, on which they meet is the last one a walk can cross. O(rc α(rc)) |
| `latest_day_to_cross_binary.kara` | a binary search over the days, as crossing only gets harder, each day tried by a breadth-first search from the top row over a `VecDeque[(i64, i64)]`. O(rc log rc) |
| `latest_day_to_cross_water.kara` | the days run forwards, each flooded cell joined to the flooded cells around it, diagonals too, with two more nodes for the left and the right edge; the day the water first joins them cuts every walk. O(rc α(rc)) |
| `latest_day_to_cross_widest.kara` | each cell's flooding day, and the walk from top to bottom whose earliest-flooded cell floods latest, found as a widest path from a largest-first `PriorityQueue[(i64, i64)]`. O(rc log rc) |
| `latest_day_to_cross_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `UnionFind` struct with union by rank and a recursive `find(&mut self)`, over `usize`, the days run backwards), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 1 3`);
four edges, the bottom row flooded first, a column flooded first in a
taller grid, a diagonal cut that water closes but no walk can pass, and
the cells flooded row by row from the top (`1 3 1 2`); the constraints'
most, 2 * 10^4 cells in random orders, 100 rows of 200, 2 rows of 10^4
and 10^4 rows of 2 (`the most: 8385 19778 82`); and 3000 random cases of
2 to 5 rows and 2 to 5 columns (`3000 random cases: 14668 days in all,
checksum 865861399`). `latest_day_to_cross.py` mirrors the ★ arm, and
its output is byte-identical; Python's literal reading, a search on
every day's grid, agrees with it on 3000 random cases of up to 6 by 6.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, `while let Some((r, c)) = queue.pop_front()` and `for (dr, dc)
in steps.iter()` over a list of pairs among them. The widest-path arm
first built its queue with `PriorityQueue.max_first_from(Vec.new())`,
which checks and runs; `PriorityQueue.max_first()` says it directly. The
Rust solution takes 40 fixes by `karac fix`'s count, and its diff is:
`usize` to `i64` throughout, in the struct's fields, the parameters and
every `as usize`, so `nr as usize * col + nc as usize` becomes `nr * col
+ nc`; `vec![0; n]` and `vec![false; n]` to `Vec.filled`; `&mut self` to
`mut ref self`; `UnionFind::new` to `UnionFind.new`; `[(i32, i32); 4]`
to `Array[(i32, i32), 4]`; the pattern `&(dr, dc)` to `(dr, dc)`; `&&`
to `and`; `struct Solution {}` added; and in the adapter,
`Vec<Vec<i32>>` to `Vec[Vec[i32]]`, `|&x|` to `|x|`, `Solution::` to
`Solution.` and an `as i64` on the `i32` answer, which widens itself,
dropped. Its recursive `self.parent[x] = self.find(self.parent[x])` and
the `let (ra, rb) = (self.find(a), self.find(b))` stand as written.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: for each day, the grid with the first `day` cells flooded,
and a search with a stack and a `Set[(i64, i64)]` from every land cell
of the top row for one in the bottom row; the last day that has one. It
runs 2000 random cases of 2 to 4 rows and 2 to 4 columns. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the grid turned upside down gives the same day |
| P3 | the grid mirrored left to right gives the same day |
| P4 | the day lies between `col - 1`, as water cuts every walk only once it spans the width, and `rc - row`, as a walk needs a cell of land in every row |
| P5 | the cells flooded before the ★ arm's day, and those after the next, each put in reverse order, give the same day |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 973465180,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Three
edits drafted first were set aside before any run: in the binary search,
`mid` rounded down, which never ends once `lo` and `hi` are one apart;
in the widest path, a stale queue entry no longer skipped, which a
largest-first queue pops only after the better entry for the same cell
has done its work; and in the solution, the rank never raised, which
only changes which root wins a union.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the second row from the bottom joined to the bottom node | P1 1000, P2 1644, P4 393, P5 2668, P6 4000 |
| M2 | ★: the day after the last to cross returned | P1 2000, P4 206, P5 5035, P6 8000 |
| M3 | binary: one cell fewer flooded on each day tried | P1 2000, P4 206, P6 2000 |
| M4 | binary: a failed day dropping the search two days below it | P1 779, P4 281, P6 779 |
| M5 | water: no flooded cell above a new one joined to it | P1 583, P2 1034, P5 497, P6 583 |
| M6 | water: the second column from the right joined to the right edge | P1 813, P3 1528, P4 536, P5 322, P6 813 |
| M7 | widest: a walk's width the latest flooding day on it, not the earliest | P1 2000, P2 1001, P4 1738, P5 875, P6 2000 |
| M8 | widest: only the bottom row's first column counted as the end | P1 898, P2 1152, P3 1522, P4 512, P5 711, P6 898 |
| M9 | solution: the top row joined to the bottom node | P1 2000, P4 2000, P6 2000 |
| M10 | solution: the last column never stepped into | P1 813, P3 1528, P4 536, P5 322, P6 813 |

## Benchmarks

The bench draws ten orders of the 2 * 10^4 cells of a grid of 100 rows
by 200 columns once, and makes 500 calls of the ★ arm, each on the order
the checksum so far picks. Each language keeps the union-find in a flat
list of its own integers; the cells are Kāra's `Vec[Vec[i64]]`, Rust's
`Vec<Vec<i64>>`, Go's `[][]int64` and Python's lists of pairs, and C a
flat array of pairs. Every implementation prints `500 calls: checksum
355178215`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.32 s against Rust's 0.33 s (0.29 s with overflow checks
on), C's 0.29 s and Go's 0.50 s; Python takes 12.7 s.
