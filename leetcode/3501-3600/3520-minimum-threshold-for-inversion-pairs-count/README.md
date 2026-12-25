# 3520. Minimum Threshold for Inversion Pairs Count

You are given an integer array `nums`
and an integer `k`.

An **inversion pair** with respect to a
threshold `x` is a pair of indices
`(i, j)` such that `i < j` and
`1 <= nums[i] - nums[j] <= x`.

Return the **minimum** integer `x` such
that there are at least `k` inversion
pairs with respect to `x`, or `-1` if
no such `x` exists.

```
nums = [1,2,3,4,3,2,1], k = 7  -> 2
nums = [10,9,9,9,1], k = 4     -> 8
```

**Constraints:** `1 <= nums.length <=
10^4`; `1 <= nums[i] <= 10^9`;
`1 <= k <= 10^9`. Each arm is
`fn min_threshold(nums: ref Vec[i64],
k: i64) -> i64` (the solution arm as
`Solution.min_threshold`; the brute arm
as `min_threshold_brute`), keeping
LeetCode's own method name
(`minThreshold`) for the question. The
arms also handle the out-of-constraint
cases of an empty array and `k < 1`
(answer `-1`).

## Approaches

Only pairs with a positive difference
can ever count, and the number of pairs
with difference in `[1, x]` is monotone
non-decreasing in `x`, so the answer is
the k-th smallest positive inversion
difference when at least `k` exist, and
`-1` otherwise. Equivalently it is the
smallest `x` whose pair count reaches
`k`, which a binary search over
`[1, max - min]` finds with about 30
counts; each count may stop as soon as
it reaches `k`. The two fast arms differ
in how they count; the brute arm does no
counting at all and reads the answer
straight off the sorted differences.

| file | mechanism |
|---|---|
| `min_threshold.kara` ★ | binary search `x` over `[1, max - min]`; each count is one left-to-right scan over a Fenwick tree of the compressed values seen so far -- for the current value `v` the earlier values pairing with it are exactly those in `[v + 1, v + x]`, a contiguous slice of the sorted distinct values located with `partition_point`, counted by two Fenwick prefix sums, with an early stop once the count reaches `k`; O((n log n) log V) time, O(n) space |
| `min_threshold_solution.kara` | the Solution template's arm: the same binary search, but each count is a merge sort -- during every merge both halves are sorted, so two pointers sweep the left half once counting, for each right-half value `v`, the left values in `[v + 1, v + x]` before the halves merge; the count is capped at `k` and reaching it abandons the sort; no coordinate compression; O((n log n) log V) time, O(n) space |
| `min_threshold_brute.kara` | the statement literally: collect every positive inversion difference `nums[i] - nums[j]` (`i < j`), sort the differences, answer the k-th smallest or `-1`; no binary search, no counting structure; O(n^2 log n) time, O(n^2) space |
| `differential.kara` | the three arms against an independent oracle (one scan keeping a frequency table of the small values seen, adding `freq[v + d]` to the count of pairs with difference exactly `d`, answer read off the cumulative difference counts -- no pair enumeration, no binary search), thirteen more properties |

Idiomatic probing notes. The natural
ordered-multiset reach -- keep the
values seen so far in a `SortedMap` and
ask how many lie in `[v + 1, v + x]` --
has no rank query to build on: a probe
calling `m.order_of_key(5)` fails with
`error[E0236]: no method 'order_of_key'
on type 'SortedMap'`, and `m.rank(5)`
fails the same way (`error[E0236]: no
method 'rank' on type 'SortedMap'`), so
the star arm compresses the values and
hand-rolls a Fenwick tree over them
(ledger row B-2026-12-24-13). That is the
algorithm itself rather than a workaround,
and no silent workaround
is hidden anywhere else. Locating the
`[v + 1, v + x]` slice probed cleanly:
`vals.partition_point(|u| *u < *v + 1)`
gives the lower bound directly (a plain
`binary_search` returns only
`Some(index)` / `None`, with no
insertion point for a missing value, so
it cannot express the slice bounds).
Everything else probed worked exactly as
written: `nums.clone()` then `sort()`
for compression, `i & -i` for the
Fenwick lowbit step, recursion over
`mut ref` array/tmp vectors in the
solution arm's merge count,
`Vec[(Vec[i64], i64)]` harness cases
read as `c.0` / `c.1`, and tuple returns
from the harness case generators and the
differential oracle.

