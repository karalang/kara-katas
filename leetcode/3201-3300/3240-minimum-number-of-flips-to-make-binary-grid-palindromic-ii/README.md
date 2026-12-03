# 3240. Minimum Number of Flips to Make Binary Grid Palindromic II

You are given an `m x n` binary matrix `grid`. A row or column is
considered **palindromic** if its values read the same forward and
backward. You can **flip** any number of cells in `grid` from `0` to
`1`, or from `1` to `0`. Return the **minimum** number of cells that
need to be flipped to make **all** rows and columns **palindromic**,
and the total number of `1`'s in `grid` **divisible** by `4`.

```
grid = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]  ->  3
grid = [[0, 1], [0, 1], [0, 0]]           ->  2
grid = [[1], [1]]                         ->  2
```

**Constraints:** `m == grid.length`, `n == grid[i].length`, `1 <= m * n
<= 2 * 10^5`, `0 <= grid[i][j] <= 1`.

## Approaches

With every row and every column a palindrome, a cell equals its mirror
images across both middle lines, so the cells fall into groups of four,
pairs on an odd middle row or column, and the centre cell of an odd by
odd grid. A group of four adds 0 or 4 to the count of 1s whatever it
is made, so only the pairs and the centre move the count modulo 4.

| file | mechanism |
|---|---|
| `flips.kara` ★ | the groups of four costed in place, the middle pairs tallied as differing or as two 1s, the count of 1s settled by a differing pair when there is one and by 2 more flips otherwise, the centre made 0. O(m n) |
| `flips_orbits.kara` | each cell's orbit of mirror images built, sorted and deduplicated, and met once from its first cell; its size says whether it is a group, a pair or the centre. O(m n) |
| `flips_counts.kara` | a dynamic program over the count of 1s modulo 4, each group set all 0s or all 1s; `best[0]` is the answer. O(m n) |
| `flips_quarter.kara` | the grid folded onto its top left quarter, each cell adding its value at `(min(i, m - 1 - i), min(j, n - 1 - j))`; a quarter cell's place says what it sums. O(m n) |
| `flips_solution.kara` | a Rust solution as LeetCode's Rust users write it: `cnt1.min(4 - cnt1)` over the quarter, `diff` and `cnt1` over the middle lines, and `ans + if diff > 0 { diff } else { cnt1 % 4 }`; carried to Kāra by `karac fix` and one edit by hand |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and four
more (a single 1, a row of six 1s, five rows of three whose middle
column pairs two 1s and holds a 1 at the centre, and a five by five
checkerboard); 200000 cells, the constraints' most (one row, one
column, and 400 rows of 500); then 3000 random grids of 1 to 9 by 1 to
9, a 1 one time in 1 to 4, folded into a checksum. `flips.py` mirrors
the ★ arm, and its output is byte-identical.

```
[3, 2, 2, 1, 2, 3, 0]
[49819, 44286, 62647]
3000 random grids: flip sum 15787, checksum 532819934
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of cells is flipped in turn, the flipped grid
is kept when all its rows and all its columns read the same both ways
and its 1s number a multiple of 4, and the smallest set kept is the
answer. It draws 2000 random grids of 1 to 4 by 1 to 4 holding at most
10 cells, a 1 one time in 1 to 4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the grid mirrored left to right: the same answer |
| P3 | the grid transposed: the same answer |
| P4 | the grid turned upside down: the same answer |
| P5 | at least the differing pairs in the rows and at least those in the columns, and 0 exactly when the grid already meets every condition |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, flip sum 2690: checksum 558044864,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same grids gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a pair of 1s on the middle row counted as one 1 | P1 287, P3 491, P5 42, P6 287 |
| M2 | ★: the count of 1s fixed even when a differing pair can fix it | P1 38, P6 38 |
| M3 | orbits: mirror images not merged | P1 1061, P5 539, P6 1061 |
| M4 | orbits: the centre made 1 | P1 629, P5 309, P6 629 |
| M5 | counts: the count of 1s never moved | P1 640, P5 539, P6 640 |
| M6 | counts: the middle row left out | P1 727, P3 913, P5 544, P6 727 |
| M7 | quarter: a fold that overwrites rather than adds | P1 1185, P2 516, P4 530, P5 770, P6 1185 |
| M8 | quarter: the last quarter row taken for a middle row in an even grid | P1 151, P3 245, P5 88, P6 151 |
| M9 | solution: a pair of 1s counted as one 1 | P1 287, P3 491, P5 42, P6 287 |
| M10 | solution: a centre read when only one side is odd | P1 506, P2 163, P4 140, P5 80, P6 506 |

## Benchmarks

The bench runs the ★ arm on 30 grids of up to 200000 cells, the
constraints' most, 100 to 999 rows, a 1 one time in 2 to 5, all drawn
before any is answered, each answered 8 rounds over, in all five
languages. Every implementation prints `30 grids of up to 200000
cells, 8 rounds: flip sum 11244696, checksum 138954780`.

BENCHTAB

## Verification

All five arms print the same output as `flips.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: a `match` on an
orbit's length with a block arm, `sort` and `dedup` on a `Vec[(i64,
i64)]` and a comparison of its first tuple with `(i, j)`, a fold that
indexes with `i.min(m - 1 - i)`, and a four-slot table replaced by a
fresh `Vec.filled(4, unreachable)` each step.

LeetCode's Rust template, with the glue, did not reach a clean check by
`karac fix` alone. The first run reported 15 fixes: `struct Solution {}`
was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `let mut ans = 0` was
given its type, `ans: i32`; the three `&grid[..]` row borrows became
`ref grid[..]`; `&&` became `and`; and in the glue `&Vec<Vec<i64>>`
became `ref Vec[Vec[i64]]`, `|&v|` lost its `&` and `Solution::` became
`Solution.`. One error was left with no machine fix: E0200 on the tail
`ans + if diff > 0 { diff } else { cnt1 % 4 }`, an `i64` returned as
`i32`. In Rust `diff` and `cnt1` take `i32` from their use; in Kāra they
default to `i64`, `cnt1 += row[j] * 2` widening the `i32` operand, and
the fix that types `ans` does not follow the two through the `if` into
the tail. A second run found nothing more to apply. I applied the
diagnostic's advice by hand, `(ans + if diff > 0 { diff } else { cnt1 %
4 }) as i32`; the next run dropped the `as i64` on the glue's result,
which the fixer had left alone while the error stood, and a run after
that found nothing left. The missing fix is of a family with the
ledger's open B-2026-12-02-202.
