# 1862. Sum of Floored Pairs

Given an integer array `nums`, return the sum of `floor(nums[i] /
nums[j])` for all pairs of indices `0 <= i, j < nums.length` in the
array. Since the answer may be too large, return it modulo `10^9 + 7`.
The `floor()` function returns the integer part of the division.

```
nums = [2,5,9]            ->  10
nums = [7,7,7,7,7,7,7]    ->  49
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`.

The arms are `fn sum_of_floored_pairs(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `sum_of_floored_pairs.kara` ★ | the numbers counted by value, with prefix counts; each divisor `d` present floors every number from `k*d` up to the next multiple to `k`, once for each copy of `d`, so the sum walks the multiples of each divisor. O(M log M) for `M` the largest number |
| `sum_of_floored_pairs_steps.kara` | each copy of a divisor lays a step of 1 at each of its multiples, by `step_by`; the steps summed give, for every value, its floors over all the numbers, and each number adds its value's. O(M log M) |
| `sum_of_floored_pairs_search.kara` | the numbers sorted; for each distinct divisor, the numbers from each of its multiples up to the next found by `partition_point`. O(n log n + M log M log n) |
| `sum_of_floored_pairs_quotients.kara` | for each distinct numerator `x`, the divisors grouped into runs that share one quotient `x / d`, each run counted from prefix counts, about `2 sqrt(x)` runs. O(M sqrt M) |
| `sum_of_floored_pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm over `usize` values, with a `const MOD`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`10 49`);
four edges, one number, a 1 and the most, every number from 1 to 10, and
ones with a large number (`1 100002 127 300007`); the constraints' most,
10^5 ones, whose sum is 10^10 before the modulo, 10^5 random numbers up
to 10^5, and 1 to 10^5 (`the most: 999999937 883030811 837975693`); and
3000 random cases of 1 to 10 numbers from 1 to 30 (`3000 random cases:
checksum 642856628`). `sum_of_floored_pairs.py` mirrors the ★ arm, and
its output is byte-identical; a brute double loop in Python agrees with
it on 3000 more random lists. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 17 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`;
`*nums.iter().max().unwrap() as usize` to `.. as i64`, as Kāra indexes
with `i64`; `vec![0i64; max + 1]` twice to `Vec.filled(max + 1, 0)`;
`for &x in &nums` to `for x in ref nums`, and `cnt[x as usize]` to
`cnt[x]`; `std::cmp::min(..)` to `min(..)`; `(k as i64)` to `k`; and in
the harness, `Vec<i32>` to `Vec[i32]`, `Solution::` to `Solution.` and
an `as i64` dropped. The solution takes `i32`s and gives an `i32`, so
its harness narrows the list. Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: `floor(x / y)` over every pair of places, then the modulo. It
runs 2000 random cases of 1 to 10 numbers from 1 to 30, whose sums stay
far below the modulus. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the numbers in reverse order give the same sum |
| P3 | every number doubled gives the same sum |
| P4 | at least `n`, one for each number over itself, and at most `n` times the numbers' total |
| P5 | a 1 more adds the numbers' total, 1 for itself, and 1 for each 1 already there |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 124622301, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the largest number left out of the last run of each divisor | P1 2000, P4 407, P5 2000, P6 8000 |
| M2 | ★: a multiple equal to the largest number not walked | P1 2000, P4 239, P5 2000, P6 8000 |
| M3 | steps: no step laid at the largest value | P1 2000, P4 198, P5 2000, P6 2000 |
| M4 | steps: the floors not summed, each value taking only its own step | P1 1802, P5 1993, P6 1802 |
| M5 | search: each run taken through the next multiple | P1 1271, P5 1993, P6 1271 |
| M6 | search: the runs started at quotient 2 | P1 2000, P4 454, P5 2000, P6 2000 |
| M7 | quotients: each run of divisors counted without its first | P1 1575, P3 1309, P4 65, P5 2000, P6 1575 |
| M8 | quotients: a divisor skipped after each run | P1 1345, P3 1431, P4 23, P6 1345 |
| M9 | solution: each run taken through the next multiple | P1 1271, P5 1993, P6 1271 |
| M10 | solution: a divisor with one copy skipped | P1 1995, P4 1381, P5 1973, P6 1995 |

## Benchmarks

The bench builds 10 lists of 10^5 random numbers up to 10^5 once and
makes 60 calls of the ★ arm, each call's list drawn from the checksum so
far. Each call is handed the list itself, not a copy. It checks clean as
first written. Every implementation prints `60 calls: checksum
392347265`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.30 s, the same as C's 0.30 s within noise, against Rust's
0.32 s (0.44 s with overflow checks on) and Go's 0.32 s; Python takes
14.6 s.
