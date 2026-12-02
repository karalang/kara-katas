# 2972. Count the Number of Incremovable Subarrays II

You are given a **0-indexed** array of **positive** integers `nums`.

A subarray of `nums` is called **incremovable** if `nums` becomes
**strictly increasing** on removing the subarray. For example, the
subarray `[3, 4]` is an incremovable subarray of `[5, 3, 4, 6, 7]`
because removing this subarray changes the array `[5, 3, 4, 6, 7]` to
`[5, 6, 7]` which is strictly increasing.

Return *the total number of **incremovable** subarrays of* `nums`.

**Note** that an empty array is considered strictly increasing.

A **subarray** is a contiguous non-empty sequence of elements within
an array.

```
nums = [1, 2, 3, 4]  ->  10
nums = [6, 5, 7, 8]  ->  7
nums = [8, 7, 6, 6]  ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

This is [2970](../2970-count-the-number-of-incremovable-subarrays-i/)
with 2000 times as many numbers, so only the ways that never try each
subarray survive: 2970's ends and search arms come back here as ★ and
the search arm, joined by two that work from the suffix side.

## Approaches

| file | mechanism |
|---|---|
| `removable.kara` ★ | two pointers: the longest rising prefix bounds the kept prefix, the rising suffix bounds the kept suffix, and for each kept prefix the first suffix start above its last number only moves right as the prefix grows. O(n) |
| `removable_search.kara` | the rising suffix found once, and for each kept prefix the first suffix place above its last number found by `partition_point` on the suffix's slice. O(n log n) |
| `removable_back.kara` | two pointers from the suffix side: for each kept suffix, from the empty one leftward, the longest kept prefix ending below its first number, a bound that only falls as the suffix grows. O(n) |
| `removable_prefix.kara` | the rising prefix found once, and for each kept suffix start how many prefix numbers stay below it found by `partition_point` on the prefix's slice. O(n log n) |
| `removable_solution.kara` | a Rust solution as LeetCode's Rust users write it: an early `return (n * (n + 1) / 2) as i64`, the prefix's end shadowed as `let mut i = i as i64` so it can fall to -1, and read back as `nums[i as usize]`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, rising, drawn up to 10^9, and rising with one
dent; then a total and a checksum over 20000 random cases of 1 to 60
numbers, two thirds drawn up to 5, 20 or 10^9 and a third rising by 1
to 3 with one place pushed down. `removable.py` mirrors the ★ arm and
its output is byte-identical.

```
10 7 3
5000050000 6 1681796761
20000 random cases: 1696457 subarrays, checksum 109985628
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every non-empty subarray taken out in turn, what is
left gathered into a new list, and the subarray counted when that list
rises strictly, an empty list rising. It draws 2000 random cases of 1
to 10 numbers, two thirds drawn up to 4, 10 or 30 and a third rising by
1 to 3 with one place pushed down, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed and each x made 100 - x: the same count |
| P3 | every number plus 7: the same count |
| P4 | every number doubled: the same count |
| P5 | from 1, the whole array, to n(n + 1)/2, reached whenever the numbers rise |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 13442 subarrays: checksum
139437143, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a suffix start level with the prefix's end allowed | P1 471, P5 23, P6 471 |
| M2 | ★: the empty suffix never counted | P1 1559, P2 971, P6 1559 |
| M3 | search: a suffix start level with the prefix's end allowed | P1 471, P5 23, P6 471 |
| M4 | search: a level step allowed in the kept prefix | P1 205, P2 329, P5 37, P6 205 |
| M5 | back: a prefix end level with the suffix start kept | P1 471, P5 23, P6 471 |
| M6 | back: one prefix short with the empty suffix | P1 1559, P6 1559 |
| M7 | prefix: a prefix number level with the suffix start counted | P1 471, P5 23, P6 471 |
| M8 | prefix: the rising prefix's last number left out | P1 546, P2 679, P6 546 |
| M9 | solution: a prefix end level with the suffix start kept | P1 471, P5 23, P6 471 |
| M10 | solution: each kept suffix one prefix short | P1 1559, P2 971, P6 1559 |

## Benchmarks

The bench draws 200 lists of 10^5 numbers, LeetCode's most, rising by 1
to 3 with one place pushed down, so that the prefix and suffix are both
long, all first, then answers each 5 times by the ★ arm in all five
languages, every count folded into the checksum. Every implementation
prints `200 lists of 100000 numbers, 5 rounds: checksum 561838772`.

BENCHTAB

## Verification

All five arms print the same output as `removable.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`let prefix = nums[0..a + 1];` held as a slice for `partition_point`,
and the back arm's `loop` that leaves by `break` once the suffix stops
rising.

LeetCode's Rust template took 16 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<i32>`
became `Vec[i32]`; the two `&&` and the `||` became `and` and `or`; the
widening `as i64`s on `(n * (n + 1) / 2)`, `(i + 2)` and the shadowing
`i as i64` went, leaving `return (n * (n + 1) / 2);` with its
parentheses and `let mut i = i;`, a shadow that now only rebinds; the
`&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took `.`,
and `|&x|` lost its `&`. `nums[i as usize]` and the `loop` passed as
written.
