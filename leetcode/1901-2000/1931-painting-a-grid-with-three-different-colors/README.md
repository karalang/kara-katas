# 1931. Painting a Grid With Three Different Colors

You are given two integers `m` and `n`. Consider an `m x n` grid where
each cell is initially white. You can paint each cell red, green, or
blue. All cells must be painted. Return the number of ways to color the
grid with no two adjacent cells having the same color. Since the answer
can be very large, return it modulo `10^9 + 7`.

```
m = 1, n = 1  ->  3
m = 1, n = 2  ->  6
m = 5, n = 5  ->  580986
```

**Constraints:** `1 <= m <= 5`, `1 <= n <= 1000`.

The arms are `fn color_the_grid(m: i64, n: i64) -> i64`. A column of `m`
cells with no two neighbours alike is one of `3 * 2^(m - 1)` columns, 48
at the most, and a column may follow another when no row keeps its
colour.

## Approaches

| file | mechanism |
|---|---|
| `color_the_grid.kara` ★ | the valid columns listed by counting through `3^m` codes in base 3, the pairs that may follow one another tabled, and the ways ending in each column carried a column at a time. O(n · 4^m) |
| `color_the_grid_cells.kara` | a cell at a time down each column and then across, the state the last `m` cells painted as a number in base 3, its lowest digit the cell above and its highest the cell to the left. O(n · m · 3^m) |
| `color_the_grid_matrix.kara` | the columns, built a cell at a time, and which may follow which as a 0/1 matrix raised to the power `n - 1` by squaring; the entries of the power summed. O(8^m · log n) |
| `color_the_grid_memo.kara` | top down: the columns listed by a recursion over their cells, each column's followers listed once, and the ways to paint the rest from each place after each column remembered in an `n` by 48 table. O(n · 4^m) |
| `color_the_grid_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ walk over columns made by a nested `fn gen`, the followers as adjacency lists), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 6
580986`); five edges, one row of 3, two rows of 2, three rows of 1, the
tallest single column and five rows of 2 (`12 18 12 48 486`); the
constraints' most, 1000 columns of one row, of three and of five (`the
most: 32634808 650420578 408208448`); and 100 random grids of 1 to 5
rows and 1 to 1000 columns (`100 random cases: checksum 237960248`).
`color_the_grid.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, every colouring of the cells tried, agrees
with it on 300 random grids of up to 10 cells. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The memo arm's first version, which wrote a column in base 3 and checked
its cells as it divided, compared the last cell with a digit past the
column and refused every column ending in colour 0; it answered 12 for
two rows of 2 where the others answered 18, and was rewritten over
listed columns; and, as comparing each pair of columns afresh at every
step kept the interpreter lane running for minutes, each column's
followers are now listed once. The Rust solution takes 36 fixes by
`karac fix`'s count, and its diff is: the nested `fn gen` hoisted out of
the method to the top level and named `r#gen`, as `gen` is a reserved
word, with `m: usize` to `m: i64`, `&mut Vec<u8>` and `&mut
Vec<Vec<u8>>` to `mut ref Vec[u8]` and `mut ref Vec[Vec[u8]]`,
`Some(&c)` to `Some(ref c)` and its calls given `mut` at each `mut ref`
argument; `struct Solution {}` added; `m as usize` to `m as i64`;
`Vec<Vec<u8>>` to `Vec[Vec[u8]]` and `Vec::new()` to `Vec.new()`;
`vec![vec![]; k]` to `Vec.filled(k, Vec.new())`, and `vec![1i64; k]` and
`vec![0i64; k]` to `Vec.filled(k, 1)` and `Vec.filled(k, 0)`; `for &j in
&adj[i]` to `for j in ref adj[i]`; `sum::<i64>()` to `sum()`; and in the
harness, `Solution::` to `Solution.` and the answer's `as i64` dropped.
Its `const MOD` inside the method, `0..3u8` and `1_000_000_007` stay as
written. Every arm's output matches on the first run but the memo arm's
first version.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every colouring tried a cell at a time, row by row, each cell
any colour that differs from the cell above it and the cell to its left,
and the colourings that reach the last cell counted. It runs 2000 random
grids of 1 to 5 rows, with as many columns as keep the grid to 12 cells,
so the colourings stay few enough to count one by one. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the grid turned on its side, when it has 5 columns or fewer |
| P3 | the three colours swapped among themselves give six colourings for each, so the count is a multiple of 6, but 3 for a single cell |
| P4 | each colouring goes on to at least two with one column more, its last column with every colour moved one on or two on |
| P5 | at least `3 * 2^(m + n - 2)`, and exactly `3 * 2^(n - 1)` for one row and `6 * 3^(n - 1)` for two |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 777536163, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the first two rows of a column free to match | P1 1624, P2 1532, P3 60, P5 392, P6 6496 |
| M2 | ★: one column too few | P1 1472, P2 1532, P3 35, P4 528, P5 1127, P6 5888 |
| M3 | cells: the second cell of a column free to match the first | P1 1128, P2 912, P5 332, P6 1128 |
| M4 | cells: the state shifted the wrong way round | P1 1128, P2 912, P5 332, P6 1128 |
| M5 | matrix: the power's bits read the wrong way | P1 1472, P2 1532, P3 102, P4 1209, P5 1231, P6 1472 |
| M6 | matrix: a cell compared with the column's first, not the one above | P1 151, P2 255, P6 151 |
| M7 | memo: the first listed column never first | P1 2000, P2 1532, P3 2000, P5 1204, P6 2000 |
| M8 | memo: the ways onward from every column kept in the first column's slot | P1 345, P2 255, P3 345, P6 345 |
| M9 | solution: the top row free to keep its colour | P1 1472, P2 1532, P3 344, P5 676, P6 1472 |
| M10 | solution: a cell compared with the column's first, not the one above | P1 151, P2 255, P6 151 |

## Benchmarks

The bench makes 480 calls of the ★ arm, each of 4 or 5 rows and 500 to
1000 columns drawn from the checksum so far. Each call lists its columns
and tables which may follow which, as the ★ arm does: lists of lists in
Kāra, Rust and Go, and `malloc`ed blocks in C. It checks clean as first
written. Every implementation prints `480 calls: checksum 517076750`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.58 s against Rust's 0.80 s (0.58 s with overflow checks
on), C's 0.52 s and Go's 1.1 s; Python takes 31.6 s.
