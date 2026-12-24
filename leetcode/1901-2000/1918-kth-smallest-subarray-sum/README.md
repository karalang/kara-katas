# 1918. Kth Smallest Subarray Sum

Given an array `nums` of positive integers and an integer `k`,
return the kth smallest subarray sum, counting duplicate sums as
many times as they occur.

```
nums = [2,1,3],   k = 4  ->  3
nums = [3,3,5,5], k = 7  ->  10
```

**Constraints:** `nums.length >= 1`, `nums[i] >= 1`,
`1 <= k <= nums.length * (nums.length + 1) / 2`. The harness big
line uses 20000 numbers of 1 to 100 with `k = 200000`; the brute
arm's all-sums sort keeps its random cases to 1 to 12 numbers of 1
to 20.

Each arm is `fn kth_smallest_subarray_sum(nums: Vec[i64], k: i64)
-> i64` (the solution arm as `Solution.kth_smallest_subarray_sum`,
taking `own Vec[i64]`; the brute arm as
`kth_smallest_subarray_sum_brute`). Positivity is the load-bearing
fact: extending a subarray only grows its sum, so a sliding window
counts the subarrays with sum at most any candidate in one pass,
and each start's subarrays arrive in sum order as the end extends.

## Approaches

| file | mechanism |
|---|---|
| `kth_smallest_subarray_sum.kara` ★ | binary-search the answer: the kth smallest sum is the least candidate whose sliding-window count of subarrays with sum at most the candidate reaches k. O(n log total) |
| `kth_smallest_subarray_sum_solution.kara` | the Solution template's arm: a k-way merge -- a min-heap `PriorityQueue[(i64, i64, i64)]` of `(sum, start, end)`, one entry per start, popped k times and extended by one end after each pop. O((n + k) log n) |
| `kth_smallest_subarray_sum_brute.kara` | enumerate every subarray sum, sort them all, pick the kth. O(n^2 log n) |
| `differential.kara` | the three arms against the all-sums-sorted oracle, seven more properties |

The star and solution arms print the same 3 lines: LeetCode's two
examples, a single 5, `[2,2]` at k=2, a single 1, `[1,2,3]` at
k=6, and `[4,1]` at k=1 (`3 10 5 2 1 6 1`); 20000 numbers of 1 to
100 at k=200000 (`20000 numbers, k=200000: 520`); and 2000 random
cases of 1 to 12 numbers of 1 to 20 with k anywhere in range
(`2000 random cases: checksum 456612105`).
`kth_smallest_subarray_sum.py` mirrors the ★ arm, and its output
is byte-identical. The brute arm prints the same first line, then
2000 small random cases of the same distribution from its own
seed sequence (`2000 small random cases: checksum 872773153`),
since its all-sums sort cannot take the big line.

## Differential

`differential.kara` holds copies of the three arms and the oracle
enumerating and sorting every subarray sum by hand. 1500 random
cases of 1 to 12 numbers of 1 to 20 with k anywhere in range.
Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the star, solution and brute arms equal the all-sums-sorted oracle |
| P2 | k=1 is the minimum element |
| P3 | k=total (every subarray) is the whole array's sum |
| P4 | the answer straddles k: subarrays with sum at most the answer number at least k, those strictly below number fewer than k |
| P5 | reversing the array changes nothing |
| P6 | the answer is monotone in k, clamped at the last subarray |
| P7 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 716743643, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of 20000 numbers of 1 to 100
from the LCG at k=200000. Every implementation prints `50 rounds
of 20000 numbers, k=200000: checksum 550708000`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 3.2
at the start and 3.2 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 210 ms, Rust 194 ms (219 ms with overflow checks on),
C 198 ms, and Python 5.27 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
