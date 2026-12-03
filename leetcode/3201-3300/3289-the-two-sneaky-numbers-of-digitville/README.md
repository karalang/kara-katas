# 3289. The Two Sneaky Numbers of Digitville

In the town of Digitville, there was a list of numbers called `nums`
containing integers from `0` to `n - 1`. Each number was supposed to
appear exactly once in the list, however, two mischievous numbers
sneaked in an additional time, making the list longer than usual. As
the town detective, your task is to find these two sneaky numbers.
Return an array of size two containing the two numbers (in any order).

```
nums = [0,1,1,0]                  ->  [0,1]
nums = [0,3,2,1,3,2]              ->  [2,3]
nums = [7,1,5,4,3,4,6,0,9,5,8,2]  ->  [4,5]
```

**Constraints:** `2 <= n <= 100`, `nums.length == n + 2`, `0 <=
nums[i] < n`, the input contains exactly two repeated elements.

## Approaches

Every value from 0 to n - 1 is there once, so what sets the two apart
is anything that counts, cancels or sums the values.

| file | mechanism |
|---|---|
| `sneaky.kara` ★ | a count per value in one pass, and the values counted twice. O(n) |
| `sneaky_xor.kara` | every number xored with 0 to n - 1 leaves a ^ b; its lowest set bit splits both lists into two halves that xor to a and to b. O(n) |
| `sneaky_sort.kara` | a sorted copy, and each value equal to the one before it, by `windows(2)`. O(n log n) |
| `sneaky_sum.kara` | the sum and the sum of squares, less those of 0 to n - 1, give a + b and a^2 + b^2, so (a - b)^2, whose integer square root splits them. O(n) |
| `sneaky_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashSet` of values seen, every `insert` that returns false pushed to the answer; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The harness sorts each answer, since either order is allowed. Every arm
prints the same 3 lines: LeetCode's three examples and one more (n = 2,
the smallest), on one line; n = 100, the constraints' most, once with
the two largest values repeated and twice at random, on one line; then
3000 random arrays with n from 2 to 100, folded into a sum and a
checksum. `sneaky.py` mirrors the ★ arm, and its output is
byte-identical.

```
[[0, 1], [2, 3], [4, 5], [0, 1]]
[[98, 99], [69, 97], [35, 97]]
3000 random arrays: value sum 151351, checksum 452909187
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every value from 0 to n - 1 counted with `filter` over
the whole array, and those that appear twice. It draws 2000 random
arrays with n from 2 to 12, so that the two repeats are often
neighbours or at the ends of the range, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | two values, different, each from 0 to n - 1 |
| P3 | the array reversed: the same answer |
| P4 | every value v turned to n - 1 - v: the answer turned the same way |
| P5 | one copy of each answer taken out: 0 to n - 1 once each is left |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, value sum 11747: checksum 578999388, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, with `list.count`, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every value seen at all reported | P1 1820, P2 1820, P5 1820, P6 1820 |
| M2 | ★: the value 0 never reported | P1 780, P2 780, P4 1222, P5 780, P6 780 |
| M3 | xor: the split bit taken as the xor less its lowest bit | P1 651, P2 180, P4 1022, P5 651, P6 651 |
| M4 | xor: the second value recovered with the split bit | P1 991, P4 1269, P5 991, P6 991 |
| M5 | sort: windows of three, the last pair never compared | P1 790, P2 790, P4 1222, P5 790, P6 790 |
| M6 | sort: the copy reversed, not sorted | P1 1790, P2 1790, P5 1790, P6 1790 |
| M7 | sum: the square root one short on a perfect square | P1 2000, P2 782, P4 2000, P5 2000, P6 2000 |
| M8 | sum: the sum of 0 to n taken off, not 0 to n - 1 | P1 2000, P2 2000, P4 2000, P5 2000, P6 2000 |
| M9 | solution: the first sighting reported, not the second | P1 1820, P2 1820, P5 1820, P6 1820 |
| M10 | solution: the first number never looked at | P1 1020, P2 1020, P3 1336, P5 1020, P6 1020 |

## Benchmarks

The bench runs the ★ arm on 150000 arrays with n = 100, the
constraints' most, all drawn before any is answered, in all five
languages. Every implementation prints `150000 arrays of 102 values:
value sum 14812699, checksum 846661340`.

BENCHTAB

## Verification

All five arms print the same output as `sneaky.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

Two arms of my own checked clean as written: the count arm's
`(0..n).filter(..).collect()` and the xor arm's `both & -both` with the
free `min` and `max`. In the sort arm `sorted.windows(2).filter(..)` was
refused (E0236, iterator adaptors need an explicit `.into_iter()`) and
`karac fix` added the `.into_iter()`. In the sum arm Rust's
`nums.iter().sum::<i64>()`, written `sum::[i64]()`, was refused (E0001,
Kāra has no call-site type arguments: annotate the binding), and `karac
fix` dropped the turbofish from both sums, whose bindings were already
annotated `i64`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 19 fixes; a second run found nothing left. The `use
std::collections::HashSet;` line gave way to `struct Solution {}`;
`HashSet::new()` became `Set.new()` and `Vec::new()` `Vec.new()`; `for
&x in` lost its `&`; `!seen.insert(x)` became `not seen.insert(x)`; and
in the glue `&Vec<i64>` became `ref Vec[i64]`, both `|&v|` lost their
`&` and `Solution::` became `Solution.`. The result's `.iter().map(|v| v
as i64).collect()` back to `i64` passed as written.
