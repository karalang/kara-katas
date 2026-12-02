# 1863. Sum of All Subset XOR Totals

The XOR total of an array is the bitwise XOR of all its elements, or `0`
if the array is empty. For example, the XOR total of `[2,5,6]` is `2 XOR
5 XOR 6 = 1`. Given an array `nums`, return the sum of all XOR totals
for every subset of `nums`. Subsets with the same elements are counted
multiple times. An array `a` is a subset of an array `b` if `a` can be
obtained from `b` by deleting some (possibly zero) elements of `b`.

```
nums = [1,3]            ->  6
nums = [5,1,6]          ->  28
nums = [3,4,5,6,7,8]    ->  480
```

**Constraints:** `1 <= nums.length <= 12`, `1 <= nums[i] <= 20`.

The arms are `fn subset_xor_sum(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `subset_xor_sum.kara` ★ | a bit set in any number is set in the XOR of exactly half of the 2^n subsets, so the sum is every bit that appears, the OR of the numbers, times 2^(n - 1). O(n) |
| `subset_xor_sum_masks.kara` | every subset as the bits of a mask from 0 to 2^n - 1, its XOR taken number by number. O(n 2^n) |
| `subset_xor_sum_choose.kara` | each number either left out or taken in, by recursion, the XOR so far carried down and summed at the leaves. O(2^n) |
| `subset_xor_sum_ways.kara` | how many subsets of the numbers so far XOR to each value below 32, updated number by number, then each value times its count. O(32 n) |
| `subset_xor_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (the recursion, as a `fn dfs` nested in the method), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`6 28
480`); five edges, one number at the least and at the most, two equal
numbers, numbers whose XOR is 0, and powers of two (`1 20 14 12 496`);
the constraints' most, twelve 20s, twelve numbers covering every bit
below 32, and 1 to 12 (`the most: 40960 63488 30720`); and 3000 random
cases of 1 to 12 numbers from 1 to 20 (`3000 random cases: checksum
761969855`). `subset_xor_sum.py` mirrors the ★ arm, and its output is
byte-identical; a brute sum over `itertools.combinations` in Python
agrees with it on 3000 more random lists. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 14 fixes by `karac fix`'s count, and its diff
is: the nested `fn dfs` hoisted out of the method to the top level, as
Kāra has no nested functions; `struct Solution {}` added; `Vec<i32>` to
`Vec[i32]`; `&Vec<i32>` to `ref Vec[i32]` and `&nums` to `nums`; `usize`
to `i64`, as Kāra indexes with `i64`; and in the harness, `Vec<i32>` to
`Vec[i32]`, `Solution::` to `Solution.` and an `as i64` dropped. The
solution takes `i32`s and gives an `i32`, so its harness narrows the
list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every subset built as its own list, the copies of an equal
number counted apart, each folded by XOR from 0 and the totals summed.
It runs 2000 random cases of 1 to 12 numbers from 1 to 20. Each arm
meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the numbers in reverse order give the same sum |
| P3 | the last number left out gives at most half the sum |
| P4 | at least the largest number alone, and a multiple of 2^(n - 1) |
| P5 | a copy of the first number more doubles the sum, on lists of fewer than 12 numbers, so the copy stays within the constraints |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 427638268, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Each is the
first edit tried but M3: the first edit tried there took each mask's
clear bits for its set ones, which sums every subset's complement and so
gives the same total, an equivalent mutant.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the numbers XORed together, not ORed | P1 1685, P3 862, P4 117, P5 1841, P6 6740 |
| M2 | ★: the OR shifted by `n`, not `n - 1` | P1 2000, P6 8000 |
| M3 | masks: each subset's numbers ORed, not XORed | P1 1768, P4 1481, P5 1841, P6 1768 |
| M4 | masks: the masks run from 1 to below 2^(n - 1), so the last number is never taken | P1 2000, P2 561, P4 1869, P5 533, P6 2000 |
| M5 | choose: a taken number ORed into the total so far | P1 1768, P4 1481, P5 1841, P6 1768 |
| M6 | choose: the recursion stopped at the last number, which is never taken | P1 2000, P2 561, P4 1869, P5 533, P6 2000 |
| M7 | ways: each count moved by OR, not XOR | P1 1768, P4 1481, P5 1841, P6 1768 |
| M8 | ways: the empty subset counted as XORing to 1 | P1 163, P3 51, P6 163 |
| M9 | solution: the branch that leaves a number out XORs in 1 | P1 313, P3 43, P5 150, P6 313 |
| M10 | solution: the recursion started at the second number | P1 2000, P2 561, P4 1866, P5 525, P6 2000 |

## Benchmarks

The bench builds 1000 random lists of 1 to 12 numbers from 1 to 20 once
and makes 2 * 10^7 calls of the ★ arm, each call's list drawn from the
checksum so far. Each call is handed the list itself, not a copy. It
checks clean as first written. Every implementation prints `20000000
calls: checksum 855427070`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.57 s, level within noise with C's 0.57 s, Go's 0.55 s and
Rust's 0.60 s (0.58 s with overflow checks on); Python takes 9.1 s.
