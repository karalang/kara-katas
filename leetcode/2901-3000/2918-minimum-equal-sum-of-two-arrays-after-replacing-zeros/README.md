# 2918. Minimum Equal Sum of Two Arrays After Replacing Zeros

You are given two arrays `nums1` and `nums2` consisting of positive
integers.

You have to replace **all** the `0`'s in both arrays with **strictly**
positive integers such that the sum of elements of both arrays becomes
**equal**.

Return *the **minimum** equal sum you can obtain, or* `-1` *if it is
impossible*.

```
nums1 = [3, 2, 0, 1, 0], nums2 = [6, 5, 0]  ->  12
nums1 = [2, 0, 2, 0],    nums2 = [1, 4]     ->  -1
```

**Constraints:** `1 <= nums1.length, nums2.length <= 10^5`;
`0 <= nums1[i], nums2[i] <= 10^6`.

## Approaches

Each zero must become at least 1, so an array's smallest sum is its sum
plus its zeros, and an array with a zero can reach any sum above that
by growing one replacement. The answer is the larger smallest sum,
unless the other array is below it with no zero to grow by.

| file | mechanism |
|---|---|
| `sum.kara` ★ | one loop per array for its smallest sum and its zeros, then the two conditions for -1 and the larger sum. O(n + m) |
| `sum_iter.kara` | with iterators: the smallest sum as `map(\|x\| x.max(1)).sum()` and whether it can grow as `any(\|x\| x == 0)`. O(n + m) |
| `sum_fold.kara` | each array folded once into a `Side` struct of its smallest sum and zero count, and a helper asking whether a side reaches the target. O(n + m) |
| `sum_order.kara` | by cases on the `Ordering` from `cmp` of the two smallest sums: equal is the answer at once, otherwise only the smaller side's zeros matter. O(n + m) |
| `sum_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i32` arrays summed with `sum::<i64>()`, the zeros counted with `filter(\|&&x\| x == 0)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
numbers of 10^6 against 10^5 zeros, LeetCode's most; then the count of
-1 answers and a checksum of 20000 random pairs of 1 to 100 numbers up
to a bound of 3, 50 or 10^6, each a zero with a chance of 1 in 2, 1 in
5 or none. `sum.py` mirrors the ★ arm and its output is
byte-identical.

```
12 -1
100000000000
20000 random pairs: 5892 with no equal sum, checksum 984966883
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every equal sum from 1 to 80 tried in turn, each array
asked whether some replacement of its zeros by positive numbers, tried
one value at a time, gives it that sum, and the first sum both reach
taken, -1 when none up to 80 is. It draws 1800 random pairs of 1 to 6
numbers up to 6, each a zero with a chance from 1 in 2 to 1 in 5, all
before any arm answers. A sum here is at most 42, so 80 loses nothing.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the arrays swapped: the same answer |
| P3 | each array reversed: the same answer |
| P4 | a 1 appended to each: -1 stays -1, any other answer grows by 1 |
| P5 | a 0 appended to each: never -1, and an answer that was not -1 grows by 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 pairs, 617 with no equal sum: checksum
401969373, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same pairs gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a zero of the first array adds nothing to its sum | P1 391, P2 785, P5 479, P6 391 |
| M2 | ★: only the first array checked for being stuck | P1 319, P2 617, P6 319 |
| M3 | iter: the first array's zeros left at 0 | P1 391, P2 785, P5 479, P6 391 |
| M4 | iter: either side reaching is enough | P1 617, P6 617 |
| M5 | fold: a zero counted but its 1 not added | P1 821, P5 1239, P6 821 |
| M6 | fold: growing takes two zeros | P1 607, P5 617, P6 607 |
| M7 | order: equal sums need a zero on the first side | P1 33, P2 38, P6 33 |
| M8 | order: the larger side's zeros asked for | P1 373, P2 774, P6 373 |
| M9 | solution: the first array's zeros not added | P1 391, P2 785, P5 479, P6 391 |
| M10 | solution: the smaller sum returned | P1 1097, P6 1097 |

## Benchmarks

The bench draws 100 pairs of arrays of 10^5 numbers, LeetCode's most,
up to 10^6, each number a zero with a chance of 1 in 2, 1 in 50 or
none, all first, then answers each pair 10 times by the ★ arm in all
five languages. Every implementation prints `100 pairs of 100000, 10
rounds: 110 with no equal sum, checksum 288128177`.

BENCHTAB

## Verification

All five arms print the same output as `sum.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. A first harness
marked "no zeros" with a chance of 1 in 10^9, which the generator's
15-bit draws turn into 1 in 32768; at 10^5 numbers that left a few
zeros in every "no zero" array of the bench and almost no -1 answers.
Both harnesses now pass 0 for none.

LeetCode's Rust template took 23 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `sum::<i64>()` lost its turbofish; the `as i64` on a
`count()`, already `i64`, was dropped; `&&` and `||` became `and` and
`or`; the `|&&x|` and `|&x|` patterns lost their `&`s, and
`Solution::` took `.`.
