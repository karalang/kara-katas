# 3105. Longest Strictly Increasing or Strictly Decreasing Subarray

You are given an array of integers `nums`. Return *the length of the
**longest** subarray of* `nums` *which is either **strictly
increasing** or **strictly decreasing***.

```
nums = [1,4,3,3,2]  ->  2
nums = [3,3,3,3]    ->  1
nums = [3,2,1]      ->  3
```

**Constraints:** `1 <= nums.length <= 50`; `1 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `monotonic.kara` ★ | one pass keeping the lengths of the strictly rising and strictly falling runs that end at each value: a rise extends the first and resets the second to 1, a fall the other way, an equal pair resets both. O(n) |
| `monotonic_brute.kara` | every subarray checked with `windows(2)` and `all`: strictly rising when every pair rises, strictly falling when every pair falls. O(n^3) |
| `monotonic_signs.kara` | each neighbouring pair reduced to the `signum` of its step; the answer is one more than the longest run of one non-zero sign. O(n) |
| `monotonic_tables.kara` | two tables, the longest rising and falling run ending at each place, and the largest entry of either through `chain` and `max`. O(n) |
| `monotonic_solution.kara` | a Rust solution as LeetCode's Rust users write it: `inc` and `dec` walked over `windows(2)` with a `match` on `cmp` and `Ordering`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 300
values rising in runs of 30 with a drop between, and a saw of rises of
10 and falls of 15; then 5000 random arrays of 1 to 50 values from 1 to
50, the lengths summed and a checksum. `monotonic.py` mirrors the ★
arm, and its output is byte-identical.

```
2 1 3
30 16
5000 random arrays: length sum 19078, checksum 342126432
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray taken, kept when each of its values is
above the one before, or each below, and the longest kept. It draws
2000 random arrays of 1 to 10 values from 1 to 6, all before any arm
answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the array reversed: the same length |
| P3 | every value negated: the same length |
| P4 | between 1 and n |
| P5 | the last value written again: the same length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 4858: checksum
736870076, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `all` over each
slice's neighbours both ways, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a rise resetting the falling run to 0 | P1 211, P2 414, P3 421, P6 211 |
| M2 | ★: an equal pair counted as a fall | P1 562, P2 611, P3 611, P5 846, P6 562 |
| M3 | brute: a rise allowed to stay level | P1 597, P2 611, P3 611, P5 854, P6 597 |
| M4 | brute: no subarray reaching the last value | P1 607, P2 383, P4 181, P5 607, P6 607 |
| M5 | signs: a change of sign not ending the run | P1 1355, P6 1355 |
| M6 | signs: the steps counted, not the values | P1 1777, P6 1777 |
| M7 | tables: a rise counted twice | P1 1259, P2 1057, P3 1057, P4 163, P6 1259 |
| M8 | tables: a fall by one not counted | P1 364, P2 721, P3 721, P6 364 |
| M9 | solution: an equal pair counted as a rise | P1 597, P2 611, P3 611, P5 854, P6 597 |
| M10 | solution: only rises measured | P1 536, P2 1057, P3 1057, P6 536 |

## Benchmarks

The statement stops at 50 values; the bench runs the ★ arm on 12
walks of 1000000 values, walk r stepping up with chance (50 + r) in
100, level one time in 20 and down otherwise, all built first, in all
five languages, every answer folded into the checksum. Every
implementation prints `12 walks of 1000000 values: checksum
282347320`.

BENCHTAB

## Verification

All five arms print the same output as `monotonic.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written.
The harness first ran 3000-value long cases and 20000 random arrays;
the brute arm took 0.8 s for that under `karac run`, but under `karac
__mir-run`, which builds the `windows(2)` of every subarray it
checks, the run was stopped unfinished after 10 minutes, and with only
200 random arrays it took 9 minutes 43 seconds. The long cases became
300 values and the random arrays 5000, and the interpreter lane takes
the brute arm about 20 seconds.

LeetCode's Rust template took 23 `karac fix` edits in one run, the glue
included: `use std::cmp::Ordering;` was deleted (it is in the prelude);
`struct Solution {}` was added; `Vec<..>` became `Vec[..]`; `let (mut
inc, mut dec, mut ans) = (1, 1, 1)` became `let mut (inc, dec, ans) =
(1i32, 1i32, 1i32)`, the literals typed for the `i32` answer; the `&`
on `cmp`'s argument was dropped; `Ordering::` became `Ordering.` in the
three arms; and in the glue `&Vec<i64>` became `ref Vec[i64]`, the
closure's `|&x|` became `|x|`, `Solution::` became `Solution.` and the
`as i64` on the `i32` answer was dropped.
