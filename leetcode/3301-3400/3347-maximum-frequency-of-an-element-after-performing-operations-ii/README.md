# 3347. Maximum Frequency of an Element After Performing Operations II

You are given an integer array `nums` and two integers `k` and
`numOperations`. You must perform `numOperations` operations, each on
an index not chosen before, adding to `nums[i]` any integer in `[-k,
k]`. Return the highest frequency any element can have afterwards.

```
nums = [1,4,5],      k = 1, numOperations = 2  ->  2
nums = [5,11,20,20], k = 5, numOperations = 1  ->  2
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`,
`0 <= k <= 10^9`, `0 <= numOperations <= nums.length`.

A target `x` gets every value already equal to it for free and every
other value within `k` of it for one operation each, so it reaches
`min(values in [x - k, x + k], count of x + numOperations)`. Unlike
3346, the values are too large to try every target in turn.

## Approaches

| file | mechanism |
|---|---|
| `frequency.kara` ★ | sorted, with binary search over a few targets: for each distinct value `v`, the targets `v - k`, `v` and `v + k`, since the best target no value holds can be slid until its reach starts at a value; `partition_point` counts the values in reach and those equal to the target. O(n log n) |
| `frequency_window.kara` | sorted, with two pointers: each distinct value as a target, its reach bounded by two pointers that only move up, and a sliding window of span `2k` for the targets no value holds, capped by `numOperations`. O(n log n) |
| `frequency_sweep.kara` | a sweep over the number line: a `SortedMap` of +1 at `v - k` and -1 at `v + k + 1` for each value, an entry at each value itself, and a `Map` of counts read with `get(..).cloned().unwrap_or(0)`, walked in key order. O(n log n) |
| `frequency_runs.kara` | over runs of equal values: a `Vec` of `struct Run { value, count }` built from the sorted values, prefix sums over the counts, and three pointers, two bounding each run's reach and one keeping a span of `2k`. O(n log n) |
| `frequency_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` of counts and a `BTreeMap<i64, i32>` of changes over `x as i64 - k as i64` and `x as i64 + k as i64 + 1`, swept with `for (&x, &d) in diff.iter()` and the count looked up by `x as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (one value, no operations, a `k` of 0, and values at 1, 5 * 10^8
and 10^9 with `k` of 5 * 10^8), on one line; then 10^5 values up to
10^9, the constraints' most, with `k` of 10^6 and 500 operations,
20000 values up to 10^9 with `k` of 10^9, the most, and every one an
operation, the same with `k` of 0, and 10^5 values from 1 to 50 with
`k` of 3; then 2000 random arrays of 1 to 40 values up to a top of 1 to
9 times a power of ten up to 10^8, with `k` up to the top and 0 to `n`
operations, folded into a sum and a checksum. `frequency.py` mirrors
the ★ arm, and its output is byte-identical.

```
[2, 2, 1, 2, 3, 3]
[414, 20000, 1, 14204]
2000 random arrays: sum 21696, checksum 878357564
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to perform the operations, each index either
left alone or, while operations remain, given one of the `2k + 1`
amounts from `-k` to `k`, by recursion over the indices, and the
highest count of any value in each array that results. It draws 2000
random arrays of 1 to 5 values from 1 to a top of 1 to 8, with `k` from
0 to 2 and 0 to `n` operations, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the count of the most frequent value and 1, at most that count plus `numOperations`, and at most `n` |
| P3 | every value raised by 1000: the same answer |
| P4 | the values in reverse order: the same answer |
| P5 | one more operation, up to `n`: the same answer or one more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 4492: checksum 373052660, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, every choice over `itertools.product` of `None` and
the amounts, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the values themselves tried as targets | P1 46, P6 46 |
| M2 | ★: a value exactly `k` below the target left out of its reach | P1 833, P2 703, P6 833 |
| M3 | window: the span held to `k` rather than `2k` | P1 46, P6 46 |
| M4 | window: a value as target counted as one copy of it | P1 476, P2 349, P6 476 |
| M5 | sweep: no entry at the values themselves | P1 459, P2 387, P6 459 |
| M6 | sweep: a value's reach ending one short | P1 833, P2 703, P6 833 |
| M7 | runs: a target no value holds given one operation too many | P1 44, P6 44 |
| M8 | runs: the span reaching one past `2k` | P1 168, P6 168 |
| M9 | solution: the values already at the target not counted | P1 1108, P2 889, P6 1108 |
| M10 | solution: a value's reach starting one late | P1 841, P2 703, P6 841 |

## Benchmarks

The bench runs the ★ arm on 20 arrays of 100000 values, the
constraints' most, all drawn before any is answered: values up to a top
of 10^3 to 10^9, `k` up to 10^6, and up to 100000 operations, in all
five languages. Every implementation prints `20 arrays of 100000
values: sum 587088, checksum 11353525`. Rust uses `partition_point`, Go
`sort.Search`, and C binary searches of its own.

BENCHTAB

## Verification

All five arms print the same output as `frequency.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and window arms checked clean as written: `partition_point` with
a closure on each side of a target, `for x in [v - k, v, v + k]` over
an array literal, and a pointer advanced by `while sorted[right] -
sorted[left] > 2 * k`. The window arm here is 3346's, as `karac fix`
left it there. The other two of my own each took machine fixes. In the
sweep arm, `count.get(x).copied()` drew E0236, Kāra's `Option` naming
that `cloned()`, and `karac fix` applied it; `*change.entry(v -
k).or_insert(0) += 1` on a `SortedMap` passed. In the runs arm, `let
(mut low, mut high, mut start) = (0, 0, 0);` drew E0001 three times,
and `karac fix` made it `let mut (low, high, start) = ..`; and `match
runs.last_mut() { Some(run) if run.value == v => run.count += 1, _ =>
runs.push(..) }` drew E0236, since `Vec` has no `last_mut`, and `karac
fix` rewrote it as an `if` on `runs.len() > 0 and runs[runs.len() -
1].value == v` writing through the index, its `else` written on one
line around the multi-line `Run { .. }` literal.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 33 fixes; a second run found nothing left. `use
std::collections::{BTreeMap, HashMap};` gave way to `struct Solution
{}`; `HashMap` and `BTreeMap` became `Map` and `SortedMap`, in the
types and in `::new()`; `for &x in &nums` became `for x in ref nums`;
`diff.entry(x as i64)` lost its cast, while `x as i64 - k as i64` and
`x as i64 + k as i64 + 1` kept theirs; `let mut ans = 0;` and `let mut
s = 0;` were annotated `: i32`; `for (&x, &d)` lost its `&`s;
`*cnt.get(&(x as i32)).unwrap_or(&0)` became `*cnt.get(x as i32).unwrap_or(0)`;
and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its
`&`, `Solution::` became `Solution.` and the closing `as i64` was
dropped. `x as i32` on a key past `i32.MAX`, as `x + k + 1` can be,
wraps in Kāra as in Rust, so the lookup misses as it does there.
