# 3422. Minimum Operations to Make Subarray Elements Equal

Given an array `nums` and an integer `k`, one
operation increments or decrements any single
element by 1. Return the minimum number of
operations to make all elements of some subarray
of length `k` equal.

```
nums = [4,-3,2,1,-4,6], k = 3  ->  5
nums = [-2,-2,3,1,4],   k = 2  ->  0
```

In the first example the cheapest window is
`[-3,2,1]`, moving to its median 1 at cost
`4 + 1 + 0 = 5`. In the second, the first two
elements are already equal.

**Constraints:** `n <= 10^5`, `1 <= k <= n`;
`-10^6 <= nums[i] <= 10^6` (the arms also answer 0
for `k <= 0` or `k > n`). Each arm is
`fn minimum_operations_to_make_subarray_elements_equal(nums: Vec[i64], k: i64) -> i64`
(the solution arm as
`Solution.minimum_operations_to_make_subarray_elements_equal`;
the brute arm with a `_brute` suffix). A window's
cost is at most `k` times the value range, about
`2 * 10^11` at the constraint maximum, so i64 is
used throughout.

Making one window all equal cheapest means moving
every element to a median of the window, at cost
`sum |x - median|`; any target between the two
middle values of an even window costs the same, so
the lower middle value serves. The whole problem
is therefore keeping a sliding window's median and
the sums on each side of it, and the three arms do
that three ways: two ordered multisets, two Fenwick
trees over compressed values, and sorting every
window from scratch.

## Approaches

| file | mechanism |
|---|---|
| `minimum_operations_to_make_subarray_elements_equal.kara` ★ | sliding window split into two ordered multisets: `lo` (the lower half, median included) and `hi` (the upper half), each a `SortedMap[i64, i64]` from value to count with its size and sum alongside in a `Window` struct. The median is `lo.last()`'s key and the cost reads off the sums in O(1) as `median * lo_n - lo_sum + hi_sum - median * hi_n`. Sliding removes the leaving element and adds the entering one, rebalancing so `lo` holds `(size + 1) / 2` elements; a value equal to the median is added to and removed from `lo`, so copies of one value may straddle the split without breaking it. O(n log k) time, O(k) space |
| `minimum_operations_to_make_subarray_elements_equal_solution.kara` | the Solution template's arm: coordinate compression (sort, dedup, binary-search each value's rank) plus two Fenwick trees over the compressed values, one of window counts and one of window sums. The count tree finds the value at rank `(k + 1) / 2` by binary lifting (`bit_kth`), prefix counts and sums up to it give the left side, and the running window total gives the right. Sliding is one point update out and one in on each tree. O(n log n) time and space |
| `minimum_operations_to_make_subarray_elements_equal_brute.kara` | sort each length-`k` window literally, take the element at index `(k - 1) / 2` as the median, and add up `\|x - median\|` over the window, keeping the cheapest. Nothing is carried between windows, so the cost is O((n - k + 1) · k log k); the harness cases stay small apart from the one big case |
| `differential.kara` | the three arms against a literal oracle (every window, every element of it as the target, distances summed directly -- no median theorem trusted), ten more properties, and a 20000-long alternating `-10^6`/`10^6` run at `k = 10000` on the two fast arms |

Idiomatic probing notes. `SortedMap` carries the
star arm as written: `SortedMap.new()`,
`get(x).cloned().unwrap_or(0)`, `insert(x, c)` and
`remove(x)` for the value-to-count bumps, and --
the spelling that matters here -- `lo.last()` and
`hi.first()` returning `Some((value, count))` for
the median and the smallest upper element. The
Rust spellings are the gap, with a helpful
diagnostic: `m.first_key_value()` is
`error[E0236]: no method 'first_key_value' on type
'SortedMap': Kāra's is \`first()\``, and
`m.last_key_value()` likewise points at `last()`.
`m.iter().rev().next()` and `m.iter().next()` also
check and give the same pairs (probed); `first()` /
`last()` are used since they say what they mean. An
entry API exists too -- `m.entry(7).or_insert(1)`
checks and inserts (probed) -- but the count bump
needs the remove-at-zero branch anyway, so
get/insert/remove is the shape kept. A struct with
two `SortedMap` fields and `i64` size/sum fields
checks, its methods take `mut ref self`, and
passing a field down as `bump_count(mut self.lo, v,
-1)` checks as written. In the solution arm the
Fenwick lowbit `i & -i` and the brute arm's
`(window[i] - med).abs()` both check as written,
as do `nums.clone()` then `.sort()` for the
compression. `karac fmt` leaves all five `.kara`
files unchanged.

