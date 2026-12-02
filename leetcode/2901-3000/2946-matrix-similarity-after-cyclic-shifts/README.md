# 2946. Matrix Similarity After Cyclic Shifts

You are given an `m x n` integer matrix `mat` and an integer `k`. The
matrix rows are 0-indexed.

The following process happens `k` times:

- **Even-indexed** rows (0, 2, 4, ...) are cyclically shifted to the
  left.
- **Odd-indexed** rows (1, 3, 5, ...) are cyclically shifted to the
  right.

Return `true` if the final modified matrix after `k` steps is identical
to the original matrix, and `false` otherwise.

```
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]], k = 4  ->  false
mat = [[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], k = 2  ->  true
mat = [[2, 2], [2, 2]], k = 3  ->  true
```

**Constraints:** `1 <= mat.length <= 25`; `1 <= mat[i].length <= 25`;
`1 <= mat[i][j] <= 25`; `1 <= k <= 50`.

A row comes back from a shift by `k` exactly when it is unchanged by
the opposite shift, so the direction of each row never matters: the
question is whether every row equals itself rotated by `k`.

## Approaches

| file | mechanism |
|---|---|
| `shift.kara` ★ | every cell compared with the cell `k` along from it, cyclically, the first mismatch answering `false`. O(mn) |
| `shift_rotate.kara` | as the statement does it: the matrix cloned, the even rows `rotate_left` and the odd rows `rotate_right` by `k` modulo the width, and the result compared with the original by `==`. O(mn) |
| `shift_period.kara` | by period: a row fixed by a shift of `k` is fixed by every multiple of it modulo the width `n`, which are the multiples of `gcd(k, n)`, so each cell is compared with the one `gcd(k, n)` along, by nested `all`. O(mn) |
| `shift_doubled.kara` | by doubling: each row written twice by `extend_from_slice` holds every rotation as a window of its width, and the window `k % n` in is compared with the row as slices. O(mn) |
| `shift_solution.kara` | a Rust solution as LeetCode's Rust users write it: `k as usize % n` and `mat.iter().all(\|row\| (0..n).all(..))`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a 25 x
25 matrix, LeetCode's most, whose rows repeat every 5, shifted by 50
and by 49; then a count and a checksum of the similar ones over 20000
random matrices of 1 to 25 rows and columns whose rows repeat with a
random period dividing the width, one cell changed in a quarter of
them, shifted by 1 to 50. `shift.py` mirrors the ★ arm and its output
is byte-identical.

```
false true true
true false
20000 random matrices: 5295 similar, checksum 627298929
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `k` steps, each moving every even row one place left
and every odd row one place right, then the matrix compared with the
original. It draws 1000 random matrices of 1 to 6 rows and columns
whose rows repeat with a period dividing the width, one cell changed in
a quarter of them, shifted by 1 to 12, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the shift grown by the width: the same answer |
| P3 | the rows in reverse order: the same answer |
| P4 | every row written backwards: the same answer |
| P5 | a shift by the width: always similar |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 matrices, 663 similar: checksum
982662534, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python simulation over the same matrices gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. No mutant swaps a row's direction or compares
all but the last cell of a window: both are equivalent, since a row
fixed by a shift is fixed by the opposite one, and a rotation that
matches every cell but one matches that one too.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every row shifted by one | P1 136, P5 473, P6 136 |
| M2 | ★: the first row never checked | P1 73, P3 38, P6 73 |
| M3 | rotate: each row rotated one place too far | P1 276, P5 473, P6 276 |
| M4 | rotate: the odd rows never rotated | P1 32, P3 41, P6 32 |
| M5 | period: half the period checked | P1 398, P5 425, P6 398 |
| M6 | period: the first cell never compared | P1 50, P4 29, P6 50 |
| M7 | doubled: the window started one short | P1 277, P5 473, P6 277 |
| M8 | doubled: the window started at twice the shift | P1 84, P6 84 |
| M9 | solution: the shift one too far | P1 276, P5 473, P6 276 |
| M10 | solution: half of each row checked | P1 12, P4 22, P6 12 |

## Benchmarks

The bench draws 10000 matrices of 25 x 25, LeetCode's most, whose rows
repeat every 5, each with a shift that is a multiple of 5 three times
in four (so every cell is compared) and otherwise from 1 to 50, all
first, then answers each 10 times by the ★ arm in all five languages.
Every implementation prints `10000 matrices of 25 x 25, 10 rounds:
checksum 925115970`.

BENCHTAB

## Verification

All five arms print the same output as `shift.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `iter_mut` with
`enumerate` and `rotate_left` / `rotate_right` on the rows, `==` on
two `Vec[Vec[i64]]`, and slice comparison of `doubled[start..start +
n]` with `row[..]`.

LeetCode's Rust template took 14 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `k as usize % n` lost its cast, the `i32` widening to
the `i64` length on its own; `Solution::` took `.`, and the `|&x|` lost its
`&`.
