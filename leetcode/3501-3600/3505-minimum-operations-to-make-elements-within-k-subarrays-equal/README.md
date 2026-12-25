# 3505. Minimum Operations to Make Elements Within K Subarrays Equal

You are given an integer array `nums` and two
integers `x` and `k`. In one operation you may
increment or decrement any element by 1. Return
the **minimum** number of operations so that
there are at least `k` non-overlapping subarrays
of size exactly `x` in which all elements are
equal.

```
nums = [5,-2,1,3,7,3,6,4,-1], x = 3, k = 2 -> 8
nums = [9,-2,-2,-2,1,5],      x = 2, k = 2 -> 3
```

**Constraints:** `2 <= n == nums.length <=
10^5`; `-10^6 <= nums[i] <= 10^6`; `2 <= x <=
n`; `1 <= k <= 15`; `k * x <= n`. The answer
fits in an `i64` (`long`). Each arm is `fn
min_operations(nums: ref Vec[i64], x: i64, k:
i64) -> i64` (the solution arm as
`Solution.min_operations`; the brute arm as
`min_operations_brute`), keeping LeetCode's own
method name (`minOperations`) for the question.
The arms also handle the out-of-constraint
`k = 0`, answering 0.

## Approaches

Making one length-`x` window all equal cheapest
means moving every element to a median of the
window, at cost `sum |a - median|` (for even
`x` either middle value is an optimal target).
So the problem splits in two: price every
window, then choose `k` non-overlapping windows
of minimum total price. The arms differ in both
halves; the brute arm uses neither the median
fact nor DP.

| file | mechanism |
|---|---|
| `min_operations.kara` ★ | sliding window split into two ordered multisets: `lo` (lower half, median included) and `hi` (upper half), each a `SortedMap` from value to count with size and sum alongside, so each window's median cost reads off the sums in O(1) and sliding is one removal, one insertion and a rebalance; then a two-row DP over prefixes picks the `k` windows; O(n log x + k n) time, O(n) space |
| `min_operations_solution.kara` | the Solution template's arm: copy and sort every window from scratch, charge `sum |a - median|` with the median at index `(x - 1) / 2`, nothing carried between windows; then a full `dp[t][i]` table (skip element `i - 1`, or end a window at `i`); O(n x log x + k n) time, O(k n) space |
| `min_operations_brute.kara` | the statement literally: each window is priced by trying every element of the window as the common target and summing `|a - target|` directly, then every placement of `k` non-overlapping windows is enumerated by recursion and the cheapest total wins; no median, no DP; combinatorial in the placement count |
| `differential.kara` | the three arms against a bitmask oracle (every subset of window starts, exactly `k` pairwise non-overlapping, each window charged by direct target enumeration; no DP, no sliding state), fifteen more properties |

Idiomatic probing notes. Two gaps, both around
`PriorityQueue`, the first structure tried for
the sliding median: the natural spelling
`PriorityQueue.min_first()` for the upper half
is rejected with ``error[E0236]: no associated
function 'min_first' on type 'PriorityQueue'; a
queue that pops the smallest first is
`PriorityQueue.new()` (`new` pops the smallest
first, `max_first` the largest)``, and removing
the leaving element with `lo.remove(v)` is
rejected with ``error[E0236]: no method 'remove'
on type 'PriorityQueue'`` -- so a two-heap
median would need lazy deletion, and the star
arm instead uses the two `SortedMap` multisets
above, where removal is exact. Ledger row
B-2026-12-24-3 cites this gap. Everything else
probed worked as written: `PriorityQueue`
`push`/`peek`/`len`, `SortedMap.new()` with
`first()`/`last()`/`get()`, the entry spelling
`*map.entry(x).or_insert(0) += delta` for the
count bump (followed by `remove(x)` when the
count reaches 0), `window.sort()` and
`(v - med).abs()` in the solution arm,
`Vec[Vec[i64]]` for the DP table,
`Vec[(Vec[i64], i64, i64)]` case literals with
`c.0`/`c.1`/`c.2` field access in the harness,
`1 << starts` and `mask & (1 << s)` for the
oracle's bitmask enumeration, and elementwise
`map(|v| *v + 7)` / `*v * 3` / `-*v` plus
`(0..n).map(|i| nums[n - 1 - i])` for the
shift, scale, negate and reverse properties.

