# 3397. Maximum Number of Distinct Elements After Operations

Given an integer array `nums` and an integer `k`, perform
the following operation on each element at most once: add
an integer in the range `[-k, k]` to it. Return the maximum
possible number of distinct elements in `nums` after
performing the operations.

```
nums = [1,2,2,3,3,4], k = 2   ->  6
nums = [4,4,4,4],     k = 1   ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`;
`1 <= nums[i] <= 10^9`; `0 <= k <= 10^9`. The arms also
honour the empty array (no elements, so `0`), which the
harness exercises. Each arm is
`fn max_distinct_elements(nums: Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.max_distinct_elements`; the
brute arm as `max_distinct_elements_brute`).

## Approaches

| file | mechanism |
|---|---|
| `maximum_number_of_distinct_elements_after_operations.kara` ★ | sort a clone, then assign each element in ascending order the smallest value still free in its interval `[v - k, v + k]` -- `max(v - k, prev + 1)` where `prev` is the last value handed out -- skipping the element when that exceeds `v + k`; taking the smallest free value never hurts a later element, whose interval ends no earlier |
| `maximum_number_of_distinct_elements_after_operations_solution.kara` | the Solution template's arm: frequencies in a `Map`, distinct values in a `SortedSet`, then one pass over the distinct values in ascending order settling each run of equal elements at once -- a run of `c` copies of `v` takes `min(c, capacity)` consecutive values from `max(v - k, prev + 1)`, where `capacity` is the free slots left in `[v - k, v + k]` |
| `maximum_number_of_distinct_elements_after_operations_brute.kara` | a literal assignment search over the sorted array: at each element, try leaving it unused and assigning it every free value in its interval above the previous assignment, keeping the best total, with a memo on `(index, previous assignment)`; no greedy claim, every reachable assignment is explored (assigning above `lo + remaining - 1` is cut off, since the remaining elements need at most one slot each above it -- that bound is what keeps `k = 10^9` finite) |
| `differential.kara` | the three arms against a maximum-bipartite-matching oracle, eight more properties |

Idiomatic probing notes. The star arm's `Option[i64]`
`prev` matched per element (`None` before the first
assignment, `Some(p)` after), `i64.max`/`min`, the solution
arm's `SortedSet.iter()` yielding distinct values in
ascending order and `Map.get(v).unwrap_or(0)` for the
frequency bump, and the brute arm's tuple-keyed memo
`Map[(i64, i64), i64]` with recursion a thousand deep on
the big case all work as written. One ownership surface:
sorting the parameter in place is rejected (`nums` is a
bare parameter, which borrows, so `nums.sort()` cannot
modify it; the diagnostic suggests `mut ref`, `own`, or
`.clone()`), so the arms clone once and sort the copy --
deliberate, well-diagnosed design, and the caller's array
stays untouched. No feature gap is filed: every surface
the arms want is there.

All three arms print the same 3 lines: the examples above
plus `[]` with `k = 0`, `[1]` with `k = 0`, `[5]` with
`k = 10^9`, `[1,1]` with `k = 0` and `k = 1`, `[1,1,1]`
and `[1,1,1,1]` with `k = 1`, `[10,10,10]` with `k = 0`,
`[3,1,2]` with `k = 0`, `[10^9,10^9]` with `k = 10^9`,
`[1,10^9]` with `k = 0`, `[2,2,2,2,2]` with `k = 2`, and
seven `7`s with `k = 2`
(`6 3 0 1 1 1 2 3 3 1 3 2 2 5 5`); a big case, `1..=50`
repeated 20 times (1000 values) with `k = 2`, where every
integer from `-1` to `52` is within `2` of some element
(`big case: 54`); and 2000 random cases from the LCG
(1..12 values drawn from `1..=m` for `m` in 1..8, `k` in
0..3 -- small enough for the brute arm's literal search)
(`2000 random cases: checksum 965619335`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`maximum_number_of_distinct_elements_after_operations.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
maximum-bipartite-matching oracle: elements on the left,
every candidate integer from `min - k` to `max + k` on the
right, an edge when the candidate lies in the element's
interval, matched by Kuhn's augmenting-path search -- no
arm matches or augments. 1500 random cases from the same
LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the maximum-matching oracle |
| P2 | shifting every value up by 1000 preserves the answer |
| P3 | reversing the array preserves the answer |
| P4 | `k + 1` never lowers the answer; a huge `k` lets every element take a distinct value |
| P5 | with `k = 0` the answer is exactly the distinct count |
| P6 | appending a copy of an existing element adds at most one |
| P7 | the answer is at most `n` and at most the integers in `[min - k, max + k]`, and at least the distinct count already present |
| P8 | a constant array of length `n` answers `min(n, 2k + 1)`; values spaced more than `2k` apart all survive |
| P9 | the arms agree |

All 22,500 checks pass: `1500 cases: checksum 858476625,
22500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random arrays from the LCG
(20000 values in 0..32767, with `k` in 0..20 drawn per
case), folding each case's answer into the checksum. Every
implementation prints `200 random cases: checksum
242937784`; that sink was verified identical across the
Kara, Rust, C and Python mirrors. Generation is inside the
timed region for every implementation, and at 4 million
LCG steps per run it is a noticeable share of the compiled
times; the rest is the sort of 20000 values per case and
the linear assignment scan.

BENCHTAB

Measured by hand under the build lock (load average about
2.7 at the start and 2.9 at the end, with sibling katas
benching on the same VM, so the medians are soft), one
warmup run then medians of 5 runs: Kara 161 ms, Rust
262 ms (279 ms with overflow checks on), C 682 ms, and
Python 3.6 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