All three arms print the same 3 lines: the examples
above plus `[5]` k=1, `[5,5,5]` k=3, `[1,100]` k=2,
`[1,2,3,4]` k=4 and k=2, `[10,0,10,0]` k=3,
`[-5,-1,-3]` k=3, `[2,2,9,2]` k=3,
`[1000000,-1000000]` k=2, `[3,1,2]` k=3,
`[8,8,1,8]` k=2, the first example at k=5 and k=6,
and `[-10,10,-10,10,-10]` k=4 (`5 0 0 0 0 99 4 1 10
4 7 2000000 2 0 13 18 40`); a big case of 1000
values `v = ((37i) % 2001) - 1000` cycling through
-1000..1000 at k=500, so 501 windows slide over a
wide value range and the brute arm sorts each of
them (`big case: 245110`); and 2000 random cases
from the LCG (`n` in 1..12, values in -10..10 so
duplicates commonly straddle the median, `k` in
1..n) (`2000 random cases: checksum 91715065`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`; answers
are never negative, so no fold-back into range is
needed. `minimum_operations_to_make_subarray_elements_equal.py`
mirrors the ★ arm -- the two multisets as sorted
lists maintained with `bisect`, since Python has no
ordered map -- and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: for every length-`k` window
and every element of that window as the target
value, the distances `|x - target|` are summed
directly and the least kept. No arm scores windows
this way: the star slides two ordered multisets,
the solution arm queries Fenwick trees, and the
brute sorts each window and trusts its median; the
oracle trusts no median theorem at all, leaning
only on an optimal target being attainable at a
window element. 1500 random cases from the LCG
(`n` in 2..12, values in -10..10, `k` in 1..n-1 so
the monotonicity property has a `k + 1` to compare
against), plus a 20000-long run alternating
-1000000 and 1000000 at `k = 10000` before the
loop, answering 10000000000 (5000 of each value in
every window, `5000 * 2000000`) on the two fast
arms; the brute arm is not asked, as it would sort
10001 windows of 10000.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: never negative, at most `k` times the array's value range |
| P3 | a window of one is already all equal |
| P4 | shifting every element by 7 changes nothing |
| P5 | scaling every element by 3 scales the answer by 3 |
| P6 | reversing the array changes nothing |
| P7 | a constant array needs no operations |
| P8 | widening the window never helps: the answer at `k + 1` is at least the answer at `k` |
| P9 | negating every element changes nothing |
| P10 | the whole array as the one window equals its sorted median's literal distance sum |
| P11 | the arms agree |

All 21,002 checks pass: `1500 cases: checksum
793901971, 21002 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 5 arrays from the LCG,
each 100000 values in -1000000..1000000 (two draws
combined per value, since one draw only reaches
32767) at `k = 50000`, folding each answer into
the checksum. Every implementation prints
`5 queries: checksum 466390533`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation. The Rust mirror
is the star arm with `BTreeMap` in place of
`SortedMap`; C has no ordered map, so its two
multisets are treaps written out, keyed by value
with the count in the node; Python and Go likewise
have no ordered map, so their two multisets are
heaps (the lower one negated) with lazy deletion,
keeping the same lo/hi split and sums.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 0.9-1.4, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 459 ms, Rust 348 ms, C 508 ms, Python 1.82 s. The Go mirror is written but untested -- no Go toolchain on this machine.
