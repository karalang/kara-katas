# 3255. Find the Power of K-Size Subarrays II

You are given an array of integers `nums` of length `n` and a positive
integer `k`. The **power** of an array is defined as: its **maximum**
element if *all* of its elements are **consecutive** and **sorted** in
**ascending** order; -1 otherwise. You need to find the power of all
subarrays of `nums` of size `k`. Return an integer array `results` of
size `n - k + 1`, where `results[i]` is the power of `nums[i..(i + k -
1)]`.

```
nums = [1, 2, 3, 4, 3, 2, 5], k = 3  ->  [3, 4, -1, -1, -1]
nums = [2, 2, 2, 2, 2], k = 4        ->  [-1, -1]
nums = [3, 2, 3, 2, 3, 2], k = 2     ->  [-1, 3, -1, 3, -1]
```

**Constraints:** `1 <= n == nums.length <= 10^5`, `1 <= nums[i] <=
10^6`, `1 <= k <= n`.

This is kata 3254 with arrays up to 100000 long, which rules out the
O(n k) arms there; every arm here is O(n).

## Approaches

A window has a power exactly when each value in it is one more than
the one before, and then the power is its last value.

| file | mechanism |
|---|---|
| `power.kara` ★ | a sliding count of the neighbour pairs inside the window that step up by one, a closure `step(j)` scoring each pair; the window has a power when all `k - 1` of its pairs do. O(n) |
| `power_run.kara` | the run of values each one more than the last, ending at each index, as kata 3254's ★ arm. O(n) |
| `power_breaks.kara` | the last index at which the chain broke, as kata 3254's breaks arm. O(n) |
| `power_reach.kara` | right to left, how far the chain of steps of one reaches from each index; the window starting at `s` has a power when its reach covers `s + k - 1`. O(n) |
| `power_solution.kara` | a Rust solution as LeetCode's Rust users write it: the answer array filled with -1 up front and a running count `cnt` writing the powers in; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's three examples and two
more (windows of one, and one window the size of the array), one line
each; 100000 values, the constraints' most (1 to 100000 with `k =
50000`, the same descending with `k = 2`, and values in random runs with
`k` = 1, 5 and 100000), each folded to the number of windows with a
power and a checksum; then 3000 random arrays of 1 to 40 values in
runs, `k` from 1 to `n`, folded into a checksum. The random runs draw
each value from 1 to 100000 and make it one more than the last three
times in four. `power.py` mirrors the ★ arm, and its output is
byte-identical.

```
[3, 4, -1, -1, -1]
[-1, -1]
[-1, 3, -1, 3, -1]
[5, 1, 9]
[7]
(50001, 308210871) (0, 240707032) (100000, 213841931) (32014, 208792066) (0, 1)
3000 random arrays: 9464 windows with a power, checksum 132274324
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each window is copied and sorted, and its power is its
maximum when the sorted copy equals the window and steps up by one each
time, -1 otherwise. It draws 2000 random arrays of 1 to 12 values from
1 to 12, each value one more than the last half the time and otherwise
drawn afresh, with `k` from 1 to `n`, all before any arm answers.

| | property |
|---|---|
| P1 | the results are the literal reading's |
| P2 | `n - k + 1` results, each -1 or the largest value of its window |
| P3 | `k = 1`: every value is its own power |
| P4 | every value raised by 7: every power raised by 7, every -1 kept |
| P5 | a window with a power: the window one shorter at its right end (from `k = 2` on) has the same power |
| P6 | each arm agrees with at least three of the other four |

The differential is kata 3254's with the arms swapped. It prints `2000
arrays, 3278 windows with a power: checksum 137582245, 60000 checks
over 5 arms: 0 failures` under every
lane in Verification. A Python reading of the same arrays gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the pair entering the window never added | P1 738, P3 1689, P5 315, P6 738 |
| M2 | ★: the first window's first pair not counted | P1 368, P6 368 |
| M3 | run: a fresh run counted from 0 | P1 1095, P3 2000, P6 1095 |
| M4 | run: the first window skipped | P1 2000, P2 2000, P3 2000, P6 2000 |
| M5 | breaks: the break put one index early | P1 624, P2 368, P6 624 |
| M6 | breaks: only a fall taken for a break | P1 487, P6 487 |
| M7 | reach: a step reaching only the next index | P1 281, P6 281 |
| M8 | reach: a reach ending exactly at the window's end refused | P1 1095, P3 2000, P6 1095 |
| M9 | solution: a window's first value given as its power | P1 576, P2 576, P5 576, P6 576 |
| M10 | solution: a run never reset | P1 1162, P2 302, P3 2000, P6 1162 |

## Benchmarks

The bench runs the ★ arm on 64 arrays of 100000 values in random runs,
the constraints' most length, each with `k` from 1 to 8, all drawn
before any is answered, in all five languages. Each language
scores the pairs with a closure or a small function. Every
implementation prints `64 arrays of 100000 values: 2484670 windows with
a power, checksum 92500795`.

BENCHTAB

## Verification

All five arms print the same output as `power.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three of the four arms of my own checked clean as written; two of them
are kata 3254's. The ★ arm was not: I wrote its pair-scoring closure
with a return type, `|j: i64| -> i64 { .. }`, which `karac check`
refused with E0001, explaining that a Kāra closure does not declare its
return type and the type is inferred from the body; `karac fix` removed
the `-> i64`. The reach arm's `(0..n).collect()` into a `Vec[i64]`, `for
i in (0..n - 1).rev()` and a final `(0..n - k + 1).map(..).collect()` as
the function's tail passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 15 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `let k = k as usize` became `as
i64`; `vec![-1; nums.len() - k + 1]` became `Vec.filled(nums.len() - k +
1, -1)`; `&&` became `and`; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&v|` lost its `&` and `Solution::` became `Solution.`. The
index `ans[i + 1 - k]`, the `if` expression assigned to `cnt`, and the
glue's `.into_iter().map(|v| v as i64).collect()` passed as written.
