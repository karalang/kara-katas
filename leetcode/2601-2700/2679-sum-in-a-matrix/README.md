# 2679. Sum in a Matrix

You are given a 0-indexed 2D integer array `nums`. Initially your score
is 0. Perform the following operations until the matrix becomes empty:
from each row, select the largest number and remove it (in case of a
tie, it does not matter which number is chosen); then identify the
highest number among all those removed and add it to your score. Return
the final score.

```
nums = [[7,2,1],[6,4,2],[6,5,3],[3,2,1]]  ->  15
nums = [[1]]                              ->  1
```

**Constraints:** `1 <= nums.length <= 300`; `1 <= nums[i].length <=
500`; `0 <= nums[i][j] <= 10^3`.

## Approaches

| file | mechanism |
|---|---|
| `matrix.kara` ★ | each row sorted, so the numbers removed together at the j-th step are the rows' j-th largest, one column of the sorted rows; the largest of each column is added. O(m n log n) |
| `matrix_heap.kara` | each row in a `PriorityQueue` of its own, and the steps done as the statement says: every row's largest popped, the largest of those added, until the rows are empty. O(m n log n) |
| `matrix_naive.kara` | the steps done on a copy of the matrix: each row scanned for its largest number, which is taken out with `remove`, and the largest of those taken out added. O(m n^2) |
| `matrix_rec.kara` | recursion: with the rows sorted, the score from column c on is the largest number of column c plus the score from column c + 1 on. Depth: n |
| `matrix_iter.kara` | iterators: the rows `map`ped to sorted copies, each column index `map`ped to the `max` of the rows' numbers there, and the maxima `sum`med |
| `matrix_solution.kara` | LeetCode's Rust template: `mut nums: Vec<Vec<i32>>` in, `i32` out, each row sorted in place with `sort_unstable` through `iter_mut`, and the columns' maxima summed with `(0..nums[0].len()).map(..).sum()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one row, one column, every number alike, and each row's largest in a
different place), then 2000 random matrices of 1 to 6 rows and columns
with numbers from 0 to 20, and 3 of 100 by 200 with numbers from 0 to
1000, as a total of the answers and a checksum. The big cases are 100 by
200, not 300 by 500, because the naive arm removes from the middle of
every row at every step. `matrix.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against the steps done one by
one, on 5000 random matrices of 1 to 5 rows and columns, and the two
agreed on all of them.

## Check and fix

The heap arm was first written with `let mut heap =
PriorityQueue.new();` and `heap.push(x)` for each `x` of
`row.iter()`. `check` refuses it at `heaps.push(heap)` (E0200:
expected `PriorityQueue[i64]`, found `PriorityQueue[ref i64]`), as the
loop lends each number and the first push made the heap one of
references; it offers no fix, and names the push into `heaps` rather
than the one that set the heap's type. The heap's type was written out,
`PriorityQueue[i64]`, and the numbers are copied in. `check` flagged
none of the other four Kāra arms, and `karac fix` finds nothing on them.

The template wrote `mut nums: Vec<Vec<i32>>`, `sort_unstable`,
`struct Solution;`, and an adapter with `Vec<Vec<i32>>`, a `|&x|`
closure, a `Solution::` call and `as i64`. `check` reports 6 errors
and `karac fix` carries the arm in one call, reporting 13 edits. The
`mut` parameter becomes `nums: own Vec[Vec[i32]]` with `let mut nums =
nums;` at the body's start, as Kāra writes a parameter's mode in its
type; `sort_unstable` becomes `sort`, the one Kāra has; the generic
brackets, the struct, the closure's `&` and the `::` path take Kāra's
spelling, and the adapter's `as i64` goes, as the `i32` result widens.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: until the matrix is empty, the largest number of every row
found with `max`, its place with `position`, and removed; the highest
of those removed added to the score. It checks 400 random matrices of 1
to 5 rows and columns with numbers from 0 to 9, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the rows in reverse order: the same answer |
| P3 | every row written backwards: the same answer |
| P4 | every number raised by 1: the answer plus the number of columns |
| P5 | a row of zeros added: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 matrices, total 7110: checksum 719913596,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
sorted columns in Python. On a failure it prints the first ten and then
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
| M4 | ★: the last column never added | P1 400, P4 400, P6 400 |
| M5 | ★: the last row never looked at | P1 211, P2 226, P4 78, P5 211, P6 211 |
| M6 | ★: a column of zeros scoring 1 | P1 29, P4 29, P6 29 |
| M7 | heap: a 9 taken as 0 | P1 223, P4 209, P6 223 |
| M10 | heap: the popped number pushed back | P1 302, P6 302 |
| M11 | heap: the score set, not added | P1 308, P4 310, P6 308 |
| M13 | naive: the last number never looked at | P1 131, P3 119, P6 131 |
| M14 | naive: the last row's number added | P1 254, P2 300, P5 392, P6 254 |
| M16 | naive: the last step never made | P1 371, P4 400, P6 371 |
| M17 | rec: one more past the last column | P1 400, P6 400 |
| M18 | rec: only the first column | P1 310, P4 310, P6 310 |
| M19 | rec: the first row never looked at | P1 220, P2 226, P4 78, P6 220 |
| M22 | iter: the smallest of each column added | P1 321, P5 369, P6 321 |
| M23 | iter: the rows never sorted | P1 183, P6 183 |
| M26 | iter: each column's largest raised by its place | P1 310, P6 310 |
| M30 | solution: every number halved | P1 400, P4 297, P6 400 |
| M31 | solution: a 9 read as 8 | P1 223, P4 295, P6 223 |

P1 and P6 kill all seventeen, P4 ten, P2 and P5 three each, and P3 one.
Every arm but the naive one sorts each row before it reads it, so
writing the rows backwards changes nothing they see; only the naive
arm's scan, which can miss the last number, tells the order apart.

M12 was first the naive arm taking out each row's smallest number, not
its largest. It survived, and could not have failed: the j-th smallest
numbers of the rows are the columns of the sorted rows taken from the
other end, so the same column maxima are added in the other order. M31
was first the template's first row dropped, which panics on a matrix of
one row. Both were replaced.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept.
Thirteen fail with the same counts as another edit, because the same
slip fails alike in every arm: the rows never sorted, or the naive arm
taking out each row's first number (M1, M15, M20, M27, as M23); the
smallest of each column added (M2, M28, as M22); only the first row
looked at (M3, M8, M25); one column too few, or every column's number
doubled (M9, M12, M24, as M4); and the first column skipped (M29, as
M16). The fourteenth, the rec arm's largest started at 5 (M21), fails in
a way of its own but was left over once its arm had its share.

## Verification

Every arm prints the same output as `matrix.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.29 to 0.62 s under every lane (compile included where there is one),
except the heap and naive arms under `karac __mir-run`, 1.3 and 1.1 s;
the differential takes 0.55 to 0.98 s.

## Benchmarks

The bench builds a 300 by 500 matrix of numbers from 0 to 1000 once from
its own generator, then makes 150 passes, each setting 1000 cells the
generator picks to new numbers and asking for the sum, and folds every
answer plus the pass into the checksum. It uses the ★ arm's copy of the
rows, each sorted, and the largest of each column in all five
languages, each with its own library sort: `sort` in Kāra and Rust,
`qsort` in C, `sort.Slice` in Go and `list.sort` in Python. Every
implementation prints `150 passes over a 300 by 500 matrix: checksum
543523559`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
