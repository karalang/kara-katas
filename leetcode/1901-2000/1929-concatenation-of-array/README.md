# 1929. Concatenation of Array

Given an integer array `nums` of length `n`, you want to create an array
`ans` of length `2n` where `ans[i] == nums[i]` and `ans[i + n] ==
nums[i]` for `0 <= i < n` (0-indexed). Specifically, `ans` is the
concatenation of two `nums` arrays. Return the array `ans`.

```
nums = [1,2,1]    ->  [1,2,1,1,2,1]
nums = [1,3,2,1]  ->  [1,3,2,1,1,3,2,1]
```

**Constraints:** `n == nums.length`, `1 <= n <= 1000`, `1 <= nums[i] <=
1000`.

The arms are `fn get_concatenation(nums: Vec[i64]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `get_concatenation.kara` ★ | the list cloned, then extended by its own items, `ans.extend(nums.iter())`. O(n) |
| `get_concatenation_index.kara` | each place `i` of twice the length read from `nums[i % n]`, `(0..2 * n).map(..).collect()`. O(n) |
| `get_concatenation_cycle.kara` | the list walked round by `nums.iter().cycle()` and the first two rounds taken. O(n) |
| `get_concatenation_filled.kara` | a list of twice the length filled once with `Vec.filled`, each number written to its two places, `i` and `i + n`. O(n) |
| `get_concatenation_solution.kara` | a Rust solution as LeetCode's Rust users write it (`[nums.clone(), nums].concat()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[1, 2, 1,
1, 2, 1] [1, 3, 2, 1, 1, 3, 2, 1]`); four edges, one number, two the
same, the least and the most numbers, and a run counting up (`[7, 7] [5,
5, 5, 5] [1, 1000, 1, 1000] [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]`); the
constraints' most, 1000 numbers at random, all 1000, and counting down
from 1000, each answer folded to one number (`the most: 727693762
344200892 167357889`); and 3000 random lists of 1 to 12 numbers (`3000
random cases: 39606 numbers in all, checksum 963740050`).
`get_concatenation.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, each place of the answer
written as the statement names it, agrees with it on 3000 more random
lists. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 15 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `nums: Vec<i32>` to `nums: own
Vec[i32]`, as the list is moved into the array the solution
concatenates, and `-> Vec<i32>` to `-> Vec[i32]`; and in the harness,
`Vec<..>` to `Vec[..]` three times, `|&x|` to `|x|` twice and
`Solution::` to `Solution.`. The solution takes and answers `i32`s, so
its harness narrows the list and widens the answer. Every arm's output
matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally, as a test of the answer rather than a way to build it: the
answer is of length `2n`, and `ans[i] == nums[i]` and `ans[i + n] ==
nums[i]` for each `0 <= i < n`. It runs 2000 random lists drawn as the
harness draws them. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the list backwards gives the answer backwards |
| P3 | each number one more gives each of the answer's one more |
| P4 | one more number at the end of the list appears at the end of each half |
| P5 | the list turned by `k` places gives the answer turned by `k` |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 496795504, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the second copy backwards | P1 1834, P2 1834, P4 2000, P5 1490, P6 7336 |
| M2 | ★: the list once, not twice | P1 2000, P4 2000, P6 8000 |
| M3 | index: place `i` read from `i / 2` | P1 1834, P4 2000, P5 1490, P6 1834 |
| M4 | index: the last place left out | P1 2000, P2 1834, P4 2000, P5 1490, P6 2000 |
| M5 | cycle: one number past the first round taken, not a whole round | P1 1834, P2 1834, P4 2000, P5 1490, P6 1834 |
| M6 | cycle: each round started one place on | P1 1834, P2 1657, P4 2000, P6 1834 |
| M7 | filled: the second copy written backwards | P1 1834, P2 1834, P4 2000, P5 1490, P6 1834 |
| M8 | filled: the first copy never written | P1 2000, P2 2000, P3 2000, P4 2000, P5 1490, P6 2000 |
| M9 | solution: three copies | P1 2000, P4 2000, P6 2000 |
| M10 | solution: the answer's first number dropped as it is widened | P1 2000, P2 1834, P4 2000, P5 1490, P6 2000 |

## Benchmarks

The bench builds 20 lists of 1000 numbers once and makes 1000000 calls
of the ★ arm, each call's list drawn from the checksum so far and its
answer read at one place. Each call is handed the list itself, not a
copy, and allocates its answer: Rust's `to_vec()` and
`extend(nums.iter())`, two `memcpy`s into a `malloc`ed block in C, and a
`make`d slice with `copy` and `append` in Go. It checks clean as first
written. Every implementation prints `1000000 calls: checksum
478136824`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.83 s against Rust's 0.22 s (0.32 s with overflow checks
on), C's 0.29 s and Go's 6.1 s; Python takes 13.5 s.

Kāra's `extend` from an iterator appends an item at a time, where
Rust's, from a slice's iterator, copies the block. Written
`ans.extend_from_slice(nums)`, the same Kāra bench takes 0.36 s against
the iterator's 1.18 s in one run on the same machine, and under
callgrind at 10000 calls 32.6 million instructions against 94.7 million,
where checked Rust takes 23.2 million and C 20.6 million
(B-2026-12-02-219).
