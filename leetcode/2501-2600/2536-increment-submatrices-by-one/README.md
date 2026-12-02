# 2536. Increment Submatrices by One

You are given a positive integer `n`, indicating that we initially have
an `n x n` **0-indexed** integer matrix `mat` filled with zeroes.

You are also given a 2D integer array `query`. For each `query[i] =
[row1_i, col1_i, row2_i, col2_i]`, you should do the following
operation:

- Add `1` to **every element** in the submatrix with the **top left**
  corner `(row1_i, col1_i)` and the **bottom right** corner `(row2_i,
  col2_i)`. That is, add `1` to `mat[x][y]` for all `row1_i <= x <=
  row2_i` and `col1_i <= y <= col2_i`.

Return the matrix `mat` after performing every query.

```
n = 3, queries = [[1,1,2,2],[0,0,1,1]]  ->  [[1,1,0],[1,2,1],[0,1,1]]
n = 2, queries = [[0,0,1,1]]            ->  [[1,1],[1,1]]
```

**Constraints:** `1 <= n <= 500`; `1 <= queries.length <= 10^4`;
`0 <= row1_i <= row2_i < n`; `0 <= col1_i <= col2_i < n`.

## Approaches

| file | mechanism |
|---|---|
| `submatrices.kara` ★ | a difference matrix one row and one column larger than the answer: each query adds 1 at its top-left corner, takes 1 off just right of its top-right and just below its bottom-left, and gives 1 back just past its bottom-right; the answer is its prefix sums, each cell from the cell above, the cell to its left and the corner between. O(q + n^2) |
| `submatrices_rows.kara` | one difference row per matrix row: each query marks its two column edges in every row it covers, and a running sum along each row is the answer. O(q n + n^2) |
| `submatrices_naive.kara` | the statement as written: every query adds 1 to each cell of its submatrix. O(q n^2) |
| `submatrices_rec.kara` | recursion: the ★ arm's difference matrix marked by a recursion over the queries, and its prefix sums by a recursion over the cells in row-major order; at most q deep, then n^2 deep in tail position |
| `submatrices_iter.kara` | iterators: the difference matrix a `fold` over the queries, each row a running sum (`scan`) of its differences, and the rows a `scan` that adds each to the sum so far with a `zip` |
| `submatrices_solution.kara` | LeetCode's Rust template: an `i32` and a `Vec<Vec<i32>>` in, `Vec<Vec<i32>>` out; the ★ arm's difference matrix with the prefix sums taken in place, rows then columns, and the extra row and column truncated; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, among them one cell counted three times and four queries that
leave only the centre of a 3 x 3 matrix untouched, each matrix in full;
then 2000 random cases of `n` to 6 and up to 8 queries, and 40 of `n`
to 100 and up to 1000 queries, as the total of every cell and a
checksum. `submatrices.py` mirrors the ★ arm and its output is
byte-identical, and the mirror was checked on 3000 random cases of `n`
to 7 and up to 9 queries against a cell-by-cell reading of the
statement, and the two agreed on every case. The harness stays at `n`
to 100 and 1000 queries, below the constraints, so that the naive arm
runs in about a second and a half under `karac __mir-run`; the bench
takes cases at the constraints' far end.

## Check and fix

