# 2962. Count Subarrays Where Max Element Appears at Least K Times

You are given an integer array `nums` and a **positive** integer `k`.

Return *the number of subarrays where the **maximum** element of
`nums` appears **at least** `k` times in that subarray.*

A **subarray** is a contiguous sequence of elements within an array.

```
nums = [1, 3, 2, 3, 3], k = 2  ->  6
nums = [1, 4, 2, 1], k = 3     ->  0
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^6`;
`1 <= k <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `maxk.kara` ★ | a sliding window over the whole array's maximum: for each right end the left end moves in while the window still holds k copies, and every start before it gives a subarray ending here. O(n) |
| `maxk_places.kara` | the maximum's places, by `filter` over `0..n`: a subarray holds k copies exactly when it covers k consecutive places, and is counted once, at the last place it covers, as starts times ends. O(n) |
| `maxk_search.kara` | prefix counts of the maximum, and for each right end the starts that still leave k copies found by `partition_point` on the rising counts. O(n log n) |
| `maxk_starts.kara` | two pointers from the start: for each start the end moves on until the window holds k copies, and every end from there to the last gives a subarray. O(n) |
| `maxk_solution.kara` | a Rust solution as LeetCode's Rust users write it: `*nums.iter().max().unwrap()`, a `usize` window and the answer summed from `j as i64`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
numbers, LeetCode's most, up to 10 with k = 1000, and 10^5 equal
numbers with k = 1; then a total and a checksum over 20000 random
cases of 1 to 60 numbers up to 3, 10 or 10^6 with k from 1 to 4.
`maxk.py` mirrors the ★ arm and its output is byte-identical.

```
6 0
4048676669 5000050000
20000 random cases: 4971820 subarrays, checksum 229876721
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the array's maximum found, then every subarray taken
in turn and its copies of that maximum counted. It draws 2000 random
cases of 1 to 12 numbers up to 2, 4 or 100 with k from 1 to 4, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same count |
| P3 | every number plus 5: the same count |
| P4 | k one higher: no more subarrays |
| P5 | at most n(n + 1)/2, and 0 when the maximum is there fewer than k times |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 16534 subarrays: checksum
878302919, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: k sightings of the top not yet enough | P1 968, P6 968 |
| M2 | ★: a start past the right end never counted | P1 503, P6 503 |
| M3 | places: the starts counted up to the first place, not through it | P1 968, P2 710, P6 968 |
| M4 | places: the window after the last place stops one short | P1 968, P2 710, P6 968 |
| M5 | search: a start one sighting short counted | P1 1332, P5 427, P6 1332 |
| M6 | search: the prefix searched one short | P1 503, P6 503 |
| M7 | starts: the ends counted one short | P1 968, P2 710, P6 968 |
| M8 | starts: the scan stops at k - 1 sightings | P1 968, P6 968 |
| M9 | solution: each right end counts one start fewer | P1 2000, P5 1197, P6 2000 |
| M10 | solution: the top taken as the first number | P1 620, P2 512, P5 141, P6 620 |

## Benchmarks

The bench draws 2000 arrays of 1000 numbers up to 50 with k up to 20,
all first, then answers each 5 times by the ★ arm in all five
languages, every count folded into the checksum. Every implementation
prints `2000 arrays of 1000 numbers, 5 rounds: checksum 842682311`.

BENCHTAB

## Verification

All five arms print the same output as `maxk.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`nums.iter().max() ?? 0` for the maximum, the places arm's `filter(|i|
nums[i] == top)` over `0..n` reading `i` as the `i64` it is, and the
search arm's `partition_point(|b| *b <= need)` on a slice of the prefix
counts.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<i32>`
became `Vec[i32]`; `let (mut ans, mut cnt, mut j) = (0i64, 0, 0usize)`
became `let mut (ans, cnt, j) = (0, 0, 0usize)`, the `0i64` losing its
suffix and the `0usize` keeping its; the `&Vec<i64>` parameter became
`ref Vec[i64]`; `Solution::` took `.`, and `|&x|` lost its `&`.
`*nums.iter().max().unwrap()` and `j as i64` passed as written.