All three arms print the same 3 lines:
the two examples above plus `([1], 1)`,
`([2, 1], 1)`, `([1, 2], 1)`,
`([5, 5, 5], 1)`, `([3, 2, 1], 1)`,
`([3, 2, 1], 3)`, `([3, 2, 1], 4)`,
`([1000000000, 1], 1)`,
`([5, 4, 3, 2, 1], 10)`,
`([5, 4, 3, 2, 1], 4)`,
`([2, 2, 1, 1], 4)`, `([1, 3, 2], 1)`,
`([4, 1, 3, 2], 3)`,
`([9, 7, 5, 3, 1], 5)`,
`([6, 6, 5, 5, 4], 6)`,
`([6, 6, 5, 5, 4], 7)`, `([], 1)` and
`([3, 1], 0)` (the last two out of
constraint), in order:
`2 8 -1 1 -1 -1 1 2 -1 999999999 4 1 1 1
2 4 1 2 -1 -1`; a big case, 200 values
in `1..=1000` from the LCG (seed
1234567) with `k = 5000` (`big case:
checksum 289`, i.e. the answer 288
folded in) -- long enough to exercise
the counting structures, short enough
that the brute arm's difference list
stays feasible on the identical
generation; and 1000 random cases from
the LCG (seed 3520: length in `1..=12`
drawn first, then that many values in
`1..=8`, then `k` in `1..=30`) (`1000
random cases: checksum 605186613`). The
small length keeps the brute arm
feasible on the identical generation,
the small values make equal pairs
(difference 0, never counted) common,
and `k` often exceeds the number of
positive inversion pairs, so the `-1`
answer is exercised. The checksums fold
in each answer as `check = (check * 131
+ got + 1) % 1000000007`, the `+ 1`
keeping the fold non-negative when the
answer is `-1`. `min_threshold.py`
mirrors the ★ arm (binary search plus
Fenwick counting, `bisect` for the slice
bounds) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
one left-to-right scan keeping a
frequency table of the values seen so
far (the generated values are small,
`1..=8`), adding `freq[v + d]` to the
count of pairs with difference exactly
`d` for every `d`, with the answer read
off the cumulative difference counts.
No pair enumeration (the brute arm) and
no binary search or counting structure
(the fast arms). 1000 random cases from
the LCG (seed 3520, the same generation
as the harness: length in `1..=12`,
values in `1..=8`, `k` in `1..=30`).

| | property |
|---|---|
| P1 | the three arms equal the frequency-table oracle |
| P2 | the answer is `-1` exactly when `k` exceeds the number of positive inversion pairs |
| P3 | a non-`-1` answer is the exact threshold: at least `k` pairs have difference in `[1, ans]`, fewer than `k` in `[1, ans - 1]` (literal pair count) |
| P4 | the answer is `-1` or lies in `[1, max - min]` |
| P5 | `k = 1` is the smallest positive inversion difference, or `-1` |
| P6 | `k = total` is the largest positive inversion difference; with no pairs the answer stays `-1` |
| P7 | one past the end (`k = total + 1`) is `-1` |
| P8 | shifting every value by the same amount changes no difference |
| P9 | scaling every value by 3 scales the answer by 3 (`-1` stays `-1`) |
| P10 | reversing and negating preserves the difference multiset |
| P11 | appending a value larger than every element adds no inversion pair |
| P12 | the answer is monotone in `k`, and `-1` stays `-1` |
| P13 | the sorted array has no inversion pairs, answer `-1` |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases:
checksum 605186613, 17000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 6 arrays of
`n = 10000` values in `1..=1000000000`
from the LCG (seed 3520, two draws per
value combined as `(r1 * 32768 + r2) %
1000000000`, since one draw tops out at
32767), each queried once with
`k = 12500000` (`n^2 / 8`, about half
the expected number of positive
inversion pairs, so the binary search
lands mid-range and the early stop cuts
each count roughly in half). Every
implementation prints `6 arrays:
checksum 376172641`; that sink was
verified identical across the Kara, Rust
(including the overflow-checks twin), C
and Python mirrors, and `bench.sh`
checks the compiled Kara sink against
the mirrors before timing. Generation is
inside the timed region for every
implementation; it draws 120000 values
against 6 queries that each binary-search
about 30 Fenwick counts over 10000
elements, so the queries dominate. The
Go mirror is written but untested -- no
Go toolchain run for it.

BENCHTAB

Measured by hand under the build lock (load about 2.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 405 ms, Rust 377 ms (393 ms overflow-checks), C 741 ms, Python 8.81 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
