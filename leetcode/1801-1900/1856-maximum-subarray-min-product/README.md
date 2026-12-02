# 1856. Maximum Subarray Min-Product

The min-product of an array is its least value times its sum. For
example, the array `[3,2,5]` (least value 2) has a min-product of `2 *
(3+2+5) = 2 * 10 = 20`. Given an array of integers `nums`, return the
maximum min-product of any non-empty subarray of `nums`. Since the
answer may be large, return it modulo `10^9 + 7`. The maximum
min-product is to be maximized before the modulo is taken, and the tests
are generated so that the maximum min-product without the modulo fits in
a 64-bit signed integer. A subarray is a contiguous part of an array.

```
nums = [1,2,3,2]        ->  14
nums = [2,3,3,1,2]      ->  18
nums = [3,1,5,6,4,2]    ->  60
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^7`.

The arms are `fn max_sum_min_product(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_sum_min_product.kara` ★ | for each number, the nearest smaller number on each side, found by a stack walked once each way; everything strictly between those two is at least the number, so that span is the widest subarray it is the least of, and its sum comes from prefix sums. O(n) |
| `max_sum_min_product_pop.kara` | one pass with a stack of places holding rising numbers, and a 0 past the end; a place is popped when a number no larger comes, and its span then runs from just after the place below it on the stack to just before the newcomer. O(n) |
| `max_sum_min_product_merge.kara` | the numbers taken largest first, each joining the runs already taken on either side in a disjoint-set forest that carries each run's sum; every number in the run is at least the one just taken, so it is the run's least. O(n log n) |
| `max_sum_min_product_bounds.kara` | the numbers taken smallest first, each place taken kept in a `SortedSet`; every number not yet taken is at least the one being taken, so its span runs between the nearest taken places either side, found by `range`. O(n log n) |
| `max_sum_min_product_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm's two stacks over `usize` places, the sums in `i64`, the answer cast back to `i32`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`14 18
60`); six edges, one number, all equal, rising, falling, a valley
between two peaks, and one large number among ones (`49 64 36 36 162
10000`); the constraints' most, 92000 numbers of 10^7, whose min-product
of 9.2 * 10^18 is about the most a 64-bit signed integer holds, 10^5
random numbers up to 10^7, and 1 to 10^5 rising (`the most: 600000455
751958884 641823542`); and 3000 random cases of 1 to 12 numbers from 1
to 10 (`3000 random cases: checksum 654225068`).
`max_sum_min_product.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ arm was first written with `!stack.is_empty()`,
which `karac check` refuses (E0001), and `karac fix` turned both into
`not stack.is_empty()`. The pop arm was first written with
`stack.last().copied()`, which is refused (E0236), and `karac fix` made
it `.cloned()`. The merge and bounds arms and the harness check clean as
first written. The Rust solution takes 22 fixes by `karac fix`'s count,
and its diff is: `struct Solution {}` added; `vec![0i64; n + 1]`,
`vec![0usize; n]` and `vec![n; n]` to `Vec.filled(n + 1, 0)`,
`Vec.filled(n, 0)` and `Vec.filled(n, n)`; `Vec<usize>` to `Vec[i64]`;
`while let Some(&top) = stack.last()` to `while let Some(top) =
stack.last().cloned()`; `Some(&top)` in the two matches to `Some(top)`;
the `as i64` casts on numbers already `i64` dropped; and in the harness,
a `.clone()` and an `as i64` dropped. The solution takes `i32`s and
gives an `i32`, so its harness narrows each list and widens each answer.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every subarray, its least number times its sum, the largest
of those, then the modulo. It runs 2000 random cases of 1 to 12 numbers
from 1 to 10, with one more number from 1 to 10 for P5; every
min-product stays far below the modulus. Each arm meets six properties
on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the list reversed gives the same answer |
| P3 | every number doubled gives four times the answer |
| P4 | the answer is at least the largest number squared, and at least the least number times the whole sum |
| P5 | one more number on the end never gives less |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 313403181, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The ★ arm's
first edit was first to read each span's sum from `prefix[left[i]]`,
which for a number with nothing smaller on its left reads `prefix[-1]`
and stops on an index out of bounds, so it now spans such a number from
place 1. The pop arm's first edit was first to pop a place only when a
smaller number comes, not an equal one; the earlier of two equal numbers
is then popped later, by a smaller one, with a span that covers both, so
it survived as an equivalent, and it now ends each span one place short.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a number with nothing smaller on its left spanned from place 1, not 0 | P1 890, P2 1153, P4 619, P6 3560 |
| M2 | ★: the right bound found at the nearest larger number, not smaller | P1 1689, P2 1736, P4 74, P6 6756 |
| M3 | pop: each span ended one place short | P1 2000, P2 1540, P4 1321, P6 2000 |
| M4 | pop: each span taken from the place below on the stack, not after it | P1 1362, P2 1621, P6 1362 |
| M5 | merge: the numbers taken smallest first | P1 1811, P6 1811 |
| M6 | merge: a joined run's sum not carried over | P1 1427, P4 597, P6 1427 |
| M7 | bounds: the numbers taken largest first | P1 1811, P6 1811 |
| M8 | bounds: no place ever kept, so every span is the whole list | P1 1811, P6 1811 |
| M9 | solution: each left bound one place too far left | P1 1362, P2 1621, P6 1362 |
| M10 | solution: the prefix sums kept as single numbers | P1 1716, P2 1643, P4 1575, P5 30, P6 1716 |

## Benchmarks

The bench builds 20 lists of 10^5 random numbers up to 10^7 once and
makes 100 calls of the ★ arm, each call's list drawn from the checksum
so far. Each call is handed the list itself, not a copy. It checks clean
as first written. Every implementation prints `100 calls: checksum
764163230`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.31 s against Rust's 0.29 s (0.31 s with overflow checks
on), C's 0.32 s and Go's 0.38 s; Python takes 6.9 s.
