# 1911. Maximum Alternating Subsequence Sum

The alternating sum of a 0-indexed array is the sum of the elements at
even indices minus the sum of the elements at odd indices. For example,
the alternating sum of `[4,2,5,3]` is `(4 + 5) - (2 + 3) = 4`. Given an
array `nums`, return the maximum alternating sum of any subsequence of
`nums`, its elements reindexed from 0.

```
nums = [4,2,5,3]        ->  7     the subsequence [4,2,5]
nums = [5,6,7]          ->  7     the subsequence [7]
nums = [6,2,1,2,4,5]    ->  10    the subsequence [6,1,5]
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`.

The arms are `fn max_alternating_sum(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_alternating_sum.kara` ★ | two running bests, of a subsequence of odd length whose last number was added and of one of even length whose last was subtracted; each number extends either one or is passed. O(n) |
| `max_alternating_sum_rises.kara` | the first number, then every rise from one number to the next: a rise is a valley subtracted and a peak added, and a fall is passed. O(n) |
| `max_alternating_sum_peaks.kara` | the subsequence itself: a walk up to each peak, which is added, then down to the valley after it, which is subtracted unless it is the last number. O(n) |
| `max_alternating_sum_table.kara` | a table filled from the back, for each place the most the numbers from it on can give when the next one taken is added and when it is subtracted, as a list of pairs. O(n) |
| `max_alternating_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ pair of bests over `i32`s, summed in `i64`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`7 7 10`);
eight edges, one number, two falling, two rising, three equal, four
rising, four falling, the smallest and largest alternating, and a valley
at the end that is passed (`1 5 5 3 4 4 199999 17`); the constraints'
most, 10^5 numbers at random up to 32768, 1 and 10^5 alternating, rising
from 1, and falling to 1 (`the most: 544071705 4999950001 100000
100000`); and 3000 random cases of 1 to 10 numbers from 1 to 8 (`3000
random cases: 1068 whose best is their largest number, checksum
235213910`). `max_alternating_sum.py` mirrors the ★ arm, and its output
is byte-identical; Python's check of every subsequence agrees with it on
20,000 more random cases. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 13 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `let (mut
even, mut odd) = (0i64, 0i64)` to `let mut (even, odd) = (0, 0)`; `for
&x in nums.iter()` to `for x in nums.iter()`; and in the harness,
`Vec<i64>` to `Vec[i64]`, `|&x| x as i32` to `|x| x as i32` and
`Solution::` to `Solution.`. The solution takes `i32`s, so its harness
narrows the list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every subsequence, by the bits of a mask, its numbers summed
with the even places added and the odd ones subtracted, and the largest
kept. It runs 2000 random cases of 1 to 10 numbers, every second from 1
to 4 and the rest from 1 to 50. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a number no larger than the last, added at the end, changes nothing |
| P3 | every number doubled doubles the answer |
| P4 | at least the largest number and at most the sum of all |
| P5 | a number `d` above the first, put in front, takes the first's place and adds `d` |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 648781545, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The first M6
tried, the peaks arm's walk started at the second number, read past the
end of the first list of one number and stopped the run there with an
index out of bounds, a crash; it was replaced by the edit below.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a number subtracted from the even-length best, two subtractions in a row | P1 1296, P5 950, P6 5184 |
| M2 | ★: every number added to the odd-length best, none passed | P1 1104, P2 1595, P4 411, P5 609, P6 4416 |
| M3 | rises: a fall counted as a rise | P1 1602, P2 1379, P4 184, P5 1490, P6 1602 |
| M4 | rises: the first number left out | P1 2000, P4 1233, P5 1490, P6 2000 |
| M5 | peaks: the number before each valley subtracted in its place | P1 1193, P4 318, P5 572, P6 1193 |
| M6 | peaks: the walk stopped a place early, a valley beside the last number never taken with the peak after it | P1 480, P2 480, P4 68, P5 95, P6 480 |
| M7 | table: a number subtracted after a subtraction | P1 1296, P5 950, P6 1296 |
| M8 | table: the first number never taken | P1 2000, P4 2000, P5 1490, P6 2000 |
| M9 | solution: every number added to the odd-length best, none passed | P1 1104, P2 1595, P4 411, P5 609, P6 1104 |
| M10 | solution: every number subtracted from the even-length best, none passed | P1 1068, P4 336, P5 668, P6 1068 |

## Benchmarks

The bench builds 20 lists of 10^5 numbers, the constraints' most, each
up to 32768, once, and makes 1000 calls of the ★ arm, each call's list drawn
from the checksum so far. Each call is handed the list itself, not a
copy. It checks clean as first written. Every implementation prints
`1000 calls: checksum 428399058`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.14 s against Rust's 0.14 s (0.15 s with overflow checks
on), C's 0.15 s and Go's 0.53 s; Python takes 10.2 s.