All three arms print the same 3 lines: the two
examples above plus `[5,-2,1,3,7,3,6,4,-1]`
with `x = 3, k = 1` (3), `[1,1,1,1]` `x = 2,
k = 2` (0), `[1,100]` `x = 2, k = 1` (99),
`[1000000,-1000000]` `x = 2, k = 1` (2000000),
`[1,2,3,4]` with `x = 2, k = 2` (2) and
`x = 4, k = 1` (4), `[-5,-1,-3]` `x = 3, k = 1`
(4), `[10,0,10,0,10,0]` `x = 3, k = 2` (20),
`[2,2,9,2,2,9]` `x = 3, k = 2` (14),
`[0,10,0,10]` `x = 2, k = 2` (20),
`[5,5,5,1,1,1]` `x = 3, k = 2` (0),
`[3,1,2,100,101,102]` `x = 3, k = 2` (4),
`[-1000000,1000000,-1000000,1000000]` `x = 2,
k = 2` (4000000) and `[1,3,2,10,30,20]`
`x = 3, k = 2` (22), flattened in order
(`8 3 3 0 99 2000000 2 4 4 20 14 20 0 4
4000000 22`); a big case, 90 values
`v = ((37i) % 2001) - 1000` cycling through
-1000..1000 with `x = 8, k = 4` (the brute arm
enumerates every placement of the 4 windows),
which answers `big case: 2368`; and 1000 random
cases from the LCG (seed 3505: `n` in `2..=15`
drawn first, then values in `-10..=10`, then
`x` in `2..=n`, then `k` in `1..=n / x`)
(`1000 random cases: checksum 167680414`). The
checksum folds in each answer as `check =
(check * 131 + got % 1000000007) % 1000000007`,
reducing `got` first so the fold cannot
overflow `i64`. `min_operations.py` mirrors the
★ arm (the lo/hi split as two heaps with lazy
deletion, each side with its own delayed map so
a mark cannot prune a live copy off the other
heap when copies of one value straddle the
split) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a bitmask oracle: for each subset of
window starts (at most `2^14` masks at these
sizes) with exactly `k` pairwise
non-overlapping windows, it charges each window
by trying every element as the common target
and keeps the cheapest total -- no DP, no
sliding state, no median. 1000 random cases
from the LCG (seed 3505, the same generation
as the harness: `n` in `2..=15`, values in
`-10..=10`, `x` in `2..=n`, `k` in `1..=n / x`).

| | property |
|---|---|
| P1 | the three arms equal the bitmask oracle |
| P2 | bounds: `0 <= answer <= k * x * (max - min)` |
| P3 | shifting every value up by 7 leaves the answer unchanged |
| P4 | scaling every value by 3 scales the answer by 3 |
| P5 | scaling every value by -2 scales the answer by 2 |
| P6 | reversing the array leaves the answer unchanged |
| P7 | a constant array answers 0 |
| P8 | `k = 1` answers the cheapest single window's direct cost |
| P9 | `x = n, k = 1` answers the whole array's direct cost |
| P10 | more windows never cost less: `answer(k - 1) <= answer(k)` |
| P11 | doubling the array and `k` costs at most twice as much |
| P12 | negating every value leaves the answer unchanged |
| P13 | `k * cheapest window <= answer <= k * priciest window` |
| P14 | the answer is 0 exactly when `k` non-overlapping constant windows exist (greedy earliest-fit) |
| P15 | zeroing every value answers 0 |
| P16 | the arms agree |

All 19,000 checks pass: `1000 cases: checksum
167680414, 19000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 10 arrays from the
LCG (seed 3505), each 10000 values in
-1000000..1000000 (two draws combined per
value, since one draw only reaches 32767) at
`x = 250, k = 15`, folding each answer into
the checksum. Every implementation prints `10
random cases: checksum 300386143`; that sink
was verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for
every implementation. The mirrors keep the
same lo/hi split where the language allows it
(Rust `BTreeMap`s, Python heaps with lazy
deletion); C and Go have no ordered map, so
they keep the window in two Fenwick trees over
the coordinate-compressed values instead. The
Go mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock
(load about 1.5--1.9, sibling work on the same VM, so
medians are soft), one warmup then medians of
5 whole-process runs (Python 3): Kara 87 ms,
Rust 107 ms (87 ms overflow-checks), C 128 ms,
Python 1.44 s. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
