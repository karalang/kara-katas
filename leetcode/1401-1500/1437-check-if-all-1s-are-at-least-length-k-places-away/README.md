# 1437. Check If All 1's Are at Least Length K Places Away

Given a binary array `nums` and an integer `k`, return `true` if
every pair of 1s has at least `k` zeros between them.

```
nums = [1,0,0,0,1,0,0,1], k = 2  ->  true
nums = [1,0,0,1,0,1],     k = 2  ->  false
nums = [1,1,1,1,1],       k = 0  ->  true
nums = [0,1,0,1],         k = 1  ->  true
```

**Constraints:** `1 <= nums.length <= 10^5`, `nums[i]` is 0 or 1,
`0 <= k <= nums.length`.

Each arm is `fn k_length_apart(nums: Vec[i32], k: i32) -> bool` (the
solution arm as `Solution.k_length_apart`).

## Approaches

| file | mechanism |
|---|---|
| `k_length_apart.kara` ★ | one pass remembering the last 1's index; a 1 too close to it fails. O(n) |
| `k_length_apart_solution.kara` | the Solution template's arm: positions of the 1s collected by `filter`, consecutive gaps checked with `windows(2).into_iter().all(...)`. O(n) |
| `k_length_apart_brute.kara` | every pair of 1s checked directly. O(n^2) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's four
examples, a single 1, and no 1s at all (`true false true true true
true`); 100000 numbers with a 1 every tenth place at `k = 9`
(`100000 numbers: true`); and 2000 random cases of 1 to 40 numbers
(a 1 with probability 1/3, `k` from 0 to 5) (`2000 random cases: 634
true, checksum 714759389`). The brute arm prints the same first and
third lines, but its big line runs the first 2000 of the pattern
(`first 2000 of 100000 numbers: true`). `k_length_apart.py` mirrors
the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: every ordered pair of distinct 1s, gap measured
either way round. 1500 random cases of 1 to 14 numbers, `k` from 0
to 5.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | `k = 0` always holds |
| P3 | holding at `k + 1` implies holding at `k` |
| P4 | reading the array backwards changes nothing |
| P5 | trailing zeros change nothing |
| P6 | the ★ arm's answer |

All 12,000 checks pass: `1500 cases: checksum 297516954, 12000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 100000 numbers with a 1
every hundredth place, `k = 99` — always true, so every round scans
in full (a random-density bench exits early on the first close pair
and measures generation, not the scan). Every implementation prints
`200 rounds of 100000 numbers: checksum 379725857`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
