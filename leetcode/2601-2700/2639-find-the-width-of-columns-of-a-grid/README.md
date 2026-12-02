# 2639. Find the Width of Columns of a Grid

You are given a 0-indexed `m x n` integer matrix `grid`. The width of a
column is the maximum length of its integers, where the length of an
integer `x` is `len` digits if `x` is non-negative, and `len + 1`
otherwise. Return an integer array `ans` of size `n` where `ans[i]` is
the width of the `i`th column.

```
grid = [[1],[22],[333]]                   ->  [3]
grid = [[-15,1,3],[15,7,12],[5,6,-2]]     ->  [3,1,2]
```

**Constraints:** `1 <= m, n <= 100`; `-10^9 <= grid[r][c] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `width.kara` ★ | a number's length is its digits, counted by dividing by 10 until nothing is left (one for 0), and one more for a minus sign; each column's width is the longest. O(mn log m) for numbers up to m |
| `width_text.kara` | each number written out with `to_string()`, and its length in characters, the minus sign among them, compared down each column |
| `width_naive.kara` | each column's width tried from 1 upward until every number in it fits: a number fits in w characters when it is below 10^w, or, negative, above -10^(w - 1). O(mn w) for the widest column w |
| `width_rec.kara` | recursion: a number's digits are one more than those of the number divided by 10, down to a single digit, and a column's width is the longer of its first row's number and the width of the rows below. Depth: the digits, and m |
| `width_iter.kara` | iterators: for each column, `map` over the rows gives each number's length, its digits counted by `successors` dividing by 10 and `count`, plus one for a sign, and `max` takes the widest |
| `width_solution.kara` | LeetCode's Rust template: `Vec<Vec<i32>>` in, `Vec<i32>` out, `vec![0; n]`, `for row in &grid`, `.iter().enumerate()` with a `&x` pattern, and `x.to_string().len() as i32`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (a 0, the two ends of the range, a negative one digit beside a
positive two, and the widths 1 to 3 in one row), then 2000 random grids
of 1 to 5 rows and columns and 3 of 100 by 100, each number of 1 to 9
digits and either sign, as a total of the widths and a checksum.
`width.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against Python's own `len(str(x))`, on 5000 random
grids of 1 to 6 rows and columns of numbers up to 10^9 of either sign,
and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<Vec<i32>>` and `Vec<i32>`, `vec![0; n]`, `for
row in &grid`, a `&x` pattern, `struct Solution;`, a `Solution::` call
and `|&x|` and `|&w|` closures. `check` reports 9 errors and `karac fix`
carries the arm in one call, reporting 15 edits: the generic brackets,
the struct and the `::` path take Kāra's spelling, `vec!` becomes
`Vec.filled(n, 0)`, `&grid` becomes the borrow `ref grid`, and the `&`
leaves the patterns. The casts stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each number written out a digit at a time, a minus sign
before a negative one, and each column's longest text. It checks 400
random grids of 1 to 5 rows and columns of numbers of 0 to 6 digits and
either sign, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the rows in reverse order: the same answer |
| P3 | the columns in reverse order: the answer reversed |
| P4 | every number times 10: each column one wider, or 1 if all are 0 |
| P5 | each row's first number copied to its end: the answer with its first width copied to its end |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 6030: checksum 678333932,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python's `len(str(x))`. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: 0 counted no digits | P1 40, P4 40, P6 40 |
| M4 | ★: the last row kept, not the widest | P1 279, P2 312, P4 129, P6 279 |
| M6 | ★: the sign counted for 0 too | P1 45, P4 45, P6 45 |
| M7 | text: the text one shorter | P1 400, P4 40, P6 400 |
| M8 | text: the last row never read | P1 262, P2 258, P4 104, P6 262 |
| M10 | text: the first column skipped | P1 400, P3 326, P4 400, P5 400, P6 400 |
| M13 | naive: every column measured by the last | P1 309, P3 263, P4 39, P5 263, P6 309 |
| M14 | naive: 10 fitting one character | P1 1, P4 2, P6 1 |
| M16 | naive: the bounds grown a hundredfold | P1 383, P4 330, P6 383 |
| M17 | rec: 10 one digit | P1 9, P4 4, P6 9 |
| M19 | rec: the first row skipped | P1 244, P2 258, P4 111, P6 244 |
| M21 | rec: every column measured by the first | P1 309, P3 263, P4 39, P6 309 |
| M24 | iter: the narrowest kept | P1 319, P4 237, P6 319 |
| M25 | iter: the first row only | P1 285, P2 312, P4 114, P6 285 |
| M26 | iter: the digits counted from a tenth | P1 391, P4 63, P6 391 |
| M27 | solution: the absolute value written | P1 339, P6 339 |
| M29 | solution: each width written one column on | P1 309, P3 250, P4 39, P5 263, P6 309 |

P1 and P6 kill all seventeen, P4 sixteen, P2 and P3 four each, and P5
three.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit, because the same slip
fails alike in every arm: the sign never counted, or the absolute value
written (M2, M9, M12, M18, M23, as M27); the first row only (M3, as
M25); one digit short from 10 up (M5, as M26); the narrowest kept (M11,
as M24); every length one longer or one shorter (M15, M30, as M7); the
digits dropped two at a time (M20, as M16); 10 counted one digit (M22,
as M17); the first row skipped (M28, as M19); and the last column
dropped (M31, as M10).

Three edits were replaced before the final run because they failed
with the same counts as another, which would have left their arm
without its share of distinct ones: only the first row checked in the
naive arm (as M25), the last row never read in the rec arm (as M8), and
the last length kept in the template arm (as M4). Their places went to
M13, M21 and M29.

## Verification

Every arm prints the same output as `width.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing
on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 0.77 s under every lane (compile included where there is one),
and the differential 0.51 to 1.0 s.

## Benchmarks

The bench builds a 200 by 200 grid once from its own generator, each
number of 1 to 9 digits and either sign, then makes 1000 passes, each
giving 50 cells the generator picks a new number and asking for the
widths, and folds their total plus the pass into the checksum. It uses
the ★ arm's division by 10 in all five languages, the grid one array in
C and nested vectors, slices or lists in the rest. Every implementation
prints `1000 passes over a 200 by 200 grid: checksum 231238530`, under
both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
