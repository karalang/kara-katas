# 2908. Minimum Sum of Mountain Triplets I

You are given a **0-indexed** array `nums` of integers.

A triplet of indices `(i, j, k)` is a **mountain** if:

- `i < j < k`
- `nums[i] < nums[j]` and `nums[k] < nums[j]`

Return *the **minimum possible sum** of a mountain triplet of* `nums`.
*If no such triplet exists, return* `-1`.

```
nums = [8, 6, 1, 5, 3]      ->  9
nums = [5, 4, 8, 7, 10, 2]  ->  13
nums = [6, 5, 4, 3, 4, 5]   ->  -1
```

**Constraints:** `3 <= nums.length <= 50`; `1 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `mountain.kara` ★ | every triplet `i < j < k` tried, kept when `nums[j]` is above both ends, and the smallest sum taken. With at most 50 numbers, O(n³) is all the problem asks |
| `mountain_peaks.kara` | peak by peak: the smallest number before each `j` and the smallest after it; a peak above both makes a mountain, and its best mountain uses exactly those two. The best kept as an `Option`. O(n²) |
| `mountain_prefix.kara` | the smallest number after each index as a table built from the back, then one sweep forward carrying the smallest so far, so each peak reads both sides in O(1). O(n), as part II's 10^5 numbers need |
| `mountain_iter.kara` | peak by peak as iterator chains: each side a slice's `min` taken with `?`, the peak kept by `filter_map`, and the mountains' `min` turned into -1 when there are none. O(n²) |
| `mountain_solution.kara` | a Rust solution as LeetCode's Rust users write it: three `usize` loops over the `i32` numbers, `i32::MAX` until a mountain is found, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples, then how
many of 20000 random cases of 3 to 50 numbers from 1 to a random bound
up to 50 have no mountain, the total of the rest and a checksum.
`mountain.py` mirrors the ★ arm and its output is byte-identical.

```
9 13 -1
20000 random cases: 920 with no mountain, sums total 235155, checksum 646167072
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the sum of every mountain triplet collected, and the
smallest taken after a sort. It draws 2000 random cases of 3 to 50
numbers from 1 to a random bound up to 50, all before any arm answers.

| | property |
|---|---|
| P1 | the answer equals the literal reading |
| P2 | every number one larger: the answer 3 larger, or still -1 |
| P3 | the numbers reversed: the same answer |
| P4 | every number doubled: the answer doubled, or still -1 |
| P5 | a peak is above the smallest number, so the answer is -1 or at least 3 times the smallest number plus 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 104 with no mountain: checksum
748159709, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 and M4 were first the left side taken up to
the peak itself and the right side seeded with the number before the
last; both survived, because with the comparison strict a side that
includes the peak still finds a smaller number exactly when the true
side has one. They were replaced.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an equal right end allowed | P1 217, P3 368, P6 217 |
| M2 | ★: the first mountain kept, not the smallest | P1 1732, P3 1770, P6 1732 |
| M3 | peaks: the right side keeps the largest | P1 1765, P3 1755, P6 1765 |
| M4 | peaks: the last mountain kept, not the smallest | P1 1607, P3 1708, P6 1607 |
| M5 | prefix: the table built from the index itself | P1 217, P3 369, P6 217 |
| M6 | prefix: the running smallest seeded with the first peak | P1 213, P3 369, P6 213 |
| M7 | iter: the left slice stops one short | P1 213, P3 369, P6 213 |
| M8 | iter: the largest mountain taken | P1 1792, P6 1792 |
| M9 | solution: the peak counted twice | P1 1896, P3 1085, P6 1896 |
| M10 | solution: no mountain answered with the sentinel | P1 104, P2 104, P4 104, P6 104 |

## Benchmarks

The bench draws 5000 cases of 50 numbers, LeetCode's most, from 1 to a
random bound up to 50, all first, then answers each twice by the ★ arm
in all five languages. Every implementation prints `5000 cases of 50, 2
rounds: sums total 61350, checksum 839074065`.

BENCHTAB

## Verification

All five arms print the same output as `mountain.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written, the iterator arm's
`?` on an `Option` inside a `filter_map` closure included.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `i32::MAX` became `i32.MAX`; `&&` became `and`;
`Solution::` took `.`; the `|&x|` lost its `&`, and the `as i64` that
widens the `i32` answer was dropped as lossless.
