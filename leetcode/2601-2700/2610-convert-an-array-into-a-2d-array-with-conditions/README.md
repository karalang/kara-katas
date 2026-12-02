# 2610. Convert an Array Into a 2D Array With Conditions

You are given an integer array `nums`. Create a 2D array from `nums`
that holds only the elements of `nums`, each as often as it appears,
where each row holds distinct integers and the number of rows is as
small as possible. Return the 2D array. If there are several answers,
return any of them; the rows may have different lengths.

```
nums = [1,3,4,1,2,3,1]  ->  [[1,3,4,2],[1,3],[1]]
nums = [1,2,3,4]        ->  [[4,3,2,1]]
```

**Constraints:** `1 <= nums.length <= 200`; `1 <= nums[i] <= nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `convert.kara` ★ | each number goes in the row after the ones its earlier copies went in: the k-th copy in row k - 1. No row then holds a number twice, and the rows are as few as the most copies of any number, which no answer can beat. O(n) |
| `convert_counts.kara` | counts first: row r holds, in order of value, every number counted more than r times, as many rows as the largest count. O(n + values x rows) |
| `convert_naive.kara` | rows filled one at a time: the numbers left are walked, and each that the row does not hold yet, found by searching the row, moves into it, until nothing is left. O(n^2 x rows) |
| `convert_rec.kara` | recursion: the first row takes the first copy of every number, and the rows of the copies left over follow it by recursion. Depth: the number of rows |
| `convert_iter.kara` | iterators: each number's copy index found with `enumerate`, `filter` and `count` over the numbers before it, and row r gathered with `filter` and `map` from the numbers with copy index r. O(n^2) |
| `convert_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `Vec<Vec<i32>>` out, `use std::collections::HashMap`, a `HashMap<i32, usize>` of copies with `entry().or_insert(0)`, `vec![]` for a new row and `for &x in &nums`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Any right answer is accepted, so the harness prints each row sorted,
and checks every answer itself: no number twice in a row, every number
used as often as it appears, and no more rows than the most copies of
any number. All six arms put the same numbers in each row (row r holds
the numbers with more than r copies), so they print the same rows. Every
arm prints the same 8 lines: LeetCode's two examples and four more (one
number, one number many times, each number twice, and the counts 1 to
5), each with its rows and whether they are right, then 2000 random
arrays of 1 to 12 numbers from 1 to their length and 3 of 200, as the
total number of rows, how many answers were not right, and a checksum
of the sorted rows. `convert.py` mirrors the ★ arm and its output is
byte-identical.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `use std::collections::HashMap;`, `Vec<i32>`,
`Vec<Vec<i32>>` and `HashMap<i32, usize>`, `HashMap::new()`,
`vec![]`, `for &x in &nums`, `struct Solution;`, a `Solution::` call
and a `|&x|` closure. `check` reports 11 errors and `karac fix`
carries the arm in one call, reporting 22 edits. The `use` goes and
`HashMap` becomes `Map`, which is in Kāra's prelude; the generic
brackets take Kāra's spelling and `usize` becomes `i64`; the `vec![]`s
become `Vec.new()`; `&nums` becomes a `ref` borrow; the `&` leaves
the patterns; the struct gets its braces and the `::` paths become
`.`. The `entry().or_insert(0)` and the `*c` reads and writes stand,
and only the map's lookups are used, never its order. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the fewest rows into which the numbers can be put, no row
holding a number twice, found by trying every row for every number with
one row, then two, and so on. It checks 400 random arrays of 1 to 7
numbers from 1 to their length, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer uses every number as often as it appears, holds no number twice in a row, and has as many rows as the literal search finds |
| P2 | the numbers in reverse order: as many rows |
| P3 | the numbers written twice: twice the rows |
| P4 | every number v written n + 1 - v: no row holds a number twice |
| P5 | one more number, larger than any: n + 1 numbers in all the rows |
| P6 | each arm's rows, each sorted and then sorted, agree with at least three of the other five |

P2 to P5 were first each "a right answer with as many rows" (twice as
many for P3), the whole of P1's check on another array. They killed
every edit they met, but in the same few ways: of the first
twenty-three edits below, fourteen failed every property, each 299 or
400 times. Each now checks one part of a
right answer, the number of rows, no number twice, or every number
there, so a slip in one part fails apart from a slip in another.

The differential prints `400 arrays, 791 rows: checksum 311557658,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal row counts were checked against
the most copies of any number, counted in Python. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a new row for every number | P1 297, P6 297 |
| M3 | ★: every number in the first row | P1 299, P4 299, P6 299 |
| M4 | ★: two copies to a row | P1 299, P3 171, P4 299, P6 299 |
| M7 | counts: numbers never seen put in the first row | P1 299, P5 299, P6 299 |
| M8 | counts: the largest value left out | P1 295, P5 400, P6 295 |
| M11 | counts: one row too many | P1 400, P3 400, P6 400 |
| M12 | naive: only the row's last number searched | P1 182, P3 255, P4 182, P6 182 |
| M13 | naive: the last number left out | P1 279, P3 279, P5 216, P6 279 |
| M16 | naive: two rows at most | P1 81, P3 299, P5 81, P6 81 |
| M18 | rec: the second row dropped | P1 299, P3 400, P5 299, P6 299 |
| M20 | rec: each number put in twice | P1 400, P4 400, P5 400, P6 400 |
| M21 | rec: every row written twice | P1 400, P5 400, P6 400 |
| M23 | iter: one row too few | P1 400, P3 400, P5 400, P6 400 |
| M24 | iter: a row taking every copy up to it | P1 299, P4 299, P5 299, P6 299 |
| M26 | iter: the numbers unlike it counted | P1 324, P2 165, P3 322, P4 210, P6 324 |
| M27 | solution: the copies never counted | P1 299, P3 400, P4 299, P6 299 |
| M31 | solution: rows of one number dropped | P1 279, P5 216, P6 279 |

P1 and P6 kill all seventeen, P5 ten, P3 nine, P4 six and P2 one.

All thirty-one edits were killed, and none crashed or failed
differently under the two backends. Fourteen are not kept. Thirteen
fail with the same counts as a kept edit, because the same slip fails
alike in every arm: the copies never counted or never marked, or the
number searched for in the wrong place, so that every number lands in
the first row (M2, M14, M17, as M27); the first or last
row dropped, or one row too few (M6, M9, as M23); every number counted
once (M10, as M18); a row of one number dropped (M15, as M31); a last
lone number dropped (M19, as M13); one row too many (M22, as M11); the
first number never placed, every row written twice, or each row's first
number dropped (M25, M30, as M21); and each number put in twice (M28,
M29, as M20). The fourteenth, the ★ arm's first number left out (M5),
fails in a way of its own but would give the ★ arm a fourth.

## Verification

Every arm prints the same output as `convert.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output
for every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.31 to 0.61 s under every lane (compile included where there is one),
and the differential 0.61 to 0.96 s.

## Benchmarks

The bench builds 100000 numbers from 1 to 1000 once from its own
generator, then makes 100 passes, each setting 10 numbers the generator
picks to new ones and making the rows, and folds the number of rows,
each row's length and first number, and the pass into the checksum. It
uses the ★ arm's k-th copy in row k - 1 in all five languages, the rows
as growable arrays in each. Every implementation prints `100 passes
over 100000 numbers: checksum 734112188`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
