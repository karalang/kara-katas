# 3000. Maximum Area of Longest Diagonal Rectangle

You are given a 2D **0-indexed** integer array `dimensions`.

For all indices `i`, `0 <= i < dimensions.length`, `dimensions[i][0]`
represents the length and `dimensions[i][1]` represents the width of
the rectangle `i`.

Return *the **area** of the rectangle having the **longest** diagonal.
If there are multiple rectangles with the longest diagonal, return the
area of the rectangle having the **maximum** area.*

```
dimensions = [[9, 3], [8, 6]]  ->  48
dimensions = [[3, 4], [4, 3]]  ->  12
```

**Constraints:** `1 <= dimensions.length <= 100`;
`dimensions[i].length == 2`; `1 <= dimensions[i][0], dimensions[i][1]
<= 100`.

## Approaches

| file | mechanism |
|---|---|
| `diagonal.kara` ★ | the diagonals compared squared, length^2 + width^2, so in whole numbers, with the area breaking a tie; one pass keeps the best pair. O(n) |
| `diagonal_max.kara` | each rectangle mapped to the tuple (squared diagonal, area), and the largest taken by `max()`, which orders the diagonal first and the area on a tie. O(n) |
| `diagonal_sorted.kara` | a copy sorted by `sort_by` with `cmp(..).then(..)`, longest squared diagonal first and then largest area, and the first one's area read off. O(n log n) |
| `diagonal_float.kara` | the diagonals as the statement has them, `f64` square roots of the whole-number squares; `sqrt` is correctly rounded, so two roots are equal exactly when the squares are. O(n) |
| `diagonal_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let (l, w) = (d[0], d[1])`, `l * l + w * w` against the longest so far, and `ans.max(l * w)` on a tie, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100
rectangles, LeetCode's most, all `[100, 100]`, and `[1, 7]` against
`[5, 5]`, whose diagonals are equal; then the areas' sum and a checksum
over 20000 random lists of 1 to 100 rectangles with sides up to 10 or
100. `diagonal.py` mirrors the ★ arm and its output is byte-identical.

```
48 12
10000 25
20000 random lists: areas 80670280, checksum 608152378
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each rectangle asked whether any other has a longer
diagonal, compared squared, the ones with none kept, and the largest
area among them. It draws 2000 random lists of 1 to 8 rectangles with
sides up to 3, 7 or 100, all before any arm answers; the small sides
make equal diagonals common.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the rectangles in reverse order: the same area |
| P3 | every rectangle turned, length and width swapped: the same area |
| P4 | every side doubled: four times the area |
| P5 | a `[1, 1]` appended, the shortest diagonal there is: the same area; and the area at most half the longest squared diagonal |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, areas 3165187: checksum 74708036,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same lists gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie never broken by the area | P1 2, P2 2, P6 2 |
| M2 | ★: the half perimeter taken for the area | P1 1976, P4 2000, P5 50, P6 1976 |
| M3 | max: the smallest tuple taken | P1 1718, P5 1685, P6 1718 |
| M4 | max: the area ordered first | P1 230, P6 230 |
| M5 | sorted: a tie broken by the smaller area | P1 2, P6 2 |
| M6 | sorted: only the lengths compared | P1 470, P3 881, P6 470 |
| M7 | float: a tie taking the later area | P2 2 |
| M8 | float: the root of the sides' sum | P1 182, P6 182 |
| M9 | solution: a tie broken by the smaller area | P1 2, P6 2 |
| M10 | solution: the width left unsquared | P1 469, P3 874, P4 1, P6 469 |

## Benchmarks

The bench draws 20000 lists of 100 rectangles with sides up to 100,
LeetCode's most, all first, then answers each 50 times by the ★ arm in
all five languages, every area folded into the checksum. Kāra, Rust
and Go hold each rectangle as its own two-element list, as LeetCode
passes them; C holds them as pairs in one array. Every implementation
prints `20000 lists of 100 rectangles, 50 rounds: checksum 459011466`.

BENCHTAB

## Verification

All five arms print the same output as `diagonal.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`max()` over tuples and `.unwrap().1`, `sort_by` with
`cmp(..).then(..)` on two products, `(.. as f64).sqrt()` with `0.0` as
the start, and `dimensions.iter().rev().cloned().collect()` of a list
of lists.

LeetCode's Rust template took 14 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`; the `&Vec<Vec<i64>>` parameter
became `ref Vec[Vec[i64]]`; the `|&x|` lost its `&`; `Solution::` took
`.`, and the final `as i64` went. `let (l, w) = (d[0], d[1])`, `else
if` and `ans.max(l * w)` passed as written.
