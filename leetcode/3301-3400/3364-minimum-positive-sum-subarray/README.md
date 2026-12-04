# 3364. Minimum Positive Sum Subarray

You are given an integer array `nums` and two integers `l` and `r`.
Return the least sum above 0 of a subarray whose length is from `l` to
`r`, or -1 if no such subarray has a sum above 0.

```
nums = [3,-2,1,4],  l = 2, r = 3  ->  1
nums = [-2,2,-3,1], l = 2, r = 3  ->  -1
nums = [1,2,3,4],   l = 2, r = 4  ->  3
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= l <= r <=
nums.length`, `-1000 <= nums[i] <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `positive.kara` ★ | prefix sums, so every subarray's sum is one difference; each start tried with each length from `l` to `r` that fits, and the least sum above 0 kept. O(n (r - l)) |
| `positive_windows.kara` | one chain: for each length from `l` to `r`, every window of that length by `windows`, summed, the sums above 0 kept, all of them joined by `flat_map` and the least taken with `min().unwrap_or(-1)`. O(n r (r - l)) |
| `positive_slide.kara` | for each length from `l` to `r`, one window slid along the array, a value let in on the right and the oldest let out on the left, its sum kept as it goes; the best held in an `Option` and updated through a `match` with a guarded arm. O(n (r - l)) |
| `positive_sorted.kara` | prefix sums swept from the left, the prefixes that may start a subarray ending here, `l` to `r` back, kept as counts in a `SortedMap`; the least sum above 0 ending here comes from the largest such prefix below the one here, read with `range(..).next_back()`. O(n log r) |
| `positive_solution.kara` | a Rust solution as LeetCode's Rust users write it: every start, a running sum out to every end, the length `(j - i + 1) as i32` checked against `l` and `r`, and the answer from `i32::MAX` with -1 when it never moved; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one value, all below 0, and a 1 found only as two values
together), on one line; then 100 values, the constraints' most (every
value 1000 with `l = r = 100`; random values from -1000 to 1000 with
`l = 1`, `r = 100`; and random values with `l = 40`, `r = 60`), on one
line; then 2000 random arrays of 1 to 30 values from `-top` to `top`, a
top of 0 to 20, with `l` and `r` drawn from 1 to the length, folded into
a sum and a checksum. `positive.py` mirrors the ★ arm, and its output is
byte-identical.

```
[1, -1, 3, 5, -1, 1]
[100000, 3, 14]
2000 random arrays: sum 4660, checksum 312074241
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray, taken as a slice from each start to
each end, kept when its length is from `l` to `r` and its sum, added up
value by value, is above 0; the least such sum, or -1. It draws 2000
random arrays of 1 to 10 values from `-top` to `top`, a top of 0 to 10,
with `l` and `r` drawn from 1 to the length, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1, or from 1 to the sum of the values above 0 |
| P3 | the array reversed: the same answer |
| P4 | `l = 1` and `r = n`: an answer no greater, and -1 only if it was |
| P5 | every value doubled: twice the answer, or -1 when it was |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 2683: checksum 92733913, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, the same slices, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a sum of 0 taken as above 0 | P1 936, P2 936, P6 936 |
| M2 | ★: the length r never tried | P1 464, P6 464 |
| M3 | windows: a sum of 0 kept | P1 936, P2 936, P6 936 |
| M4 | windows: the largest sum taken, not the least | P1 962, P4 487, P6 962 |
| M5 | slide: the first value let out of the window a step late | P1 559, P3 715, P6 559 |
| M6 | slide: the larger sum kept, not the smaller | P1 962, P4 487, P6 962 |
| M7 | sorted: a start whose prefix equals the one here allowed | P1 936, P2 936, P6 936 |
| M8 | sorted: a start let out of the map a step late | P1 68, P3 50, P6 68 |
| M9 | solution: the length r never counted | P1 464, P6 464 |
| M10 | solution: every length read one short | P1 713, P6 713 |

## Benchmarks

The bench runs the ★ arm on 100 values from -1000 to 1000, the
constraints' most, drawn once; then 10000 rounds, the k-th setting one
value and answering with `l = 1 + k % 20` and `r = 100 - k % 30`, in all
five languages. Every implementation prints `10000 rounds over 100
values: sum 21167, checksum 30074443`. Each call builds its prefix sums
afresh, as the ★ arm does; C mallocs and frees its own.

BENCHTAB

## Verification

All five arms print the same output as `positive.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Two arms of my own checked clean as written: prefix sums in a
`Vec.filled(n + 1, 0)`, `for length in l..r + 1` with a `break`, an
`Option[i64]` best set by `best = Some(match best { Some(b) if b <= sum
=> b, _ => sum })`, and `best.unwrap_or(-1)`. The windows arm, written
with `.collect::<Vec<i64>>()` inside the `flat_map` closure, drew E0001,
Kāra having no turbofish; `karac fix` reported 4 fixes, writing
`Vec[i64].from_iter(nums.windows(length).into_iter().map(..).filter(..))`
and appending `.into_iter()` to it, the closure's `Vec` not being an
`Iterator`. The sorted arm, written with Rust's
`starts.range(..prefix[end]).next_back()`, drew E0202, Kāra's `range`
taking both ends; `karac fix` wrote `range(i64.MIN, prefix[end])`, and
`next_back()`, `*starts.entry(..).or_insert(0) += 1` and `starts[gone]
-= 1` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; both `i32::MAX` became
`i32.MAX`; `let mut s = 0;` was given `: i32`; both `&&` became `and`;
and in the glue `&Vec<i64>` became `ref`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`(j - i + 1) as i32`, `ans.min(s)` and `l as i32`
passed as written.
