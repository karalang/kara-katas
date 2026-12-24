# 1950. Maximum of Minimum Values in All Subarrays

Given an array `nums` of length `n`, return an array `ans` of
length `n` where `ans[i]` is the maximum, over all subarrays of
size `i + 1`, of that subarray's minimum.

```
nums = [0, 1, 2, 4]     ->  [4, 2, 1, 0]
nums = [10, 20, 50, 10] ->  [50, 20, 10, 10]
```

The harness big line uses 100000 numbers below 1000000000; the
random cases use 1 to 12 numbers below 10, so equal values -- the
tie cases both fast arms have to get right -- are frequent.

Each arm is `fn find_maximums(nums: Vec[i64]) -> Vec[i64]` (the
solution arm as `Solution.find_maximums`, taking `own Vec[i64]`;
the brute arm as `find_maximums_brute`). An element can serve as a
subarray's minimum out to the nearest smaller element on either
side, so the widest span it can be credited with is set by those
boundaries; and activating elements from largest to smallest, the
first time a connected component of a given size forms, the value
being activated is the best minimum for that length. Both views
record an answer per exact length and then propagate wider
lengths down to the shorter ones they also cover with a suffix
maximum, since a subarray of length `L` with minimum `m` contains
subarrays of every shorter length whose minima are at least `m`.

## Approaches

| file | mechanism |
|---|---|
| `find_maximums.kara` ★ | monotonic-stack spans: previous strictly smaller and next smaller-or-equal boundaries (the asymmetry credits equal minima to their rightmost occurrence), best value per exact span, suffix-maximum propagation. O(n) |
| `find_maximums_solution.kara` | the Solution template's arm: indices sorted by descending value, DSU activation unioning each position with its active neighbours, `ans[size - 1]` recorded the first time each component size forms, suffix-maximum fill for sizes growth jumps over. O(n log n) |
| `find_maximums_brute.kara` | every subarray literally: for each length and start, scan for the minimum and keep the largest at that length. O(n^3) |
| `differential.kara` | the three arms against a per-length sliding-window-minimum oracle, five more properties |

One language gap shaped the solution arm: there is no `Reverse`
wrapper for a descending `sort_by_key` -- `sort_by_key(|i|
Reverse(nums[i]))` is `E0100` ("Kāra has no such wrapper, and a
descending sort compares the keys the other way round"), probed
with `karac check`. The indices therefore sort with
`sort_by(|x, y| nums[y].cmp(nums[x]))`, the closure capturing
`nums`.

The star and solution arms print the same 3 lines: LeetCode's two
examples plus `[5]`, `[3, 3, 3]`, `[1, 2, 3, 4, 5]`,
`[5, 4, 3, 2, 1]`, `[2, 1, 2]` and `[0, 0]` (`[4, 2, 1, 0] [50,
20, 10, 10] [5] [3, 3, 3] [5, 4, 3, 2, 1] [5, 4, 3, 2, 1] [2, 1,
1] [0, 0]`); a big array of 100000 numbers below 1000000000 from
the LCG (`big array: 100000 numbers, checksum 854174950`, the
answer folded element by element); and 2000 random cases of 1 to
12 numbers below 10 (`2000 random cases: 13250 answer numbers,
checksum 459151063`). `find_maximums.py` mirrors the ★ arm, and
its output is byte-identical. The brute arm prints the same first
line, then 2000 small random cases from the same generation
recipe (`2000 small random cases: 12935 answer numbers, checksum
993840930`), since its cubic scan cannot take the big line.

## Differential

`differential.kara` holds copies of the three arms and an oracle
that answers each length from scratch: a window of that length
slides across the array with its minimum kept in a monotone deque
of indices, and the largest window minimum is that length's
answer. 1500 random cases of 1 to 10 numbers below 6.

| | property |
|---|---|
| P1 | the three arms equal the sliding-window oracle |
| P2 | the answer is nonincreasing in the length |
| P3 | `ans[0]` is the array maximum and `ans[n - 1]` the array minimum |
| P4 | reversing the array changes nothing |
| P5 | shifting every value by 7 shifts every answer by 7 |
| P6 | the arms agree |

All 15,000 checks pass: `1500 cases: checksum 560824983, 15000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 50000-number arrays from
the LCG, values below 1000000, each round's answer folded element
by element into the checksum. Every implementation prints `100
rounds of 50000-number arrays: checksum 191729976` (the Go mirror
is untested -- no Go toolchain on this machine).

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.8
at the start and 1.6 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 232 ms, Rust 224 ms (225 ms with overflow checks on),
C 209 ms, and Python 7.38 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
