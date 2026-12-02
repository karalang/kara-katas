# 3153. Sum of Digit Differences of All Pairs

You are given an array `nums` of positive integers that all have the
same number of digits. The digit difference between two integers is
the count of different digits in the same position in the two
integers. Return the sum of the digit differences between all pairs of
integers in `nums`.

```
nums = [13, 23, 12]      ->  4
nums = [10, 10, 10, 10]  ->  0
```

**Constraints:** `2 <= nums.length <= 10^5`, `1 <= nums[i] < 10^9`,
and all integers in `nums` have the same number of digits.

## Approaches

Every position is counted on its own: two values differ there unless
they share the digit, so a tally of the ten digits at a position is all
it takes, and nothing is ever compared pair by pair.

| file | mechanism |
|---|---|
| `digits.kara` ★ | the values taken in turn, each differing from every earlier value but those with its digit at a position, read from a running count of each digit seen at each position. O(n d) |
| `digits_columns.kara` | each position counted whole first, then `count[d] (n - count[d])` summed over its digits, every pair met from both ends and the total halved; the values divided down by 10 in place. O(n d) |
| `digits_strings.kara` | every value written out as characters and each column tallied in a `Map`; the pairs within one character's tally agree, the rest differ. O(n d) |
| `digits_sorted.kara` | each position's digits gathered and sorted, so a shared digit is a run, and the j-th digit of the sorted column differs from all j before it but its own run. O(n d log n) |
| `digits_solution.kara` | a Rust solution as LeetCode's Rust users write it: the digit count from the first value's string, `nums` rebound mutable and cut down a digit a pass through `iter_mut`, and the products of each count with the rest halved at the end; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three
arrays of 100000 values, the constraints' most, of 9, 5 and 2 digits,
the first over every digit and the others over the first 3; then 3000
random arrays of 2 to 10 values of 1 to 4 digits, folded into a
checksum. `digits.py` mirrors the ★ arm, and its output is
byte-identical.

```
4 0
40444080188 16666565329 6666649429
3000 random arrays: checksum 669084517
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of values written out, the two strings
compared character by character, and the positions that differ
counted. It draws 2000 random arrays of 2 to 8 values of 1 to 4 digits,
each digit drawn from the first 1 to 10, all before any arm answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | the array reversed: the same sum |
| P3 | a 1 written in front of every value: the same sum |
| P4 | the array written twice: four times the sum |
| P5 | between 0 and the digits times the pairs |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, difference sum 44531: checksum
181052090, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, every pair's strings
zipped and compared, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every earlier value counted as differing, whatever its digit | P1 1751, P3 2000, P4 2000, P6 1751 |
| M2 | ★: the leading digit left out | P1 1749, P3 1749, P6 1749 |
| M3 | columns: the leading digit left out | P1 1749, P3 1749, P6 1749 |
| M4 | columns: each value counted against all n, its own digit too | P1 2000, P3 2000, P4 398, P5 2000, P6 2000 |
| M5 | strings: only half the agreeing pairs taken off | P1 1751, P3 2000, P4 1774, P6 1751 |
| M6 | strings: a value counted as agreeing with itself | P1 1751, P3 2000, P4 1764, P5 218, P6 1751 |
| M7 | sorted: a new run started one place early | P1 1795, P4 1795, P6 1795 |
| M8 | sorted: the column left unsorted | P1 1261, P4 1795, P6 1261 |
| M9 | solution: the doubled count not halved | P1 1795, P5 1652, P6 1795 |
| M10 | solution: one position fewer than the digits | P1 1749, P3 1749, P6 1749 |

## Benchmarks

The bench runs the ★ arm on six arrays of 100000 values, the
constraints' most, of 9 down to 4 digits over every digit, all drawn
before any is answered, each answered 5 rounds over, in all five
languages. Every implementation prints `6 arrays of 100000 values, 5
rounds: checksum 863696419`.

BENCHTAB

## Verification

All five arms print the same output as `digits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 7 fixes; a second run found nothing left. `struct
Solution {}` was added; the `nums: Vec<i32>` parameter became `nums:
own Vec[i32]`; `vec![0; 10]` became `Vec.filled(10, 0)`; `(v * (n -
v)) as i64` lost its cast and parentheses (the counts are `i64`, as the
length is); and in the glue `Solution::` became `Solution.`. The `let
mut nums = nums;` rebinding, the `iter_mut` loop with its `*x /= 10`,
and the `as usize` index were kept as written. The rebinding of an
owned parameter is the shape of a held miscompile under `karac build`
at `-O2`; here the built binary prints the same output as the others.
