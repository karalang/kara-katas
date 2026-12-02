# 1975. Maximum Matrix Sum

You are given an `n x n` integer `matrix`. You can do the following
operation any number of times: choose any two adjacent elements of
`matrix` and multiply each of them by `-1`. Two elements are considered
adjacent if and only if they share a border. Your goal is to maximize
the summation of the matrix's elements. Return the maximum sum of the
matrix's elements using the operation mentioned above.

```
matrix = [[1,-1],[-1,1]]                ->  4
matrix = [[1,2,3],[-1,-2,-3],[1,2,3]]   ->  16
```

**Constraints:** `n == matrix.length == matrix[i].length`; `2 <= n <=
250`; `-10^5 <= matrix[i][j] <= 10^5`.

The arms are `fn max_matrix_sum(matrix: Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_matrix_sum.kara` ★ | a flip of two neighbours moves a minus sign anywhere, two at a time, so every minus can be cleared but one when their count is odd, and that one is left on the smallest magnitude: the sum of the magnitudes, the count of negatives and the smallest magnitude in one walk. O(n^2) |
| `max_matrix_sum_iter.kara` | the ★ arm's three numbers, each from the values laid out in one line by `flat_map`, with `sum`, `filter(...).count()` and `min`. O(n^2) |
| `max_matrix_sum_sort.kara` | the values sorted, the minus signs paired off from the most negative up, two at a time, and a minus left over given to the smaller in magnitude of that value and the first value not negative. O(n^2 log n) |
| `max_matrix_sum_fold.kara` | the ★ arm's sums carried through two nested `fold`s in a struct, the count of negatives kept only as its parity. O(n^2) |
| `max_matrix_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (`for &val in row.iter()`, an `i32` smallest magnitude and an `i64` sum), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`4 16`);
four edges, every value negative in an even count, three negatives with
one left on the smallest, a zero to take the last minus, and the
smallest magnitude among the positives (`10 8 6 20`); the constraints'
most, 250 rows of 250, every value `-10^5`, random values from `-10^5`
to `10^5`, and the same with one more minus (`the most: 6250000000
3119210532 3119210527`); and 3000 random cases of 2 to 6 rows of values
from -9 to 9 (`3000 random cases: checksum 23154309`).
`max_matrix_sum.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, a breadth-first search over the patterns of
signs that flips reach, agrees with it on 2000 random matrices of 2 and
3 rows. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The sort arm's first version tested `values[i] < 0` after the
pairing loop with no bound, and when every value is negative in an even
count the loop leaves `i` one past the end; the run stopped on the
index, as it should, and the arm now tests `i < values.len()` first. The
Rust solution takes 12 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]`;
`i32::MAX` to `i32.MAX`; `for &val in row.iter()` to `for val in
row.iter()`; `sum += val.abs() as i64` to `sum += val.abs()`, as the
`i32` widens itself into the `i64` sum; and in the adapter, `|&x|` to
`|x|` and `Solution::` to `Solution.`. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a breadth-first search over the patterns of flipped signs,
one bit a cell, that flips of two neighbours reach from none, and the
largest sum among them. It runs 2000 random cases of 2 or 3 rows of
values from -5 to 5. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the matrix transposed gives the same sum |
| P3 | one flip made first, of the two top-left neighbours, gives the same sum |
| P4 | the sum is at least the plain sum, at most the sum of the magnitudes, and at least that less twice the smallest magnitude |
| P5 | the rows in reverse order give the same sum |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 886757595,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried. Two edits that would have survived were set aside
before running: a zero counted among the negatives, in the ★ and the
solution arms, since a zero is then the smallest magnitude and the minus
left on it costs nothing; and the sort arm's leftover minus moved on a
tie in magnitude, which gives the same sum.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the smallest value kept in place of the smallest magnitude | P1 976, P3 688, P4 976, P6 3904 |
| M2 | ★: the minus left over costing its magnitude once, not twice | P1 531, P6 2124 |
| M3 | iter: the positives counted in place of the negatives | P1 416, P6 416 |
| M4 | iter: the parity of the negatives read the wrong way round | P1 1072, P4 26, P6 1072 |
| M5 | sort: the pairing loop run while the first of the pair is negative | P1 191, P3 229, P4 191, P6 191 |
| M6 | sort: the leftover minus moved to the larger magnitude | P1 807, P3 750, P4 807, P6 807 |
| M7 | fold: the parity kept as whether any value is negative | P1 515, P3 65, P6 515 |
| M8 | fold: the smallest magnitude started at 0 | P1 531, P6 531 |
| M9 | solution: the values summed with their signs | P1 1913, P3 1817, P4 1913, P6 1913 |
| M10 | solution: the positives counted in place of the negatives | P1 416, P6 416 |

## Benchmarks

The bench draws ten matrices of 250 rows of 250 values from `-10^5` to
`10^5` once, and makes 400 calls of the ★ arm, each on the matrix the
checksum so far picks. Every language walks its own nested lists of
64-bit integers: Kāra and Rust `Vec`s, C `malloc`'d rows, Go slices and
Python lists. Every implementation prints `400 calls: checksum
44460362`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.17 s against Rust's 0.04 s (0.15 s with overflow checks
on), C's 0.06 s and Go's 0.19 s; Python takes 4.1 s. With ten times the
calls, Kāra takes 1.62 s against Rust's 0.41 s, or 1.67 s with overflow
checks on: the gap is the check on each add to the sum.
