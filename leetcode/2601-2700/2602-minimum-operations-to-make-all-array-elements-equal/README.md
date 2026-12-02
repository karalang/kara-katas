# 2602. Minimum Operations to Make All Array Elements Equal

You are given an array `nums` of positive integers and an array
`queries` of size `m`. For the `i`th query, you want to make all of the
elements of `nums` equal to `queries[i]`, with operations that increase
or decrease an element by 1. Return an array `answer` of size `m` where
`answer[i]` is the minimum number of operations for `queries[i]`. After
each query the array is reset to its original state.

```
nums = [3,1,6,8], queries = [1,5]  ->  [14,10]
nums = [2,9,6,3], queries = [10]   ->  [20]
```

**Constraints:** `1 <= nums.length, queries.length <= 10^5`;
`1 <= nums[i], queries[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `equal.kara` ★ | moving every number to q costs the sum of `|x - q|`. With the numbers sorted and their prefix sums kept, the k numbers below q (found with `partition_point`) cost k q less their sum, and the rest cost their sum less (n - k) q. O((n + m) log n) |
| `equal_sweep.kara` | the queries visited in rising order (their indices sorted by `sort_by_key`), with one pointer walking the sorted numbers and a running sum of the numbers passed, so no search is needed. O(n log n + m log m) |
| `equal_naive.kara` | for every query, every number's distance to it added up. O(n m) |
| `equal_rec.kara` | the count of sorted numbers below q found by a recursive binary search that halves the range holding the boundary, then the prefix sums as in the ★ arm. log n deep per query |
| `equal_iter.kara` | iterators: the prefix sums by `scan` after a `once(0)`, and each query `map`ped to its cost through `partition_point`, all `collect`ed |
| `equal_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `Vec<i64>` out, `sort_unstable`, `i64` prefix sums with `as i64` casts, and `partition_point`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one number, queries below, above and equal to three equal
numbers, queries on and between the numbers, and the largest numbers),
then 300 random cases of 1 to 10 numbers up to 20 with 1 to 10 queries
up to 25, and 3 of 2000 numbers up to 10^9 with 2000 queries, each as a
total of the answers and a checksum. `equal.py` mirrors the ★ arm and
its output is byte-identical. The mirror was checked against a brute
force that moves every number to each query one step at a time, on 3000
random cases of 1 to 8 numbers up to 30 with 1 to 6 queries up to 35,
and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms as first written, and `karac
fix` finds nothing on them.

The template wrote `Vec<i32>` and `Vec<i64>`, `sort_unstable`,
`vec![0i64; n + 1]`, `as i64` casts, `|&q|` and `|&x|` closure
patterns, `struct Solution;` and a `Solution::` call. `check` reports 9
errors and `karac fix` carries the arm in one call, reporting 20 edits.
The generic brackets take Kāra's spelling, and since the method writes
`let mut nums = nums;` and sorts it, the parameter becomes `nums: own
Vec[i32]`. `sort_unstable` becomes `sort`, the `vec!` becomes
`Vec.filled(n + 1, 0)`, the `&` leaves the closure patterns, and the
`as i64` widenings go, since Kāra widens `i32` and the lengths on its
own. The struct gets its braces and the `::` path becomes `.`. The
`let q = q as i64;` line stands. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each query, every number moved toward it one step of 1
at a time, each step counted. It checks 400 random cases of 1 to 6
numbers up to 12 with 1 to 4 queries up to 15, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answers |
| P3 | every number and query 5 larger: the same answers |
| P4 | each query put in among the numbers: the same answer for it |
| P5 | every number and query doubled: every answer doubled |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 16803: checksum 625663748,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: one number too few above q | P1 400, P3 400, P6 400 |
| M4 | ★: each prefix only its last number | P1 326, P3 321, P4 400, P6 326 |
| M6 | ★: the larger side only | P1 196, P6 196 |
| M8 | sweep: the queries taken in their own order | P1 147, P4 147, P6 147 |
| M9 | sweep: each number below one too large | P1 353, P5 353, P6 353 |
| M10 | sweep: the smallest number left out of the total | P1 400, P3 400, P4 126, P6 400 |
| M13 | naive: only the last distance kept | P1 325, P2 296, P4 395, P6 325 |
| M14 | naive: each cost starting at 1 | P1 400, P5 400, P6 400 |
| M15 | naive: the first number skipped | P1 390, P2 296, P6 390 |
| M17 | rec: the search ending before the last number | P1 246, P4 246, P6 246 |
| M20 | rec: each prefix one too large per number | P1 386, P4 400, P5 386, P6 386 |
| M21 | rec: the numbers left unsorted | P1 160, P2 189, P4 30, P6 160 |
| M22 | iter: the prefix sums starting at 1 | P1 169, P5 169, P6 169 |
| M23 | iter: each prefix sum one number behind | P1 395, P3 400, P4 246, P6 395 |
| M25 | iter: every number counted above for q | P1 353, P3 353, P6 353 |
| M27 | solution: the numbers left unsorted | P1 161, P2 194, P4 41, P6 161 |
| M31 | solution: every query passed one larger | P1 388, P4 400, P5 388, P6 388 |

P1 and P6 kill all seventeen, P4 ten, P3 and P5 five each, and P2 four.
P2 sees only the edits whose answer depends on where a number sits:
the numbers left unsorted (M21, M27) and the naive arm's first number
skipped and last distance kept (M15, M13).

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and none
survives. Seven fail with the same counts as a kept edit, because the
same slip fails alike in every arm: the numbers left unsorted in the ★
and iter arms (M5, M26, as M27); the numbers below counted in the sum
above in the sweep, rec and template arms (M11, M19, M30, as M25); the
last number always counted above in the iter arm (M24, as M17); and
each prefix one too small in the template (M29, as M20). Six fail alike
in two groups that no kept edit matches, and each would have taken a
place from an arm's own edits: numbers one below q counted above it in
the ★, sweep and rec arms (M1, M7, M18), and the cost below q turned
round or signed in the ★, naive and template arms (M2, M12, M28). One
fails alone and is left out only for the three-per-arm limit: the naive
arm's squared distances (M16).

## Verification

Every arm prints the same output as `equal.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.3 to 0.6 s under every lane (compile included where there is one),
except the naive arm, which walks 2000 by 2000 pairs three times and
takes 9.9 s under `karac __mir-run` and 1.5 s under `karac
__mir-llvm-asan`; the differential takes 0.6 to 0.7 s.

## Benchmarks

The bench builds 100000 numbers up to 10^9 once from its own generator,
then makes 200 passes, each setting 10 numbers the generator picks to
new ones and asking 1000 new queries, and folds every answer plus the
pass into the checksum. It uses the ★ arm's sort, prefix sums and
binary search in all five languages: `sort` and `partition_point` in
Kāra and Rust, `qsort` and a hand-written search in C, `sort.Slice` and
`sort.Search` in Go, and `sorted` and `bisect_left` in Python. Every
implementation prints `200 passes over 100000 numbers, 1000 queries
each: checksum 455979248`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
