# 2545. Sort the Students by Their Kth Score

There is a class of `m` students and `n` exams. You are given an `m x n`
integer matrix `score`, where each row is one student and `score[i][j]`
is the score student `i` got in exam `j`. The matrix holds distinct
integers only. You are also given an integer `k`. Sort the students
(the rows of the matrix) by their scores in the `k`th exam, from the
highest to the lowest, and return the matrix after sorting it.

```
score = [[10,6,9,1],[7,5,11,2],[4,8,3,15]], k = 2  ->  [[7,5,11,2],[10,6,9,1],[4,8,3,15]]
score = [[3,4],[5,6]], k = 0                        ->  [[5,6],[3,4]]
```

**Constraints:** `1 <= m, n <= 250`; `1 <= score[i][j] <= 10^5`; the
scores are distinct; `0 <= k < n`.

## Approaches

| file | mechanism |
|---|---|
| `students.kara` ★ | the rows, taken by value, sorted in place by the negated kth score, so the highest comes first; the scores are distinct, so no two rows tie. O(m log m) |
| `students_index.kara` | by the row numbers: 0 to m - 1 sorted by their rows' kth scores, highest first, and the rows then taken out in that order. O(m log m) |
| `students_naive.kara` | selection: for each place from the top, the remaining row with the highest kth score swapped into it. O(m^2) |
| `students_rec.kara` | recursion: a merge sort that splits the rows in half, sorts each half, and merges them by the kth score, highest first. O(m log m), log m deep |
| `students_iter.kara` | iterators: the rows moved into a `SortedMap` keyed by their kth score, `map(\|row\| (row[k], row))`, and its values read back `rev`ersed. O(m log m) |
| `students_solution.kara` | LeetCode's Rust template: a `mut score` parameter sorted in place by `sort_by` with the comparison turned around; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and three
more; then 2000 random matrices of 1 to 6 rows by 1 to 4 columns, and
20 of 1 to 250 by 1 to 20, each with a `k`, as a checksum of the sorted
scores. Each matrix is 1 to `m n` shuffled, times the largest step
that stays within 10^5, so every score is distinct. `students.py`
mirrors the ★ arm and its output is byte-identical.

## Check and fix

`check` reported nothing on five of the Kāra arms as first written. The
iterator arm keys each row by one of its own cells, `(row[k], row)`,
reading `row[k]` before the tuple moves `row`. `check` refused it with
E0516, "cannot move `row` while it is still borrowed", and offered a
`.clone()` of the row, a copy of every row to read one cell. MIR
lowering took a bare name for an operand that runs no code, so it read
`row[k]` when it built the tuple, after the move. That was kara
B-2026-12-02-232, fixed in the compiler: a bare name whose type is not
`Copy` now counts as an effect, so the places before it are read
first, left to right as written. The arm now checks with nothing to
report.

The template wrote `struct Solution;`, a `mut score: Vec<Vec<i32>>`
parameter, `cmp(&a[k])`, a `Vec<Vec<i32>>` binding in the adapter and a
`Solution::` call. `check` reports 7 errors and `karac fix` carries the
arm in one call, reporting 14 edits: the parameter becomes `score: own
Vec[Vec[i32]]` with `let mut score = score;` in the body, the `&`
goes, and the generics take brackets. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each row put at the place given by how many rows have a
higher kth score. It checks 400 random matrices of 1 to 6 rows by 1 to
4 columns of distinct scores, each with a `k`; all are drawn before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the rows given in reverse: the same answer |
| P3 | every score `s` made `100001 - s`: the answer reversed, its scores changed the same way |
| P4 | the kth column moved to the front and `k` made 0: the answer with that column moved to the front |
| P5 | a row put last whose kth score is above every other: that row, then the answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 matrices, 1416 rows: checksum 831199242,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal rows were checked against a
Python sort. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: lowest first | P1 342, P5 400, P6 342 |
| M2 | ★: sorted by the first score | P1 139, P4 139, P5 186, P6 139 |
| M3 | ★: sorted by the row's sum | P1 187, P2 79, P3 79, P5 303, P6 187 |
| M8 | index: the first row repeated | P1 342, P3 342, P5 400, P6 342 |
| M9 | index: the rows in their first order | P1 281, P2 342, P3 342, P5 400, P6 281 |
| M11 | index: the last row dropped | P1 400, P3 342, P6 400 |
| M14 | naive: the last place left out | P1 188, P2 165, P3 222, P5 282, P6 188 |
| M15 | naive: the best swapped to the end | P1 270, P2 227, P3 270, P5 342, P6 270 |
| M16 | naive: the search from the place after | P1 240, P2 319, P3 317, P5 309, P6 240 |
| M18 | rec: the right half's rest dropped | P1 295, P2 342, P3 342, P5 38, P6 295 |
| M19 | rec: the left half unsorted | P1 120, P2 172, P3 207, P5 99, P6 120 |
| M20 | rec: the right half taken twice | P1 342, P2 342, P5 400, P6 342 |
| M24 | iter: the top row dropped | P1 400, P3 342, P5 400, P6 400 |
| M25 | iter: keyed by the score halved | P5 380 |
| M26 | iter: the bottom row first | P1 342, P3 270, P5 400, P6 342 |
| M29 | solution: the scores cut to 16 bits | P1 400, P3 400, P5 357, P6 400 |
| M30 | solution: the first row kept first | P1 234, P2 342, P3 342, P5 400, P6 234 |

P1, P5 and P6 kill sixteen, P3 thirteen, P2 nine and P4 one. M25 is
killed by P5 alone: halving the key by 2000 merges two rows' keys only
when their scores are close, which the differential's spread-out
scores reach only once a row just above the top is added.

Two of the thirty-one first edits were replaced. The rec arm's halves
split one late recursed without end on two rows and overflowed the
stack, and the template's `k` read one column over mixed `usize` with
`i64`, which `check` refused. Two rows taken as sorted and `k` read as
the last column took their places. None of the thirty-one survived or
failed differently under the two backends.

Fourteen are not kept, and none survives. Eight fail exactly as a kept
edit: lowest first in the index, naive, rec, iter and template arms
(M7, M12, M17, M22, M27, as M1), and sorted by the first column in the
index, iter and template arms (M10, M23, M31, as M2). Four fail alike
in pairs: the ★ arm's last row left in place and the naive arm's search
one row short (M4, M13), and the ★ arm sorted by the last score and the
template's `k` read as the last column (M5, M28). The other two (M6,
M21) fail in ways of their own and are left out only because each arm
keeps three.

## Verification

Every arm prints the same output as `students.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.5 s and the differential 1.5 s; under
`karac __mir-llvm-asan` the arms take 0.4 to 0.6 s and the differential
1.0 s.

## Benchmarks

The bench builds 100 matrices of 250 rows by 20 columns of distinct
scores once from its own generator, then makes 200 passes. Each pass
swaps two rows of every matrix (picked by the generator), then sorts a
copy of every matrix by a column the generator picks, starting at an
offset the checksum so far picks, and folds each sorted row's first and
kth scores plus the pass into the checksum. The bench uses the ★ arm in
all five languages: Rust's `sort_by_key`, Go's `sort.Slice`, Python's
`list.sort`, and in C `qsort` over row pointers into a copy. Every
implementation prints `200 passes over 100 matrices of 250 by 20:
checksum 104975807`.

BENCHTAB
