# 1984. Minimum Difference Between Highest and Lowest of K Scores

You are given a 0-indexed integer array `nums`, where `nums[i]`
represents the score of the `i`th student. You are also given an integer
`k`. Pick the scores of any `k` students from the array so that the
difference between the highest and the lowest of the `k` scores is
minimized. Return the minimum possible difference.

```
nums = [90], k = 1         ->  0
nums = [9,4,1,7], k = 2    ->  2
```

**Constraints:** `1 <= k <= nums.length <= 1000`; `0 <= nums[i] <=
10^5`.

The arms are `fn minimum_difference(nums: Vec[i64], k: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `minimum_difference.kara` ★ | the scores sorted, so that the `k` closest are some run of `k` in a row, and the least spread, the run's last less its first, over every start. O(n log n) |
| `minimum_difference_zip.kara` | the ★ arm's runs as an iterator chain: the sorted scores zipped with themselves skipped by `k - 1`, each pair a run's first and last, and the least difference. O(n log n) |
| `minimum_difference_counts.kara` | the scores counted by value over their range, the smallest to the largest, and read back in order, a counting sort; then the ★ arm's runs. O(n + r), `r` the range |
| `minimum_difference_deque.kara` | the sorted scores passed through a `VecDeque` that holds the last `k`, each full window's spread its back less its front. O(n log n) |
| `minimum_difference_solution.kara` | a Rust solution as LeetCode's Rust users write it (`mut nums` sorted in place, and `windows(k)` mapped to each window's last less first), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`0 2`); five
edges, every student, one student, every score the same, the two ends of
the range, and the closest pair at the end of the sorted scores (`8 0 0
100000 1`); the constraints' most, 1000 random scores from 0 to 10^5
with `k` of 2, 500 and 1000, and every hundredth score from 0 with `k`
of 1000 (`the most: 0 47851 99771 99900`); and 3000 random cases of 1 to
8 scores from 0 to 20 (`3000 random cases: 1211 with no spread, checksum
414019377`). `minimum_difference.py` mirrors the ★ arm, and its output
is byte-identical; Python's literal reading, every choice of `k`
students by `itertools.combinations`, agrees with it on 3000 random
cases. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 12 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `mut nums: Vec<i32>` to `nums:
own Vec[i32]` with `let mut nums = nums;` as the body's first line; `let
k = k as usize` to `let k = k as i64`; `nums.windows(k).map(...)` to
`nums.windows(k).into_iter().map(...)`, as Kāra's `windows` gives a
`Vec` of the runs, which `.into_iter()` then walks one run at a time;
and in the adapter, `Vec<i32>` to `Vec[i32]`, `|&x|` to `|x|`,
`Solution::` to `Solution.`, and an `as i64` on the `i32` answer, which
widens itself, dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every choice of `k` students, each bit mask with `k` bits
set, and the least highest less lowest score among the chosen. It runs
2000 random cases of 1 to 9 scores, from 0 to 30 in every other case, so
that scores repeat, and from 0 to 5000 in the rest, with `k` from 1 to
`n`. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the scores in another order give the same |
| P3 | each score `v` made `100000 - v`, the order reversed, gives the same |
| P4 | every score doubled doubles the answer |
| P5 | one more score never raises the answer, and one more student chosen never lowers it |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 354595846,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum. The counts arm's first version counted
over every value up to 10^5, the constraints' bound, and its 100,001
steps a call made one run of the differential under `karac __mir-run`
take over nine minutes; it now counts over the scores' own range, and
the run takes 15 s.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. The edits
were chosen so that no arm is left with no window and answers `i64.MAX`,
which the checksum and P4's doubling would overflow: the start loop one
short, the deque's window never full, and the counts arm dropping
repeated scores are such edits.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the scores reversed in place of sorted | P1 1274, P2 1173, P3 1340, P5 1023, P6 5096 |
| M2 | ★: each run's spread taken to the highest score of all | P1 608, P3 938, P5 117, P6 2432 |
| M3 | zip: the largest spread taken in place of the least | P1 954, P5 170, P6 954 |
| M4 | zip: each run's last score taken half as far along | P1 1310, P6 1310 |
| M5 | counts: each score read back as half its value | P1 1290, P3 687, P4 707, P6 1290 |
| M6 | counts: each run's spread taken from the lowest score of all | P1 607, P3 938, P5 124, P6 607 |
| M7 | deque: the newest score dropped from the back in place of the oldest from the front | P1 607, P3 938, P5 124, P6 607 |
| M8 | deque: the last window's spread kept in place of the least | P1 608, P3 938, P5 117, P6 608 |
| M9 | solution: each window's spread taken from its middle | P1 1308, P3 725, P6 1308 |
| M10 | solution: windows half as wide, rounded up | P1 1310, P6 1310 |

## Benchmarks

The bench draws ten arrays of 1000 scores from 0 to 10^5 once, and makes
20000 calls of the ★ arm, each on the array and with the `k` the
checksum so far picks. Every language copies and sorts the scores on
each call: Kāra's `sort`, Rust's `sort`, C's `qsort`, Go's `slices.Sort`
and Python's `sorted`. Every implementation prints `20000 calls:
checksum 900536316`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.19 s against Rust's 0.41 s (0.31 s with
overflow checks on), C's 1.8 s and Go's 1.4 s; Python takes 3.3 s.
