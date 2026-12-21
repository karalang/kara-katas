# 1428. Leftmost Column with at Least a One

A binary matrix is row-sorted: each row is some 0s followed by some
1s. Find the leftmost column that contains at least one 1, or return
-1 if there is none. (The original is interactive — dimensions and
cells are queried through an API; here the harness passes the matrix
directly.)

```
[[0,0],[1,1]]                    ->  0
[[0,0],[0,1]]                    ->  1
[[0,0],[0,0]]                    ->  -1
[[0,0,0,1],[0,0,1,1],[0,1,1,1]]  ->  1
```

**Constraints:** `1 <= rows, cols <= 100`. The harness and bench draw
past these (1000x1000, 500x500) to probe at scale.

Each arm is `fn leftmost_column(matrix: Vec[Vec[i32]]) -> i32` (the
solution arm as `Solution.leftmost_column`).

## Approaches

| file | mechanism |
|---|---|
| `leftmost_column.kara` ★ | staircase from the top-right corner: a 1 moves left, a 0 moves down. O(rows + cols) |
| `leftmost_column_solution.kara` | the Solution template's arm: binary-search each sorted row for its first 1, keep the smallest. O(rows * log cols) |
| `leftmost_column_brute.kara` | scan columns left to right, rows top to bottom; first 1 wins. O(rows * cols) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's four
examples plus single-cell matrices (`0 1 -1 1 0 -1`); a 1000x1000
matrix with LCG-drawn row thresholds (`1000x1000 matrix: 0`); and
2000 random cases up to 12x12 (`2000 random cases: 1648 in all,
checksum 105979233`). The brute arm prints the same first and third
lines, but its big line runs the first 100 rows only (`first 100 of
1000 rows: 2`). `leftmost_column.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: every cell inspected, smallest column holding a 1
kept. 1500 random cases up to 10x10, each with one more row drawn
for P3. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is -1 or a valid column |
| P3 | an extra row never raises a found answer |
| P4 | prepending a zero column shifts a found answer by one |
| P5 | reading the rows backwards changes nothing |
| P6 | the ★ arm's answer |

All 13,500 checks pass on every arm: `1500 cases: checksum
712682574, 13500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 rounds of a 500x500 sorted binary
matrix, generation included (the staircase itself is at most 1000
steps, so this mostly measures matrix construction). Every
implementation prints `20 rounds of 500x500 matrix: checksum
843876474`. C uses a static flat array; the others nested vectors or
lists.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
