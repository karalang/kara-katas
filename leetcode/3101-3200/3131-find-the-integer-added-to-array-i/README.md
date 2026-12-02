# 3131. Find the Integer Added to Array I

You are given two arrays of equal length, `nums1` and `nums2`. Each
element in `nums1` has been increased (or decreased in the case of
negative) by an integer, represented by the variable `x`. As a result,
`nums1` becomes equal to `nums2`. Two arrays are considered equal when
they contain the same integers with the same frequencies. Return the
integer `x`.

```
nums1 = [2, 6, 4],     nums2 = [9, 7, 5]      ->  3
nums1 = [10],          nums2 = [5]            ->  -5
nums1 = [1, 1, 1, 1],  nums2 = [1, 1, 1, 1]   ->  0
```

**Constraints:** `1 <= nums1.length == nums2.length <= 100`,
`0 <= nums1[i], nums2[i] <= 1000`; an `x` always exists.

## Approaches

| file | mechanism |
|---|---|
| `added.kara` ★ | adding `x` to every element moves the smallest by `x` too, so `x` is the smallest of `nums2` less the smallest of `nums1`, from `iter().min()`. O(n) |
| `added_sum.kara` | by totals: every one of the `n` elements gains `x`, so the totals differ by `n x`, from `iter().sum()`. O(n) |
| `added_sorted.kara` | sorted copies: the i-th smallest of `nums2` is the i-th smallest of `nums1` plus `x` at every `i`; `x` is read off the first pair and every pair, walked with `zip`, is asserted against it. O(n log n) |
| `added_tally.kara` | by candidates: `nums2[0]` is some `nums1[k]` plus `x`, so `x` is one of the `n` differences; a candidate is the answer when `nums1` shifted by it tallies, in a `Map` built with `entry().or_insert()`, the same as `nums2`. O(n^2) |
| `added_solution.kara` | a Rust solution as LeetCode's Rust users write it: the totals' difference over the length, with `iter().sum::<i32>()` and `len() as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples; then 3000
random pairs of 1 to 100 values of 0 to 1000, `nums2` the values
shifted by an `x` that keeps them in range and then shuffled, the
answers summed and folded into a checksum. `added.py` mirrors the ★
arm, and its output is byte-identical.

```
3 -5 0
3000 random pairs: sum of x -1026, checksum 493414503
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every `x` from -20 to 20 is tried, and the one that
turns `nums1`, sorted, into `nums2`, sorted, is the answer. It draws
2000 random pairs of 1 to 8 values of 0 to 20, so values repeat often,
all before any arm answers.

| | property |
|---|---|
| P1 | `x` is the literal reading's |
| P2 | the arrays swapped: `-x` |
| P3 | every value of `nums2` raised by 7: `x + 7` |
| P4 | `nums2` reversed: the same `x` |
| P5 | the pair 500 and `500 + x` appended: the same `x` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, sum of x -57: checksum 655129863,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same pairs, every `x` from
-20 to 20 tried on sorted lists, finds exactly one `x` for each pair
and gives the same sum and checksum. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Ten edits to the differential (four to the ★ arm, three to the sum
arm, one to the tally arm, two to the solution), each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. The first M6, `tally` counting each value once
however often it repeats, survived and is equivalent: a finite set
shifted by c equals itself shifted by x only when c = x, so the true x
is the only candidate that matches as a set too. It was swapped for the
★ mutant now listed as M6. The sorted arm asserts every pair against x, so a wrong
x there panics rather than miscounting, and it carries no mutant.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the largest of nums2 taken | P1 1755, P2 1755, P5 2000, P6 1755 |
| M2 | ★: the difference taken the wrong way round | P1 1619, P3 2000, P6 1619 |
| M3 | ★: the first elements compared, not the smallest | P1 1250, P4 1679, P6 1250 |
| M4 | sum: the total split over one element too many | P1 1619, P3 1902, P5 294, P6 1619 |
| M5 | sum: nums2 less its own total | P1 1619, P3 2000, P6 1619 |
| M6 | ★: the largest of nums1 taken | P1 1755, P2 1755, P5 2000, P6 1755 |
| M7 | tally: only the number of distinct values compared | P1 1250, P4 1679, P6 1250 |
| M8 | sum: the gain counted one too high | P1 948, P2 1635, P3 656, P5 125, P6 948 |
| M9 | solution: the total split over one element too many | P1 1619, P3 1902, P5 294, P6 1619 |
| M10 | solution: nums1 passed as both arrays | P1 1619, P3 2000, P6 1619 |

## Benchmarks

The bench runs the ★ arm on 4 pairs of a million values of 0 to 1000,
far past the constraints, `nums2` shifted and reversed, all drawn
before any is answered, each answered 25 rounds over, in all five
languages. Every implementation prints `4 pairs of 1000000 values, 25
rounds: checksum 8883922`.

BENCHTAB

## Verification

All five arms print the same output as `added.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 15 fixes; a second run found nothing left. `struct
Solution {}` was added; every `Vec<i32>` became `Vec[i32]`; the two
`::<i32>` turbofishes on `sum` were dropped; in the glue the `|&v|`
patterns became `|v|`, `Solution::` became `Solution.` and the `as i64`
on the result was dropped. The `as i32` casts, `len() as i32` among
them, were kept as written.
