# 3097. Shortest Subarray With OR at Least K II

You are given an array `nums` of **non-negative** integers and an
integer `k`.

An array is called **special** if the bitwise `OR` of all of its
elements is **at least** `k`.

Return *the length of the **shortest special non-empty subarray** of*
`nums`, *or return* `-1` *if no special subarray exists*.

```
nums = [1,2,3], k = 2   ->  1
nums = [2,1,8], k = 10  ->  3
nums = [1,2],   k = 0   ->  1
```

**Constraints:** `1 <= nums.length <= 2 * 10^5`; `0 <= nums[i] <=
10^9`; `0 <= k <= 10^9`.

## Approaches

The statement is 3095's with the bounds raised, so the quadratic
readings are out. Growing a subarray can only set more bits, so its OR
never falls, and the subarrays ending at one place have at most 31
distinct ORs; every arm here leans on one of those two facts.

| file | mechanism |
|---|---|
| `special.kara` ★ | `ors[i]` holds the OR of `nums[i..=j]`, updated in place: moving j on, the new value is ORed into `ors[i]` walking left, and the walk stops at the first `ors[i]` that already holds all its bits, since every one further left holds that one's bits too. Each `ors[i]` gains a bit at most 30 times. O(30 n) |
| `special_window.kara` | a sliding window with a count per bit in a `Vec`, its OR rebuilt from the counts; it grows on the right and gives up values on the left while its OR still reaches k. O(30 n) |
| `special_sparse.kara` | a sparse table of ORs over blocks of 2^p values, a range's OR two overlapping blocks ORed; from each start, a binary search for the first end whose OR reaches k. O(n log n) |
| `special_ends.kara` | the distinct ORs ending at each place, newest start first, each kept with the latest start that gives it; moving right, all are ORed with the new value and a run of equal ones keeps its first, and the first that reaches k gives a length. O(31 n) |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: a sliding window with bit counts in `[0; 32]`, the window's OR kept in `s` and a bit cleared with `^=` when its count falls to 0, the best length kept from `i32::MAX`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 200000
values each holding each of 30 bits with chance 1/32, for k = 2^30 - 1
and k = 2^29 + 2^28; then 20000 random arrays of 1 to 50 values, each
holding each of 15 bits with chance 1/8, each with k below 2^15, the
lengths summed and a checksum. `special.py` mirrors the ★ arm, and its
output is byte-identical.

```
1 3 1
34 1
20000 random arrays: length sum 32909, checksum 20364401
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray `nums[i..=j]` taken, its OR folded from
scratch, and the shortest whose OR reaches k kept, -1 when none does.
It draws 2000 random arrays of 1 to 12 values, each holding each of 10
bits with chance 1/4, each with k below 2^10, all before any arm
answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the array reversed: the same length |
| P3 | -1 exactly when the OR of the whole array is below k |
| P4 | k appended to the array: 1 |
| P5 | every value and k moved up 19 bits: the same length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 1767: checksum
82211300, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `reduce` over
every slice, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a single value equal to k not taken | P1 1, P4 846, P6 1 |
| M2 | ★: the walk left stops before the first value | P1 85, P2 127, P3 59, P6 85 |
| M3 | window: a window of one value never tried | P1 1155, P3 37, P4 2000, P6 1155 |
| M4 | window: bit 0 never given up on the left | P1 2, P2 3, P5 2, P6 2 |
| M5 | sparse: the search stepping below a good end | P1 175, P2 156, P6 175 |
| M6 | sparse: a start skipped when its rest only equals k | P1 2, P2 2, P3 1, P4 845, P6 2 |
| M7 | ends: the earliest start reaching k taken | P1 791, P2 984, P4 1367, P6 791 |
| M8 | ends: older ORs not grown by the new value | P1 373, P3 373, P6 373 |
| M9 | solution: a bit set again where it should be cleared | P1 373, P6 373 |
| M10 | solution: a window equal to k not shrunk | P1 4, P3 1, P4 846, P6 4 |

## Benchmarks

The bench runs the ★ arm at the statement's size. It builds 8 arrays of
200000 values, each value holding one of 30 bits and a second with
chance 1/4, all first, then answers array i with k = 2^30 - 1 - 1000 i,
in all five languages, every answer folded into the checksum. Every
implementation prints `8 arrays of 200000 values: checksum 819499446`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as
written.

LeetCode's Rust template took 14 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<i32>` and `Vec<i64>`
became `Vec[i32]` and `Vec[i64]`; `i32::MAX` became `i32.MAX` twice;
`&&` became `and`; in the glue `&Vec<i64>` became `ref Vec[i64]`, the
closure's `|&x|` became `|x|`, `Solution::` became `Solution.` and the
`as i64` on the `i32` answer was dropped. The `[0; 32]` count array
stayed as written: in Kāra it is a fixed `Array`.
