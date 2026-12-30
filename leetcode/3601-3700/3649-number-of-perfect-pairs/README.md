# 3649. Number of Perfect Pairs

Given an integer array `nums`, count pairs
`(i, j)`, `i < j`, that are perfect:
`min(|a-b|, |a+b|) <= min(|a|, |b|)` and
`max(|a-b|, |a+b|) >= max(|a|, |b|)` where
`a = nums[i]`, `b = nums[j]`.

```
[0,1,2,3] -> 2
[-3,2,-1,4] -> 4
[1,10,100,1000] -> 0
```

**Constraints:** `2 <= n <= 10^5`,
`|nums[i]| <= 10^9`. Answer up to
`n(n-1)/2`, fits `i64`. Signature
`fn perfect_pairs(nums: ref Vec[i64]) -> i64`
(solution arm `Solution.perfect_pairs`,
brute `perfect_pairs_brute`).

With magnitudes `x <= y` the conditions
reduce to `y <= 2x`: the second always
holds, the first is `y - x <= x`. Two
zeros pair; zero with nonzero does not.

## Approaches

| file | mechanism |
|---|---|
| `perfect_pairs.kara` star | sort magnitudes, sliding right pointer |
| `perfect_pairs_solution.kara` | sort magnitudes, `partition_point` binary search per index |
| `perfect_pairs_brute.kara` | literal definition over all pairs, O(n^2) |
| `differential.kara` | arms vs SortedMap frequency oracle over distinct magnitudes, exhaustive -3..3 length-4, sign/scaling invariance |

Probing: `abs`, `sort`, `partition_point`
closure, SortedMap get/insert idioms as
written. No gaps (classification: none).

Harness first line:
`2 4 0 1 0 1 1 1 0 2 2 3 3 0 4 6 8 9 11`;
big checksum `135513832`; 1000 random
(seed 3649) checksum `79130838`.
`perfect_pairs.py` mirror byte-identical.

## Differential

Oracle counts by distinct magnitude
frequencies in a SortedMap -- no sliding
pointer, no binary search, no pair scan.
Checks: 1000 random, 125 constructed,
exhaustive small, examples, invariance.
Result line filled after verification:
`1000 cases: checksum 79130838, 11981 checks over 3 arms: 0 failures`.

## Benchmarks

20 cases, n=20000 LCG signed values,
sort magnitudes + two pointers, sink
folded. Sink verified kara/rust/c/python;
Go untested (no toolchain).

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-1.9, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 13 ms |
| Rust (`rustc -O`) | 18 ms |
| Rust (`rustc -O`, overflow-checks) | 18 ms |
| C (`clang -O3`) | 64 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.43 s |
