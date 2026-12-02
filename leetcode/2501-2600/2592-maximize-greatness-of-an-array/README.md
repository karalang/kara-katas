# 2592. Maximize Greatness of an Array

You are given a 0-indexed integer array `nums`. You are allowed to
permute `nums` into a new array `perm` of your choosing. The greatness
of `nums` is the number of indices `0 <= i < nums.length` for which
`perm[i] > nums[i]`. Return the maximum possible greatness you can
achieve after permuting `nums`.

```
nums = [1,3,5,2,1,3,1]  ->  4    (perm = [2,5,1,3,3,1,1])
nums = [1,2,3,4]        ->  3    (perm = [2,3,4,1])
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `greatness.kara` ★ | sort a copy, then two pointers over it: `j` walks the numbers to be beaten from the smallest, and every number greater than the one at `j` beats it and moves `j` on. O(n log n) |
| `greatness_count.kara` | counting: only the copies of the most frequent value get in each other's way. Shift the sorted numbers along by that count and every place but those f faces a smaller number, so the answer is n minus the largest count in a `Map`. O(n) |
| `greatness_naive.kara` | the matching by hand: for each number, smallest first, every unused number scanned for the smallest one greater than it, which is then marked used in a `Vec[bool]`. O(n^2) |
| `greatness_rec.kara` | the two pointers as recursion over the sorted numbers: a win moves both the candidate and the number to beat on and counts one, a loss moves only the candidate. n deep |
| `greatness_iter.kara` | iterators: the sorted numbers `fold`ed with the count beaten so far, which is also the position of the next number to beat, the closure reading the same sorted array it walks |
| `greatness_solution.kara` | LeetCode's Rust template: `mut nums: Vec<i32>` sorted with `sort_unstable`, and the two pointers with a `usize` index over `&nums`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and four
more (a lone number, three equal ones, two pairs, the two ends of the
range), then 2000 numbers `i % 50` (40 copies of each of 50 values),
then 2000 random arrays of 1 to 12 values below 6 and 20 of 1 to 300
values below 50, each as a total of the answers and a checksum.
`greatness.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that tries every ordering, on
2000 random arrays of 1 to 7 values below 6, and the two agreed on all
of them.

## Check and fix

`check` found nothing on any of the five Kāra arms as first written,
and `karac fix --dry-run` had nothing to apply.

The template wrote `mut nums: Vec<i32>`, `sort_unstable`, `for &x in
&nums`, `struct Solution;` and a `Solution::` call with an `as i64` on
its result. `check` reports 6 errors and `karac fix` carries the arm in
one call, reporting 10 edits: the `mut` parameter becomes `nums: own
Vec[i32]` with a `let mut nums = nums;` rebinding; the generic brackets
take Kāra's spelling; `sort_unstable` becomes `sort`; the `&x` pattern
loses its `&` and `&nums` becomes `ref nums`; the struct gets its
braces; the `::` path becomes `.`; and the adapter's `as i64` goes. The
`j: usize` index and the closing `j as i32` stand. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every ordering of the numbers made, one after another by the
next-permutation step from the sorted order, each laid against the
original to count the places where it is greater, and the largest count
kept. It checks 400 random arrays of 1 to 6 numbers below 5, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | every number doubled: the same answer |
| P4 | the array written twice over: twice the answer |
| P5 | a number larger than all the others put on: one more |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 721: checksum 152251053,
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
| M2 | ★: the last number always counted as a win | P1 134, P4 134, P5 134, P6 134 |
| M3 | ★: the largest number never used | P1 266, P4 266, P5 134, P6 266 |
| M5 | ★: greater by more than 1 needed | P1 238, P3 238, P5 134, P6 238 |
| M8 | count: the least frequent value taken | P1 209, P5 31, P6 209 |
| M10 | count: every value counted once | P1 230, P4 400, P6 230 |
| M11 | count: the distinct values less one | P1 72, P4 328, P6 72 |
| M13 | naive: the largest greater number picked | P1 160, P5 188, P6 160 |
| M14 | naive: a picked number never marked used | P1 118, P5 122, P6 118 |
| M15 | naive: a number already used never beaten itself | P1 158, P5 147, P6 158 |
| M17 | rec: the beaten number not moved on | P1 128, P6 128 |
| M18 | rec: a loss moving both on | P1 328, P5 400, P6 328 |
| M21 | rec: a loss after the first ending the walk | P1 166, P4 227, P5 230, P6 166 |
| M22 | iter: an equal number counted as greater | P1 400, P6 400 |
| M24 | iter: the numbers unsorted | P1 242, P2 252, P4 177, P6 242 |
| M25 | iter: a loss resetting the count | P1 113, P4 128, P6 113 |
| M27 | solution: the largest value never a winner | P1 328, P5 130, P6 328 |
| M29 | solution: one more counted | P1 400, P4 400, P6 400 |