Every arm's harness built its random queries the natural way, `let mut
queries = Vec.new();` and a `queries.push([a.min(b), c.min(d), a.max(b),
c.max(d)])` for each, and returned `queries` from a `-> Vec[Array[i64,
4]]`. A list literal is a `Vec` unless its slot asks for an `Array`
(design.md § Collection literals), and a `push` into a `Vec.new()`
whose element type is still open asks for nothing, so `check` refused
the return with a bare "expected 'Vec[Array[i64, 4]]', found
'Vec[Vec[i64]]'" and no fix. B-2026-12-02-8 names the binding and the
reason, and its machine fix declares `queries: Vec[Array[i64, 4]]`, after
which each pushed literal builds an `Array`. The same refusal and fix
met the bench's `cases.push(queries)`.

The harness also wrote its fixed cases with Rust's `vec![..]`, which
`check` warns on as the deprecated spelling of the list literal, and
`karac fix` rewrites (seven warnings in each arm). With
B-2026-12-02-8, `check` reports 1 error and 7 warnings on the ★, rows,
naive and rec arms, and `karac fix` carries each in one call, reporting
8 edits; a second call finds nothing.

The iter arm as first written took both running sums as Rust's `scan`
does, writing the lent state: `scan(0, |sum, v| { *sum += v;
Some(*sum) })` along each row, and `scan(Vec.filled(n, 0), |acc, row|
{ *acc = acc.iter().zip(row.iter()).map(|(a, b)| a + b).collect();
Some(acc.clone()) })` down the rows. `check` gave the first the
Rust-scan diagnostic and its rewrite (B-2026-11-08-45), but the second
reads its state through methods, `acc.iter()` and `acc.clone()`, which
the rewrite counted as bare uses, so it got four unrelated errors
instead: a deref error, two closure-type mismatches and an unsatisfied
`FromIterator` bound. B-2026-12-02-9 counts a reading method call on
the state as a read through it, as Rust's auto-deref makes it, unless
the method writes its receiver (`push`, `insert`, `sort`, ..). With it,
`check` reports 4 errors and 7 warnings on the arm: the two scans, the
harness's return and the follow-on `FromIterator` bound, and `karac
fix` carries it in one call, reporting 13 edits. The rewrite it writes
for the second scan reads `|acc: Vec[i64], row| { let acc: Vec[i64] =
..; Some((acc.clone(), acc.clone())) }`, with one clone more than it
needs, and the arm keeps it as written.

The template wrote `struct Solution;`, `Vec<Vec<i32>>` three times, a
`&queries` loop and a `Solution::range_add_queries` call. `check`
reports those 6 errors and `karac fix` carries it in one call, reporting
27 edits, among them `Vec.filled(n + 1, Vec.filled(n + 1, 0i32))` for
`vec![vec![0i32; n + 1]; n + 1]`, `for q in ref queries`, and the
`usize` index casts made `i64`; a second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each cell counted against every query, one by one. It
checks 300 random cases of `n` to 8 and up to 10 queries, and 100 whose
queries are drawn from five shapes that reach the edges: whole rows,
whole columns, single cells, the whole matrix and random submatrices;
all are drawn before any arm answers. It built those queries with
`queries.push(match shape { 0 => [..], 1 => [a, 0, a, n - 1], .. })`
into a `Vec[Array[i64, 4]]`, and `check` refused the `match` with
"expected 'Array[i64, 4]', found 'Vec[i64]'", though an `if` or `match`
of list literals takes an `Array` annotation at a `let` or a function's
argument. A `push` argument passed its expected element type to a bare
list literal but not into the branches of an `if` or `match`;
B-2026-12-02-10 lets it.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the cells add up to the queries' areas |
| P3 | the queries in reverse order: the same matrix |
| P4 | every query's rows and columns swapped: the matrix transposed |
| P5 | the first half of the queries and the rest, answered apart: their sum |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases: checksum 704116884, 14400 checks
over 6 arms: 0 failures` under every lane in Verification; the checksum
of the literal answers was checked against a Python cell-by-cell
reading. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm and five to
each of the others, each run under both `karac __mir-llvm-run` and
`karac __mir-run`. Seventeen are kept, three to each Kāra arm and two to
the Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the top-right corner not taken off | P1 315, P2 315, P4 332, P6 315 |
| M3 | ★: the corner added rather than taken off | P1 339, P2 339, P6 339 |
| M6 | ★: the corner read from the row above only | P1 322, P2 311, P4 335, P6 322 |
| M9 | rows: the running sum from the third column | P1 296, P2 296, P4 330, P6 296 |
| M10 | rows: the extra column kept and the first dropped | P1 400, P2 379, P4 350, P6 400 |
| M11 | rows: a query counted twice in its top row | P1 400, P2 400, P4 351, P6 400 |
| M12 | naive: the columns from the query's top row | P1 326, P2 314, P4 324, P6 326 |
| M14 | naive: rows and columns swapped | P1 330, P6 330 |
| M15 | naive: the first query skipped | P1 400, P2 400, P3 298, P5 350, P6 400 |
| M18 | rec: the last cell not filled | P1 261, P2 261, P6 261 |
| M19 | rec: the first column without the cell above | P1 291, P2 291, P4 320, P6 291 |
| M21 | rec: the cell above read from the left | P1 351, P2 349, P4 351, P6 351 |
| M22 | iter: the row sums from the second cell | P1 400, P2 345, P4 351, P6 400 |
| M23 | iter: the column sums not carried | P1 346, P2 346, P4 351, P6 346 |
| M24 | iter: the bottom-right corner taken off | P1 250, P2 250, P6 250 |
| M29 | solution: the row sums read from the row above | P1 340, P2 331, P4 335, P6 340 |
| M30 | solution: the top-left corner counted twice | P1 400, P2 400, P6 400 |

P1 and P6 kill all seventeen, P2 sixteen, P4 eleven, and P3 and P5 one
each: an edit that keeps every query but miscounts one keeps its
mistake when the queries are reversed or split, so only a dropped query
shows there.

Two of the first thirty-one edits were replaced. The rec arm's cells
filled in column-major order is equivalent: the cell above, the cell
to the left and the corner are all filled before a cell in either
order, and it passed every check. The iter arm's row before the matrix
emitted did not type-check. They became the rec arm's first column
without the cell above and the iter arm's bottom-left corner never
taken off (M19, M25).

Fourteen are not kept, and none survives. Nine fail exactly as another:
the ★ arm's bottom edge one row early (M4), the rows arm's last row
left out and right edge at the last column (M7, M8) and the naive arm's
last column left out (M13) all alike; the rec arm's last query not
marked and the iter arm's queries folded from the second (M17, M26) as
the naive arm's first query skipped (M15); the ★ arm's bottom-right
corner not given back (M2) as the iter arm's taken off (M24); and the
rec arm's bottom-left corner given back, the iter arm's never taken off
and the template's bottom edge never taken off (M20, M25, M31) alike.
The other five fail in ways of their own, in arms that already hold
their kept edits: the ★ arm's first row without its left neighbour
(M5), the naive arm's first row of each query left out (M16), and the
template's column sums from the third row and right edge at the last
column (M27, M28).

## Verification

Every arm prints the same output as `submatrices.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Under `karac __mir-run` the arms take 0.5 to 1.6 s and the differential
1.8 s; under `karac __mir-llvm-asan` the arms take 0.5 to 0.7 s and the
differential 1.0 s; and under `karac run` the differential takes 0.6 s.

## Benchmarks

The bench builds 20 cases once from its own generator, each of `n` =
500 and 10000 random queries, the constraints' far end, then makes 30
passes. Each pass asks every case, starting at an offset the checksum
so far picks, and folds a checksum of each answer plus the pass into
the checksum. The bench uses the ★ arm in all five languages; C
allocates the two matrices per call, as the others do. Every
implementation prints `30 passes over 20 cases of n = 500 and 10000
queries: checksum 663637849`.

BENCHTAB
