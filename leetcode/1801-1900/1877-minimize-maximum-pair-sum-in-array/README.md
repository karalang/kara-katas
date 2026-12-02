# 1877. Minimize Maximum Pair Sum in Array

The pair sum of a pair `(a, b)` is equal to `a + b`. The maximum pair
sum is the largest pair sum in a list of pairs. Given an array `nums` of
even length `n`, pair up the elements of `nums` into `n / 2` pairs such
that each element of `nums` is in exactly one pair, and the maximum pair
sum is minimized. Return the minimized maximum pair sum after optimally
pairing up the elements.

```
nums = [3,5,2,3]        ->  7
nums = [3,5,4,2,4,6]    ->  8
```

**Constraints:** `n == nums.length`, `2 <= n <= 10^5`, `n` is even, `1
<= nums[i] <= 10^5`.

The arms are `fn min_pair_sum(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_pair_sum.kara` ★ | the numbers sorted, the smallest paired with the largest, the next smallest with the next largest, and so on: any other partner for the largest is no smaller. O(n log n) |
| `min_pair_sum_counting.kara` | the numbers counted by value, and the smallest and largest values left paired off as many at a time as both have copies. O(n + max) |
| `min_pair_sum_zip.kara` | the sorted smaller half `zip`ped with the larger half walked backwards, and the largest sum taken. O(n log n) |
| `min_pair_sum_sorted_map.kara` | the numbers as a multiset in a `SortedMap`, the smallest and the largest taken out one pair at a time by `pop_first` and `pop_last`. O(n log n) |
| `min_pair_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (`sort_unstable` on a `mut` parameter, then the pair sums mapped and the largest taken), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`7 8`); four
edges, one pair, every number the same, one large number among ones, and
two large numbers, which must not pair together (`100001 14 100001 10`);
the constraints' most, 1 to 10^5 in order, 10^5 copies of 10^5, and 10^5
random numbers up to 32768 (`the most: 100001 200000 32813`); and 3000
random cases of 1 to 8 pairs of numbers from 1 to 30 (`3000 random
cases: sums to 103107, checksum 664062156`). `min_pair_sum.py` mirrors
the ★ arm, and its output is byte-identical; a Python search over every
way to pair the numbers up agrees with it on the examples, the edges and
3000 more random cases. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 10 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `mut nums: Vec<i32>` to `nums: own
Vec[i32]` with `let mut nums = nums;` as the body's first line, as Kāra
writes no `mut` on a parameter: the list is taken owned and rebound as
mutable; `sort_unstable()` to `sort()`; and in the harness, `Vec<i32>`
to `Vec[i32]`, `Solution::` to `Solution.` and an `as i64` dropped. The
solution takes `i32`s and gives an `i32`, so its harness narrows the
list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to split the numbers into pairs, the first number
left paired with each of the others in turn, and the split whose largest
pair sum is smallest. It runs 2000 random cases of 1 to 4 pairs of
numbers from 1 to 30. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the numbers in reverse order give the same answer |
| P3 | every number one higher makes the answer two higher |
| P4 | at least the largest number plus the smallest, at most twice the largest, and no less than the pairs' average |
| P5 | every number twice gives the same answer |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 922532796, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each small number paired with the number one below its mirror | P1 1913, P4 1556, P5 1913, P6 7652 |
| M2 | ★: the smallest and largest pair left out | P1 1037, P3 524, P4 1037, P5 1037, P6 4148 |
| M3 | counting: the last pair's sum kept, not the largest | P1 850, P4 767, P6 850 |
| M4 | counting: as many pairs taken at once as the more plentiful value has copies | P1 349, P4 167, P6 349 |
| M5 | zip: the larger half walked forwards, not backwards | P1 1391, P6 1391 |
| M6 | zip: the smallest pair sum taken, not the largest | P1 1439, P4 1439, P6 1439 |
| M7 | sorted map: the two smallest numbers paired each time | P1 1475, P5 1831, P6 1475 |
| M8 | sorted map: the pairing stopped once one value is left, its copies unpaired | P1 66, P3 18, P4 46, P6 66 |
| M9 | solution: the list left unsorted | P1 1183, P6 1183 |
| M10 | solution: each number of the smaller half paired with its counterpart in the larger half, not its mirror | P1 1391, P6 1391 |

## Benchmarks

The bench builds 200 lists of 10^4 numbers from 1 to 32768 once, and
makes 1000 calls of the ★ arm, each call's list drawn from the checksum
so far. Each call is handed the list itself, not a copy, and sorts a
copy of it, with each language's own sort: C's `qsort`, Rust's `sort`,
Go's `slices.Sort`. It checks clean as first written. Every
implementation prints `1000 calls: checksum 670429678`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.16 s against Rust's 0.25 s (0.25 s with
overflow checks on), C's 1.2 s and Go's 0.81 s; Python takes 3.0 s.
Kāra's `sort` on integers is the unstable algorithm of Rust's
`sort_unstable`, as no order among equal integers can be seen, and
Rust's `sort` is its stable one.
