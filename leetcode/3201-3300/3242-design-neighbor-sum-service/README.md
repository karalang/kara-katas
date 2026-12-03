# 3242. Design Neighbor Sum Service

You are given a `n x n` 2D array `grid` containing **distinct**
elements in the range `[0, n^2 - 1]`. Implement the `NeighborSum`
class: `NeighborSum(int [][]grid)` initializes the object;
`int adjacentSum(int value)` returns the **sum** of elements which are
adjacent neighbors of `value`, that is either to the top, left, right,
or bottom of `value` in `grid`; `int diagonalSum(int value)` returns
the **sum** of elements which are diagonal neighbors of `value`, that
is either to the top-left, top-right, bottom-left, or bottom-right of
`value` in `grid`.

```
grid = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
adjacentSum(1), adjacentSum(4), diagonalSum(4), diagonalSum(8)  ->  6, 16, 16, 4

grid = [[1, 2, 0, 3], [4, 7, 15, 6], [8, 9, 10, 11], [12, 13, 14, 5]]
adjacentSum(15), diagonalSum(9)                                 ->  23, 45
```

**Constraints:** `3 <= n == grid.length == grid[0].length <= 10`,
`0 <= grid[i][j] <= n^2 - 1`, all `grid[i][j]` are distinct, `value`
in `adjacentSum` and `diagonalSum` will be in the range `[0, n^2 - 1]`,
at most `2 * n^2` calls will be made to `adjacentSum` and
`diagonalSum`.

## Approaches

Each arm is a `NeighborSum` struct with `new`, `adjacent_sum` and
`diagonal_sum`, driven by an `answers` function that builds one service
for a grid and runs a list of queries, `(0, value)` for a side sum and
`(1, value)` for a corner sum.

| file | mechanism |
|---|---|
| `neighbors.kara` ★ | the constructor records each value's row and column; a query adds the four side or four corner cells that lie in the grid, through one `around` method given the four steps. O(n^2) to build, O(1) a query |
| `neighbors_tables.kara` | both sums for every value worked out at construction into two tables indexed by value; a query is one read. O(n^2) to build, O(1) a query |
| `neighbors_scan.kara` | only the grid kept; a query finds the value with `position` row by row and sums the 3 by 3 block round it, cells sorted into sides and corners. O(n^2) a query |
| `neighbors_padded.kara` | the grid copied into one with a border of zeros, so every cell has all eight neighbours and a sum is four reads with no bounds test. O(n^2) to build, O(1) a query |
| `neighbors_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `const DIRS: [(i32, i32); 8]`, a field `s: Vec<[i32; 2]>` filled for every value at construction with `s[v][k / 4]`; carried to Kāra by `karac fix` and one edit by hand |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's two examples, the first
grid asked about every value both ways, then 3000 random grids of 3 to
10 a side, the constraints' range, each asked `2 n^2` random queries,
the constraints' most, folded into a checksum. `neighbors.py` mirrors
the ★ arm, and its output is byte-identical.

```
[6, 16, 16, 4]
[23, 45]
[4, 4, 6, 8, 6, 4, 10, 8, 16, 16, 14, 8, 10, 4, 18, 8, 12, 4]
3000 random grids: sum 30753941, checksum 75395829
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query the whole grid is scanned, once to find
the value and once to add every cell one step away on a side, or one
row and one column away at a corner. It draws 2000 random grids of 3 to
6 a side, each asked `2 n^2` random queries, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | the grid transposed: the same answers |
| P3 | the grid turned a quarter clockwise: the same answers |
| P4 | for every value, its side sum and corner sum together make the sum of the 3 by 3 block round it, less the value |
| P5 | every side sum at least 1, and every answer at most `4 (n^2 - 1)` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, answer sum 3205122: checksum
861991120, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same grids gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the right side traded for the lower right corner | P1 2000, P2 2000, P3 2000, P4 2000, P5 80, P6 2000 |
| M2 | ★: each value's row and column swapped | P1 2000, P3 2000, P4 2000, P6 2000 |
| M3 | tables: the cells left and right taken for corners | P1 2000, P2 2000, P3 2000, P5 894, P6 2000 |
| M4 | tables: the cell itself counted as its own side | P1 2000, P4 2000, P5 42, P6 2000 |
| M5 | scan: the cell itself counted as its own side | P1 2000, P4 2000, P5 42, P6 2000 |
| M6 | scan: the cells above and below taken for corners | P1 2000, P2 2000, P3 2000, P4 2000, P5 440, P6 2000 |
| M7 | padded: the grid copied a column to the left | P1 2000, P2 2000, P3 2000, P4 2000, P5 301, P6 2000 |
| M8 | padded: the left side counted twice, the right never | P1 2000, P2 2000, P3 2000, P4 2000, P5 132, P6 2000 |
| M9 | solution: the first corner counted as a side | P1 2000, P3 2000, P5 35, P6 2000 |
| M10 | solution: the last corner traded for the first | P1 2000, P2 2000, P3 2000, P4 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 3000 grids of 10 by 10, the constraints'
most, each asked 200 queries, `2 n^2`, the constraints' most, all drawn
before any is answered, each answered 8 rounds over with a fresh
service each time, in all five languages. Every implementation prints
`3000 grids of 10 by 10, 200 queries each, 8 rounds: sum 812406792,
checksum 499781109`.

BENCHTAB

## Verification

All five arms print the same output as `neighbors.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: a struct holding a
`Vec[(i64, i64)]` of positions with methods on `self` calling one
another, a `Vec.filled(n * n, (0, 0))` of tuples, `if let Some(c) =
row.iter().position(|v| v == value)` with an early `return` from inside
a `for`, inclusive ranges clamped with `.max(0)` and `.min(n - 1)`, and
`let p = ref self.padded` to read a field through a short name.

LeetCode's Rust template, with the glue, did not reach a clean check by
`karac fix` alone. The first run reported 28 fixes: `[(i32, i32); 8]`
and `[i32; 2]` became `Array[(i32, i32), 8]` and `Array[i32, 2]`;
`Vec<..>` became `Vec[..]`; `vec![[0, 0]; n * n]` became `Vec.filled(n *
n, [0, 0])`; `&&` became `and`; `Self { s }` became `NeighborSum { s }`
and `&self` became `self`; and in the glue `&Vec<..>` became `ref
Vec[..]`, `|&v|` and `|&(kind, value)|` lost their `&` and
`NeighborSum::new` became `NeighborSum.new`. One error was left with no
machine fix: E0200 at `NeighborSum { s }`, "expected 'Vec[Array[i32,
2]]', found 'Vec[Vec[i64]]'". Rust's `[0, 0]` is an array; Kāra's bare
list literal is a `Vec`, so the rewritten `Vec.filled(n * n, [0, 0])`
built a `Vec` of `Vec[i64]` where the field wants arrays, and nothing in
the message says how to get one. I annotated the binding by hand, `let
mut s: Vec[Array[i32, 2]] = Vec.filled(n * n, [0, 0])`, after which the
literal is typed as an array and a second run found nothing left. `as
usize` on the indices, `DIRS[k].0`, `k / 4` and the glue's `as i32` and
`as i64` passed as written.
