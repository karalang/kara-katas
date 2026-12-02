# 1913. Maximum Product Difference Between Two Pairs

The product difference between two pairs `(a, b)` and `(c, d)` is `(a *
b) - (c * d)`. Given an integer array `nums`, choose four distinct
indices `w`, `x`, `y` and `z` such that the product difference between
the pairs `(nums[w], nums[x])` and `(nums[y], nums[z])` is the largest
it can be, and return that product difference.

```
nums = [5,6,2,7,4]        ->  34    (6 * 7) - (2 * 4)
nums = [4,2,5,9,7,4,8]    ->  64    (9 * 8) - (2 * 4)
```

**Constraints:** `4 <= nums.length <= 10^4`, `1 <= nums[i] <= 10^4`.

The arms are `fn max_product_difference(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_product_difference.kara` ★ | the two largest and the two smallest numbers kept in one pass; the largest pair's product less the smallest pair's. O(n) |
| `max_product_difference_sort.kara` | the numbers sorted, the last two against the first two. O(n log n) |
| `max_product_difference_heap.kara` | a largest-first and a smallest-first `PriorityQueue` built over the numbers, each popped twice. O(n) |
| `max_product_difference_counting.kara` | the numbers counted by value, and the counts walked down from the top for the two largest and up from the bottom for the two smallest. O(n + max) |
| `max_product_difference_solution.kara` | a Rust solution as LeetCode's Rust users write it (`sort_unstable`, then the two ends), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`34 64`);
six edges, four equal numbers, the constraints' smallest and largest
pair, four rising, four falling, the largest number twice, and the
smallest three times (`0 99999999 10 10 78 44`); the constraints' most,
10^4 numbers at random up to 10^4, every one 10^4, rising from 1, and
falling to 1 (`the most: 99979997 0 99989998 99989998`); and 3000 random
cases of 4 to 12 numbers from 1 to 9 (`3000 random cases: 1175 whose
largest number comes twice or more, checksum 689194287`).
`max_product_difference.py` mirrors the ★ arm, and its output is
byte-identical; Python's check of every choice of four distinct places
agrees with it on 20,000 more random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 11 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `mut nums: Vec<i32>` to `nums: own
Vec[i32]` with `let mut nums = nums;` at the body's start, as a
parameter's mode is written in its type; `sort_unstable()` to `sort()`;
and in the harness, `Vec<i64>` to `Vec[i64]`, `|&x|` to `|x|`,
`Solution::` to `Solution.`, and the answer's `as i64` dropped, as an
`i32` widens to `i64` on its own. The solution takes `i32`s, so its
harness narrows the list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every choice of four distinct places, the first two a pair
and the last two the other, and the largest product difference kept. It
runs 2000 random cases of 4 to 8 numbers, every second from 1 to 4 and
the rest from 1 to 50. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the numbers in reverse order give the same answer |
| P3 | every number doubled makes the answer four times as large |
| P4 | at least zero and at most the largest number squared less the smallest squared |
| P5 | a number between the second smallest and the second largest, put in anywhere, changes nothing |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 213049077, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Two first
edits crashed and were replaced by the edits below: the ★ arm's second
smallest kept only when a new smallest came left it at `i64.MAX` and the
product overflowed, and the counting arm's largest value taken once at
most walked the counts below zero on a list of one value, an index out
of bounds.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the old largest number not moved down when a larger one comes | P1 551, P2 1039, P4 11, P5 216, P6 2204 |
| M2 | ★: the smallest number used twice | P1 1331, P6 5324 |
| M3 | sort: the smallest number paired with the third smallest | P1 1454, P5 609, P6 1454 |
| M4 | sort: the largest number used twice | P1 1352, P6 1352 |
| M5 | heap: the second queue largest first too | P1 1995, P6 1995 |
| M6 | heap: the largest number used twice, peeked rather than popped | P1 1352, P6 1352 |
| M7 | counting: the two largest each taken one lower | P1 2000, P3 2000, P4 51, P6 2000 |
| M8 | counting: the two smallest each taken one higher | P1 2000, P3 2000, P4 43, P6 2000 |
| M9 | solution: the smallest number used twice | P1 1331, P6 1331 |
| M10 | solution: the numbers reversed instead of sorted | P1 1854, P2 1884, P4 927, P5 923, P6 1854 |

## Benchmarks

The bench builds 20 lists of 10^4 numbers up to 10^4, the constraints'
most, once, and makes 10000 calls of the ★ arm, each call's list drawn
from the checksum so far. Each call is handed the list itself, not a
copy. It checks clean as first written. Every implementation prints
`10000 calls: checksum 509451741`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.14 s against Rust's 0.14 s (0.14 s with overflow checks
on), C's 0.17 s and Go's 0.17 s; Python takes 6.3 s.
