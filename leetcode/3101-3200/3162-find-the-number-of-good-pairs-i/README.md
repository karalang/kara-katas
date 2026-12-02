# 3162. Find the Number of Good Pairs I

You are given two integer arrays `nums1` and `nums2` of lengths `n` and
`m` respectively, and a positive integer `k`. A pair `(i, j)` is called
good if `nums1[i]` is divisible by `nums2[j] * k`. Return the total
number of good pairs.

```
nums1 = [1, 3, 4],     nums2 = [1, 3, 4], k = 1  ->  5
nums1 = [1, 2, 4, 12], nums2 = [2, 4],    k = 3  ->  2
```

**Constraints:** `1 <= n, m <= 50`, `1 <= nums1[i], nums2[j] <= 50`,
`1 <= k <= 50`.

## Approaches

At these sizes every pair can simply be tried; the other arms take the
routes that the larger version, 3164, needs: through the divisors of
`nums1[i] / k`, or through the multiples of `nums2[j] k`.

| file | mechanism |
|---|---|
| `pairs.kara` ★ | every pair tried, good when `nums1[i] % (nums2[j] k) == 0`. O(n m) |
| `pairs_divisors.kara` | `nums2` tallied by value; a value of `nums1` that `k` divides pairs with every divisor of `nums1[i] / k`, walked in pairs up to its square root through a tally lookup closure. O(m + n sqrt(max / k)) |
| `pairs_multiples.kara` | `nums1` tallied by value, the copies of each value of `nums2` in a `SortedMap`, and each distinct `b` stepping through the multiples of `b k` up to the largest value of `nums1`. O(n + m + max log max / k) |
| `pairs_counted.kara` | both arrays tallied in `Map`s by a closure that returns the map, and each pair of distinct values tried once, weighted by both counts; the sum does not depend on walk order. O(n + m + distinct²) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums1.iter().map(...)` over a `filter(...).count() as i32` on `nums2`, then `.sum()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and two more
(every value 50 with `k = 1`; `k = 50` against 1s); then 20000 random
cases of 1 to 50 values of 1 to 50 on each side, with `k` of 1 to 4
three times in four and of 1 to 50 otherwise, the good pairs summed and
folded into a checksum. `pairs.py` mirrors the ★ arm, and its output is
byte-identical.

```
[5, 2, 2500, 2500]
20000 random cases: 382694 good pairs, checksum 379687587
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a pair `(i, j)` is good when `nums1[i]` is `nums2[j] k`
times some whole number, searched from 1 up to `nums1[i]`. It draws 2000
random cases of 1 to 8 values of 1 to 20 on each side with `k` of 1 to
4, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | both arrays reversed: the same count |
| P3 | every value of `nums1` tripled: at least as many good pairs |
| P4 | `nums2` times `k` and `k` made 1: the same count |
| P5 | `nums1` written twice: twice the count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 2992 good pairs: checksum
212867502, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases, the same search for a
whole multiplier, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: k left out | P1 1057, P4 1057, P6 1057 |
| M2 | ★: a multiple of b + k taken for one of b k | P1 1244, P4 820, P6 1244 |
| M3 | divisors: a square root divisor counted twice | P1 203, P3 77, P4 180, P6 203 |
| M4 | divisors: a value not divisible by k let through | P1 672, P3 110, P4 672, P6 672 |
| M5 | multiples: the walk started at the second multiple | P1 662, P6 662 |
| M6 | multiples: each distinct b counted once, whatever its copies | P1 166, P6 166 |
| M7 | counted: the copies of b left out of the weight | P1 166, P6 166 |
| M8 | counted: a value equal to b k itself refused | P1 662, P6 662 |
| M9 | solution: k left out | P1 1057, P4 1057, P6 1057 |
| M10 | solution: the first value of nums1 skipped | P1 473, P2 485, P5 473, P6 473 |

## Benchmarks

The bench runs the ★ arm on 40000 cases of 50 and 50 values, the
constraints' most, of 1 to 50 with `k` of 1 to 4, all drawn before any
is answered, in all five languages. Every implementation prints `40000
cases of 50 and 50 values: 3811930 good pairs, checksum 50112717`.

BENCHTAB

## Verification

All five arms print the same output as `pairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 15 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; the patterns
`|&x|` and `|&&y|` became `|x|` and `|y|`; and in the glue the two
`Vec<i32>` became `Vec[i32]`, each `|&x|` became `|x|`, `Solution::`
became `Solution.`, and the `as i64` on the result was dropped. The
`.count() as i32`, the `.sum()` into the `i32` result, and the `as i32`
casts in the glue were kept as written.
