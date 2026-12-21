# 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit

Given an array of integers `nums` and an integer `limit`, return the
size of the longest non-empty subarray such that the absolute
difference between any two elements of this subarray is less than or
equal to `limit`.

```
nums = [8,2,4,7], limit = 4              ->  2
nums = [10,1,2,4,7,2], limit = 5         ->  4
nums = [4,2,2,2,4,4,2,2], limit = 0      ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`,
`0 <= limit <= 10^9`.

Each arm is `fn longest_subarray(nums: Vec[i32], limit: i32) -> i32`
(the solution arm as `Solution.longest_subarray`, taking
`own Vec[i32]`). A subarray's largest minus its smallest is the
absolute difference of its two most distant elements, so the condition
is that the window's maximum less its minimum stays within `limit`;
the answer is at most `10^5` and fits an `i32`.

## Approaches

| file | mechanism |
|---|---|
| `longest_subarray.kara` ★ | a sliding window whose smallest and largest values are kept at the fronts of two monotonic deques of indices, one rising and one falling, so each index enters and leaves each deque once. O(n) |
| `longest_subarray_solution.kara` | the Solution template's arm: a sliding window held as a counted multiset in a `SortedMap`, whose first and last keys are the window's smallest and largest. O(n log n) |
| `longest_subarray_brute.kara` | every left edge grown rightward while the running smallest and largest stay within the limit. O(n^2) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's three
examples, a single number, the extremes at the widest limit, and three
equal numbers at limit 0 (`2 4 3 1 2 3`); the constraints' most,
100000 numbers drawn from 1 to 1000 at limit 500, all equal at limit
0, and drawn from 1 to 30000 at limit 0 (`100000 numbers: 22 100000
2`); and 2000 random cases of 1 to 40 numbers from 1 to 20, limit 0 to
10 (`2000 random cases: 7381 in all, checksum 28937882`). The brute
arm prints the same first and third lines, but its big line runs the
same draws on their first 2000 numbers only (`first 2000 of 100000
numbers: 17 2000 1`). `longest_subarray.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: every subarray, its largest minus its smallest taken
over the whole slice, and the longest within the limit kept.
LeetCode's three examples and the edges (one number, the extremes at
limit 0, all equal, a rising run) and 1490 random cases of 1 to 12
numbers from 1 to 15, limit 0 to 8, each with one more number drawn
for P5. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | a single number always fits, and nothing beats the whole array |
| P3 | reading the array backwards changes nothing |
| P4 | a wider limit never shortens it |
| P5 | one more number never shortens it |
| P6 | the ★ arm's answer |

All 27,000 checks pass on every arm: `1500 cases: checksum 669901498,
27000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 windows of 100000 numbers at limit
500, each window's place in a pool of 200000 drawn numbers from 1 to
1000 taken from the checksum so far. Every implementation prints
`200 windows of 100000 numbers: checksum 941942573`. The Rust version
uses two `VecDeque`s of indices; C keeps each deque as a plain array
walked by head and tail; Go a slice walked the same way; Python two
`deque`s.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