P1 and P6 kill all seventeen, P5 ten, P4 eight, and P2 and P3 one
each. P2 and P3 see only edits that read the input order or the size of
a difference, since every arm sorts first and compares by `>`: the
iter arm's numbers left unsorted (M24) and the ★ arm's greater by more
than 1 (M5).

Seven first edits were replaced. The naive arm's numbers left unsorted
survived all 400 arrays, since picking the smallest free number greater
than each number gives the most wins in any order, so it is taken for
an equivalent mutant and gave way to M15, a number already used never
beaten itself. The rest killed but failed exactly as other edits did,
since leaving out the sort or counting an equal number as greater fails
alike in every arm, and were replaced to reach seventeen distinct: the
★ arm's numbers left unsorted (now M1, the next number to beat jumped
to the winner) and an equal number counted as greater (now M2, the
last number always counted as a win); the rec arm's numbers left
unsorted, whose first replacement, each win counted twice, failed as
M18 in turn (now M21, a loss after the first ending the walk); and the
template's numbers left unsorted (now M27, the largest value never a
winner) and an equal number counted as greater (now M28, equal numbers
dropped by `dedup` before the matching). None of the edits crashed or
failed differently under the two backends.

Fourteen are not kept, and none survives. All fourteen fail with the
same counts as a kept edit: the ★ arm's next number to beat jumped to
the winner (M1, as M14); the numbers sorted from largest in the ★ arm
and the template (M4, M31, as M18); one more counted, or a new value
counted twice, or one more than n minus the count, in the ★, count and
rec arms (M6, M7, M9, M20, as M29); an equal number counted as greater
in the naive and rec arms (M12, M19, as M22); the naive arm's largest
number never picked (M16, as M3); the iter arm's candidates walked from
largest (M23, as M13); the iter arm's number to beat taken at half the
count (M26, as M17); the template's equal numbers dropped (M28, as
M11, which counts the distinct values); and the template's greater by
more than 1 (M30, as M5).

## Verification

Every arm prints the same output as `greatness.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.3 s, the naive arm 1.4 s, and the
differential 0.5 s; under `karac __mir-llvm-asan` (compile included)
the arms take 0.4 to 0.6 s and the differential 0.7 s.

## Benchmarks

The bench builds 4 arrays of 100000 values below 1000 once from its own
generator, so equal numbers are common, then makes 30 passes. Each pass
sets one value of every array (picked by the generator) to a new one,
then asks every array, starting at an offset the checksum so far picks,
and folds each answer plus the pass into the checksum. Every ask sorts a
fresh copy, so the bench measures the sort. The bench uses the ★ arm in
all five languages: Rust's `sort`, C's `qsort`, Go's `sort.Slice`, and
Python's `sorted`. Every implementation prints `30 passes over 4 arrays
of 100000 values: checksum 787671827`, under both a `KARAC_AUTO_PAR=0`
build and a default one.

BENCHTAB
