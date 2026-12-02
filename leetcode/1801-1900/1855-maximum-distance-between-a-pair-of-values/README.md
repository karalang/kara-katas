# 1855. Maximum Distance Between a Pair of Values

You are given two non-increasing 0-indexed integer arrays `nums1` and
`nums2`. A pair of indices `(i, j)`, where `0 <= i < nums1.length` and
`0 <= j < nums2.length`, is valid if both `i <= j` and `nums1[i] <=
nums2[j]`. The distance of the pair is `j - i`. Return the maximum
distance of any valid pair `(i, j)`. If there are no valid pairs, return
`0`. An array `arr` is non-increasing if `arr[i-1] >= arr[i]` for every
`1 <= i < arr.length`.

```
nums1 = [55,30,5,4,2], nums2 = [100,20,10,10,5]    ->  2
nums1 = [2,2,2], nums2 = [10,10,1]                 ->  1
nums1 = [30,29,19,5], nums2 = [25,25,25,25,25]     ->  2
```

**Constraints:** `1 <= nums1.length, nums2.length <= 10^5`, `1 <=
nums1[i], nums2[j] <= 10^5`, both `nums1` and `nums2` are
non-increasing.

The arms are `fn max_distance(nums1: Vec[i64], nums2: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_distance.kara` ★ | two pointers, `i` into `nums1` and `j` into `nums2`; when `nums1[i]` fits under `nums2[j]` the pair counts and `j` moves on, as a later `j` may fit too, and otherwise `i` moves on, as no later `j` can fit under a number that is already too big. O(n1 + n2) |
| `max_distance_search.kara` | for each `i`, the last `j` where `nums2` is still at least `nums1[i]`, found by `partition_point`, as `nums2` only falls. O(n1 log n2) |
| `max_distance_least.kara` | for each `j`, the least `i` that pairs with it; as `nums2[j]` only falls, that `i` only moves right, so one pointer serves every `j`. O(n1 + n2) |
| `max_distance_halves.kara` | for each `i`, the last `j` at or after it with `nums2[j] >= nums1[i]` by halving, written out and returning `Option`, the distances gathered with `filter_map` and the largest taken with `max().unwrap_or(0)`. O(n1 log n2) |
| `max_distance_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm's two pointers as `usize`, the distance as `j as i32 - i as i32`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 1 2`);
six edges, no pair at all, one number each, the second list shorter,
every number equal, the best pair at the far ends, and only `i == j`
pairs (`0 0 0 3 4 0`); the constraints' most, two lists of 10^5 falling
from 10^5 slowly, two falling quickly, and the first list all 1 against
the second all 10^5 (`the most: 522 50007 99999`); and 3000 random cases
of two lists of 1 to 12 numbers falling from up to 12 (`3000 random
cases: checksum 469013954`). `max_distance.py` mirrors the ★ arm, and
its output is byte-identical. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 15 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `let (mut i,
mut j) = (0usize, 0usize);` to `let mut (i, j) = (0, 0);`; `let mut ans
= 0;` to `let mut ans: i32 = 0;`, the type the answer's `j as i32 - i as
i32` gave it; `&&` to `and`; and in the harness, two `.clone()`s and an
`as i64` dropped. The solution takes and gives `i32`s, so its harness
narrows each list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every pair `i <= j` with `nums1[i] <= nums2[j]`, and the
largest `j - i`, or 0 when there is none. It runs 2000 random cases of
two lists of 1 to 12 numbers, each falling from up to 12 by 0 to 2 a
step. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | 0, or a pair that far apart that fits |
| P3 | every number of `nums2` one higher never gives less |
| P4 | every number of both lists doubled gives the same answer |
| P5 | a number fitting under nothing put in front of `nums1`, and a copy of `nums2[0]` in front of `nums2`, gives the same answer |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 524338186, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The least
arm's first edit was first to stop `i` one short of `j`, so an `i == j`
pair is taken even when it does not fit; such a pair has distance 0,
which never beats the answer, so it survived as an equivalent, and it
now steps `i` on two at a time.

| | edit | failures by property |
|---|---|---|
| M1 | ★: equal numbers not taken as a pair | P1 839, P6 3356 |
| M2 | ★: `i` moved on with `j` after each pair | P1 1161, P6 4644 |
| M3 | search: a place equal to `nums1[i]` not counted | P1 839, P6 839 |
| M4 | search: `i = 0` never tried | P1 592, P5 592, P6 592 |
| M5 | least: the least `i` stepped on two at a time | P1 262, P5 1068, P6 262 |
| M6 | least: the last distance kept, not the largest | P1 86, P3 6, P6 86 |
| M7 | halves: a place equal to `x` not counted in the halving | P1 839, P6 839 |
| M8 | halves: an equal first place taken as none | P1 297, P6 297 |
| M9 | solution: equal numbers not taken as a pair | P1 839, P6 839 |
| M10 | solution: each distance one short | P1 1161, P6 1161 |

## Benchmarks

The bench builds 20 lists of 10^5 numbers once, each falling from 10^5
by 0 to 1 a step for the first ten and by 0 to 2 for the rest, and makes
400 calls of the ★ arm, each call's two lists drawn from the checksum so
far. Each call is handed the lists themselves, not copies. It checks
clean as first written. Every implementation prints `400 calls: checksum
291571588`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.27 s against Rust's 0.37 s (0.37 s with
overflow checks on), C's 0.38 s and Go's 0.40 s; Python takes 12.8 s.
