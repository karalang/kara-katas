# 3473. Sum of K Subarrays With Length at Least M

Given an integer array `nums` and integers `k` and
`m`, return the maximum total sum of exactly `k`
non-overlapping subarrays of `nums`, each of length
at least `m`. Subarrays are contiguous and no element
is reused; the total can be negative when every
choice is forced through negative elements.

```
nums = [1,2,-1,3,3,4], k = 2, m = 2  ->  13
nums = [-10,3,-1,-2],  k = 4, m = 1  ->  -10
```

In the first example `[1,2]` and `[3,3,4]` score
`3 + 10 = 13`; in the second, `k = 4` at `m = 1`
forces every element to be its own subarray.

**Constraints:** `1 <= nums.length <= 2000`;
`-10^4 <= nums[i] <= 10^4`;
`1 <= k <= floor(nums.length / m)`; `1 <= m <= 3`.
Each arm is `fn max_sum(nums: Vec[i64], k: i64,
m: i64) -> i64` (the solution arm as
`Solution.max_sum`; the brute arm as
`max_sum_brute`), keeping LeetCode's own method name
(`maxSum`) for the question. A real total is within
`n * 10^4` in magnitude, so the DP arms use `-10^15`
as an unreachable sentinel that is never added to.

## Approaches

| file | mechanism |
|---|---|
| `sum_of_k_subarrays_with_length_at_least_m.kara` ★ | rolling DP over prefix sums: `prev[i]` is the best total with `t - 1` subarrays inside the first `i` elements, and `cur[i]` either skips element `i - 1` or ends the `t`-th subarray at `i` starting at some `p <= i - m`, scoring `prev[p] + prefix[i] - prefix[p]`; for fixed `t` the best `prev[p] - prefix[p]` over the starts admitted so far is a running maximum (`p = i - m` is admitted as `i` advances), so each of the `k` layers is one pass and only two rows are kept; O(n·k) time, O(n) space |
| `sum_of_k_subarrays_with_length_at_least_m_solution.kara` | the Solution template's arm, the full DP table read literally: `dp[t][i]` either skips element `i - 1` or ends the `t`-th subarray at `i` with the start `p` scanned explicitly over `(t - 1) * m <= p <= i - m` (room for the earlier subarrays before `p`, length at least `m` after it), scoring `dp[t - 1][p] + prefix[i] - prefix[p]`; the prefix sums come from an iterator `scan` and the table rows from a `map` over the layer count; no running maximum, so O(k·n²) time, O(k·n) space |
| `sum_of_k_subarrays_with_length_at_least_m_brute.kara` | no DP table, no prefix sums: `search(pos, left)` enumerates every choice literally, picking the next subarray by its start (at or after `pos`, leaving room for the remaining subarrays) and extending its end one element at a time, summing as it goes, recursing at every end of length at least `m`; nothing is memoized, so the cost is the number of interval choices, exponential in `k` |
| `differential.kara` | the three arms against a literal materialised-intervals oracle, thirteen more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report: the star
arm's `Vec.filled(n + 1, 0)` rows with the
`prev = cur` row swap between layers and
`best.max(prev[i - m] - prefix[i - m])`; the solution
arm's prefix sums from
`nums.iter().scan(0, |acc, x| Some((acc + x, acc + x)))`
(the scan closure returns the next state paired with
the output), the table built as
`(0..k + 1).map(|_| Vec.filled(n + 1, neg)).collect()`
and indexed `dp[t][i]`; the brute arm's recursion
taking `nums: ref Vec[i64]` with the start/end
extension loops; the harness's
`shown.iter().map(|x| f"{x}").collect()` joined with
`" "`; and the differential's `Vec[(i64, i64, i64)]`
of materialised intervals destructured as
`let (start, end, sum) = intervals[idx];`,
`nums.iter().filter(|x| *x > 0).sum()`,
`nums.iter().min().unwrap_or(0)`,
`nums.iter().take(k * m).collect()`,
`nums.iter().rev().collect()`, the `x.abs()` and
doubling `map` collects, and `Vec.filled(n, 0)`. No
feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[5]` and `[-5]` at `k = 1, m = 1`,
`[5,-1,5]` at `k = 1, m = 1`, `k = 2, m = 1` and
`k = 1, m = 3`, `[-2,-1,-3]` at `k = 1` with `m = 2`
and `m = 1`, `[1,2,3,4]` at `k = 2, m = 2`,
`[4,-10,4,-10,4]` at `m = 1` with `k = 3` and
`k = 2`, `[3,3,3,3]` at `k = 2, m = 2`,
`[10,-100,10,10]` and `[2,-1,2,-1,2]` at
`k = 2, m = 2`, `[-10000,10000]` at `k = 1` with
`m = 1` and `m = 2` (the constraint extremes),
`[1,-2,3,-4,5]` at `k = 3, m = 1` and `k = 2, m = 2`,
`[0,0,0]` at `k = 3, m = 1`, `[-1,-2,-3,-4]` at
`k = 2, m = 2` (a forced partition), and
`[7,-3,7,-3,7,-3]` at `k = 2, m = 3`, space-joined
(`13 -10 5 -5 9 10 9 -3 -1 10 12 8 12 -70 4 10000 0
9 3 0 -10 12`); a big case, `n = 2000` (the
constraint maximum) with
`nums[i] = (i * 2654435761) % 21 - 10` at `k = 1,
m = 3` (`k = 1` keeps the brute arm's enumeration at
O(n²) there), which answers `30`; and 2000 random
cases from the LCG (`n` in `1..12`, kept small for
the brute arm, `m` in `1..3` capped at `n`, `k` in
`1..n / m`, values in `-5..5`, drawn in that order,
within the constraints) (`2000 random cases:
checksum 320290356`). The checksum folds in each
answer as `((check * 131 + got) % 1000000007 +
1000000007) % 1000000007`, folding negative answers
back into range.
`sum_of_k_subarrays_with_length_at_least_m.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: materialise every subarray of
length at least `m` as a `(start, end, sum)` triple
with the sum accumulated element by element, then
choose `k` of them by plain recursion over the list,
skipping or taking each interval that starts at or
after the previous take ended -- no DP table, no
prefix sums, no running maximum. 1500 random cases
from the LCG (`n` in `1..12`, `m` in `1..3` capped
at `n`, `k` in `1..n / m`, values in `-5..5`, so
forced partitions, all-negative optima and every
`m` are common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer never exceeds the sum of the positive elements |
| P3 | the answer is at least `k * m` times the minimum element (`k` length-`m` subarrays always fit) |
| P4 | at `k = 1` the answer is the best single subarray of length at least `m`, by explicit start/end sums |
| P5 | a forced partition: on the first `k * m` elements the answer is their total |
| P6 | reversing the array preserves the answer |
| P7 | doubling every value doubles the answer |
| P8 | with no negative values at `m = 1`, `k` subarrays cover the whole array: the total |
| P9 | an all-equal array answers `v * n` for `v >= 0` (partition the whole array) and `v * k * m` for `v < 0` (exactly `m` each) |
| P10 | a larger minimum length never helps |
| P11 | relaxing the minimum length to `1` never hurts |
| P12 | `k = n` at `m = 1` forces every element alone: the total |
| P13 | an all-zero array answers `0` |
| P14 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum
648852454, 25500 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 10 random arrays of
`n = 20000` from the LCG (values in `-10..10`),
scaled beyond the `n <= 2000` constraint so the work
is measurable, with `k = 10` and `m` cycling `1`,
`2`, `3` by case index, folding each answer into
the checksum. Every implementation prints `10
random cases: checksum 932141689`; that sink was
verified identical across the C and Python mirrors,
and `bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside the
timed region for every implementation; per case the
generation loop is one linear pass over 20,000
elements against the DP's `k = 10` passes over the
same array, so generation is the smaller term but
not negligible. The Rust and Go mirrors are written
but untested -- no Rust or Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (load about 2.7 at the start and 1.8 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 8 ms, Rust 11 ms, C 11 ms, Python 1.81 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
