# 2996. Smallest Missing Integer Greater Than Sequential Prefix Sum

You are given a **0-indexed** array of integers `nums`.

A prefix `nums[0..i]` is **sequential** if, for all `1 <= j <= i`,
`nums[j] = nums[j - 1] + 1`. In particular, the prefix consisting only
of `nums[0]` is **sequential**.

Return *the **smallest** integer* `x` *missing from* `nums` *such that*
`x` *is greater than or equal to the sum of the **longest** sequential
prefix.*

```
nums = [1, 2, 3, 2, 5]            ->  6
nums = [3, 4, 5, 1, 12, 14, 13]   ->  15
```

**Constraints:** `1 <= nums.length <= 50`; `1 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `missing.kara` ★ | the run walked while each number is one more than the one before, summed as it goes; the numbers marked in a `[false; 51]` table, and the first unmarked one from the sum up, every number past 50 unmarked. O(n) |
| `missing_set.kara` | the run's length found first and its sum taken by `iter().take(len).sum()`; the numbers gathered in a `Set[i64]`, and the sum raised while the set holds it. O(n) |
| `missing_sorted.kara` | the run summed in a `for` that breaks, then a sorted copy walked: a number equal to the candidate moves it one on, and the walk stops at the first number past it. O(n log n) |
| `missing_windows.kara` | the run's length as `windows(2)` with `take_while(..).count()` plus one, its sum by `take`, and the answer `(sum..).find(\|x\| not nums.contains(x))` over an open range. O(n^2) |
| `missing_solution.kara` | a Rust solution as LeetCode's Rust users write it: the run summed in a `for` that breaks, the numbers moved into a `HashSet<i32>` by `into_iter().collect()`, and the sum raised while `set.contains(&sum)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 50 numbers,
LeetCode's most, 1 to 50 in order, and then with the 1 and the 50
swapped; then the answers' sum and a checksum over 20000 random lists
of 1 to 50 numbers up to 50, each a sequential run of random start and
length followed by random numbers. `missing.py` mirrors the ★ arm and
its output is byte-identical.

```
6 15
1275 51
20000 random lists: answers 4978062, checksum 815845233
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every i asked whether `nums[j] == nums[j - 1] + 1` for
every j from 1 to i, the longest such prefix summed, and the first x
from that sum up that no place of `nums` holds. It draws 2000 random
lists of 1 to 12 numbers up to 12, each a sequential run of random
start and length then random numbers, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers after the first that breaks the run reversed: the same answer |
| P3 | a copy of the first number appended: the same answer |
| P4 | the answer is missing from `nums`, at least the run's sum, and every number from that sum up to it is in `nums` |
| P5 | the answer appended, when it is at most 50 as the constraints ask: a larger answer |
| P6 | each arm agrees with at least three of the other four |

P5 holds to the constraints because ★'s table of 51 does: an appended
answer past 50 would be a number LeetCode never passes, and ★ indexes
its table by every number. The differential prints `2000 lists, answers
42355: checksum 777237348, 60000 checks over 5 arms: 0 failures` under
every lane in Verification, and a Python reading over the same lists
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the run walked two at a time | P1 911, P2 68, P3 9, P4 911, P6 911 |
| M2 | ★: the candidate started one past the sum | P1 1253, P4 1253, P6 1253 |
| M3 | set: the run's sum one number short | P1 1961, P4 1961, P6 1961 |
| M4 | set: the last number never gathered | P1 209, P2 52, P3 209, P4 209, P5 1645, P6 209 |
| M5 | sorted: the copy left unsorted | P1 83, P2 26, P4 83, P5 327, P6 83 |
| M6 | sorted: a number past the candidate moving it too | P1 308, P4 308, P6 308 |
| M7 | windows: the run one number too long | P1 1494, P3 423, P4 1494, P6 1494 |
| M8 | windows: the search started past the sum | P1 1253, P4 1253, P6 1253 |
| M9 | solution: the sum raised two at a time | P1 661, P4 661, P6 661 |
| M10 | solution: a number breaking the run skipped, the sum going on | P1 332, P2 551, P3 125, P4 332, P6 332 |

## Benchmarks

The bench draws 100000 lists of 50 numbers up to 50, LeetCode's most,
each a sequential run then random numbers, all first, then answers each
100 times by the ★ arm in all five languages, every answer folded into
the checksum. Every implementation prints `100000 lists of 50 numbers,
100 rounds: checksum 226531153`.

BENCHTAB

## Verification

All five arms print the same output as `missing.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own checked clean as written: a `[false;
51]` table indexed by an `i64`, `Set[i64]` from `iter().cloned()
.collect()`, and `(sum..).find(..)` over an open range. The windows arm
was written `nums.windows(2).take_while(..)`, as Rust takes it; the
check refused the adaptor on the `Vec` that `windows` returns (E0236), as 2943
learned, and `karac fix` added the `.into_iter()`. The
differential's first P5 appended answers past 50, and ★ stopped at an
index out of bounds in its table of 51: the property now keeps to the
constraints.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashSet` went and `struct
Solution {}` came for the `impl`; the `Vec<i32>` parameter that
`into_iter()` consumes became `own Vec[i32]`; `HashSet<i32>` became
`Set[i32]`; `contains(&sum)` lost its `&`; the `&Vec<i64>` parameter
became `ref Vec[i64]`; `Solution::` took `.`, the `|&x|` lost its `&`,
and the final `as i64` went.
