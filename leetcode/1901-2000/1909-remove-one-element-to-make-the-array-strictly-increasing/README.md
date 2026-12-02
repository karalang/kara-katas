# 1909. Remove One Element to Make the Array Strictly Increasing

Given a 0-indexed integer array `nums`, return `true` if it can be made
strictly increasing after removing exactly one element, or `false`
otherwise. If the array is already strictly increasing, return `true`.

The array `nums` is strictly increasing if `nums[i - 1] < nums[i]` for
each index `(1 <= i < nums.length)`.

```
nums = [1,2,10,5,7]   ->  true
nums = [2,3,1,2]      ->  false
nums = [1,1,1]        ->  false
```

**Constraints:** `2 <= nums.length <= 1000`, `1 <= nums[i] <= 1000`.

The arms are `fn can_be_increasing(nums: Vec[i64]) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `can_be_increasing.kara` ★ | one pass allowing one drop: at a drop the earlier of the two places goes when the later one still beats the place before them, and otherwise the later one goes, its predecessor kept as the last. O(n) |
| `can_be_increasing_try.kara` | every place removed in turn and the rest tested to rise strictly, over `windows(2)`. O(n^2) |
| `can_be_increasing_lis.kara` | the longest strictly rising subsequence by patience sorting, each value replacing the first pile top not below it, found by `partition_point`; one place can go exactly when that subsequence misses at most one. O(n log n) |
| `can_be_increasing_sides.kara` | whether each prefix and each suffix rises; a place can go when the prefix before it, the suffix after it and its two neighbours all rise. O(n) |
| `can_be_increasing_solution.kara` | a Rust solution as LeetCode's Rust users write it (one pass counting drops, the later place at a drop overwritten by its predecessor when it must go), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`true
false false`); twelve edges, two places rising, falling and equal, three
rising and falling, the first place too high, the last too low, two
drops apart, and drops where the later place must go and where the
earlier must (`true true true true false true true false true true true
false`); the constraints' most, 1000 places rising from 1, the same with
one place in the middle set to 1000, with two places swapped, falling
from 1000, and rising by 1 with every hundredth place repeated (`the
most: true true true false false`); and 3000 random cases of 2 to 8
places, every second a rising run with one place changed at random and
the rest at random from 1 to 6 (`3000 random cases: 1953 that can rise,
checksum 199821490`). `can_be_increasing.py` mirrors the ★ arm, and its
output is byte-identical; Python's removal of each place in turn agrees
with it on every list of 2 to 6 places from 1 to 5. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 10 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `mut nums: Vec<i32>` to `nums: own
Vec[i32]` with `let mut nums = nums;` at the body's start, as the
solution writes to its own list; `&&` to `and`; and in the harness,
`Vec<i64>` to `Vec[i64]`, `|&x|` to `|x|`, and `Solution::` to
`Solution.`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each place removed in turn, the rest copied into a new list
and tested for `a[i - 1] < a[i]` at each `i`. It runs 2000 random cases
drawn as the harness draws them. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the places reversed and each `v` turned to `1001 - v` can rise exactly when the original can |
| P3 | a place above every other added at the end changes nothing |
| P4 | the first place doubled leaves one of the two to remove, so the answer is whether the original already rises |
| P5 | a list that can rise has at most one drop |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 476782189, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum,
and its own removal of each place agrees on every case.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the earlier place removed at a drop when the later one only ties the place before them | P1 8, P2 6, P6 32 |
| M2 | ★: a place equal to the last taken as rising | P1 108, P2 23, P4 813, P5 98, P6 432 |
| M3 | try: the first place never removed | P1 131, P2 230, P6 131 |
| M4 | try: the rest tested to rise or stay level | P1 118, P4 823, P5 106, P6 118 |
| M5 | lis: the piles built for a subsequence that may stay level | P1 118, P4 823, P5 106, P6 118 |
| M6 | lis: a subsequence missing two places accepted | P1 218, P4 829, P5 191, P6 218 |
| M7 | sides: a place's two neighbours allowed to be equal | P1 18, P4 82, P5 6, P6 18 |
| M8 | sides: each suffix judged by its first two places alone | P1 320, P2 294, P4 762, P5 310, P6 320 |
| M9 | solution: a second drop allowed | P1 190, P2 48, P4 698, P5 168, P6 190 |
| M10 | solution: the later place at a drop set to the place two back, not one | P1 14, P6 14 |

## Benchmarks

The bench builds 20 lists of 1000 places, the constraints' most, once,
each rising from 1 to 1000 with one place changed at random, and makes
1000000 calls of the ★ arm, each call's list drawn from the checksum so
far. A call on a list the change cannot mend stops at its second drop,
just after the changed place. Each call is handed the list itself, not a
copy. It checks clean as first written. Every implementation prints
`1000000 calls: checksum 737309279`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.42 s against Rust's 0.42 s (0.41 s with overflow checks
on), C's 0.54 s and Go's 0.41 s; Python takes 37.4 s.
