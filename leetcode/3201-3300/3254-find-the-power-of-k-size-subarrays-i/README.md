# 3254. Find the Power of K-Size Subarrays I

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

**Constraints:** `1 <= n == nums.length <= 500`, `1 <= nums[i] <=
10^5`, `1 <= k <= n`.

## Approaches

A window has a power exactly when each value in it is one more than
the one before, and then the power is its last value.

| file | mechanism |
|---|---|
| `power.kara` ★ | the length of the run of values each one more than the last, ending at each index; the window ending at `i` has a power when that run is at least `k` long. O(n) |
| `power_brute.kara` | every window checked from scratch, pair by pair, stopping at the first pair that does not step up by one. O(n k) |
| `power_windows.kara` | the library's `windows(k)`, each mapped through its own `windows(2)` and `all`. O(n k) |
| `power_breaks.kara` | the last index at which the chain broke; the window starting at `s` has a power when that break is at `s` or before. O(n) |
| `power_solution.kara` | a Rust solution as LeetCode's Rust users write it: a run-length array `f` and a second loop over the window ends; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's three examples and two
more (windows of one, and one window the size of the array), one line
each; 500 values, the constraints' most (1 to 500 with `k = 250`, the
same descending with `k = 2`, and values in random runs with `k` = 1, 5
and 500), each folded to the number of windows with a power and a
checksum; then 3000 random arrays of 1 to 40 values in runs, `k` from 1
to `n`, folded into a checksum. The random runs draw each value from 1
to 100000 and make it one more than the last three times in four.
`power.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 4, -1, -1, -1]
[-1, -1]
[-1, 3, -1, 3, -1]
[5, 1, 9]
[7]
(251, 470448957) (0, 101900259) (500, 826365772) (183, 569630273) (0, 1)
3000 random arrays: 9896 windows with a power, checksum 229224841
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

The differential prints `2000 arrays, 3262 windows with a power:
checksum 898931179, 60000 checks over 5 arms: 0 failures` under every
lane in Verification. A Python reading of the same arrays gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: any rise taken to carry the run on | P1 493, P6 493 |
| M2 | ★: a run exactly k long refused | P1 1085, P3 2000, P6 1085 |
| M3 | brute: a window's first pair never checked | P1 635, P2 381, P6 635 |
| M4 | brute: a window's first value given as its power | P1 566, P2 566, P5 566, P6 566 |
| M5 | windows: any rise taken for a step of one | P1 493, P6 493 |
| M6 | windows: a window's first value given as its power | P1 566, P2 566, P5 566, P6 566 |
| M7 | breaks: a window starting at the break refused | P1 1085, P3 2000, P6 1085 |
| M8 | breaks: every window taken to start one index early | P1 2000, P2 2000, P3 2000, P6 2000 |
| M9 | solution: every run cut at two | P1 291, P6 291 |
| M10 | solution: the first window skipped | P1 2000, P2 2000, P3 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 16000 arrays of 500 values in random runs,
the constraints' most length, each with `k` from 1 to 8, all drawn
before any is answered, in all five languages. Every implementation
prints `16000 arrays of 500 values: 3574925 windows with a power,
checksum 720560058`.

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

All four arms of my own checked clean as written: an `if` expression as
a `let` right-hand side and as a `push` argument, a `break` out of an
inner `for`, `nums.windows(k).into_iter().map(..)` with a nested
`w.windows(2).into_iter().all(..)` inside the closure (written with the
`.into_iter()` this time, after kata 3250), and `i - k + 1` as an `i64`
that may go negative. In the differential, `answer(..) ==
g.iter().map(..).collect()` was refused with E0238: a comparison does
not fix what `collect` builds, and the message names the fix,
`Vec[i64].from_iter(it)`, which `karac fix` applied. Rust refuses the
same line for the same reason and wants `collect::<Vec<_>>()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 15 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `let k = k as usize` became `as
i64`; `vec![1; n]` and `Vec::new()` became `Vec.filled(n, 1)` and
`Vec.new()`; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|`
lost its `&` and `Solution::` became `Solution.`. The range `k - 1..n`,
the `if` expression inside `push`, and the glue's `.into_iter().map(|v|
v as i64).collect()` passed as written.
