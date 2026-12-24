# 1983. Widest Pair of Indices With Equal Range Sum

Given two 0-indexed binary arrays `nums1` and `nums2` of the same
length, find the widest pair of indices `(i, j)` with `i <= j`
such that `nums1[i] + nums1[i+1] + ... + nums1[j]` equals
`nums2[i] + nums2[i+1] + ... + nums2[j]`. The distance between a
pair of indices is defined as `j - i + 1`; return the distance of
the widest pair, or 0 if no pair meets the condition.

```
nums1 = [1,0,1,0], nums2 = [0,1,0,1]  ->  4
nums1 = [1,0,0],   nums2 = [0,0,0]    ->  2
nums1 = [1],       nums2 = [0]        ->  0
```

**Constraints:** `1 <= n <= 10^5` where
`n == nums1.length == nums2.length`, and every element of both
arrays is 0 or 1. The harness big line uses the constraints' most,
100000 elements in each array.

Each arm is
`fn widest_pair_equal_range_sum(nums1: Vec[i64], nums2: Vec[i64]) -> i64`
(the solution arm as `Solution.widest_pair_equal_range_sum`,
taking `own Vec[i64]` for both arrays; the brute arm as
`widest_pair_equal_range_sum_brute`). The sums over `[i, j]` are
equal iff the prefix difference
`sum(nums1[0..=k]) - sum(nums2[0..=k])` just before `i` equals the
one at `j`, so the problem is the longest stretch over which the
prefix difference returns to an earlier value. A single equal
element answers 1; a single unequal one, or arrays whose every
interval differs (all 1s against all 0s, say), answer 0.

## Approaches

| file | mechanism |
|---|---|
| `widest_pair_equal_range_sum.kara` ★ | one index scan carrying the prefix difference; a `Map` from each prefix difference to its first occurrence (seeded with 0 at index -1) gives the widest interval ending at each index. O(n) |
| `widest_pair_equal_range_sum_solution.kara` | the Solution template's arm: `zip` pairs the arrays, `enumerate` supplies the index, and `scan` carries the running prefix difference and widest width, probing a `SortedMap` of first occurrences from inside the closure; `last` takes the final width. O(n log n) |
| `widest_pair_equal_range_sum_brute.kara` | every pair `i <= j`, both range sums added up literally element by element. O(n^3) |
| `differential.kara` | the three arms against a separate-prefix-sums oracle, five more properties |

No language gap shaped any arm: `Map`/`SortedMap` probing with
`match first.get(diff)`, index assignment and `insert`, and a
`scan` closure that mutates the captured `SortedMap` while
carrying `(diff, best)` as its state all work as written, with
the `scan` closure returning `Option[(state, out)]` per element
as `scan` requires.

The star and solution arms print the same 3 lines: the examples
above plus `[0]`/`[0]`, `[0]`/`[1]`, `[1, 1, 1]`/`[1, 1, 1]`,
`[1, 1, 1]`/`[0, 0, 0]`, `[0, 0, 0]`/`[1, 1, 1]`, `[1, 0]`/`[0, 0]`,
`[0, 1]`/`[0, 0]`, `[1, 1, 0]`/`[0, 0, 1]` and
`[0, 0, 1, 1]`/`[1, 1, 0, 0]` (`4 2 0 1 0 3 0 0 1 1 2 4`); a pair
of random binary arrays of 100000 elements each, drawn interleaved
from the LCG (`big arrays: 100000 elements each, widest pair
91801`); and 2000 random pairs of 1 to 12 elements (`2000 random
cases: 8861 total width, checksum 130250106`).
`widest_pair_equal_range_sum.py` mirrors the ★ arm, and its output
is byte-identical. The brute arm prints the same first line, then
the same 2000 random cases with the same total and checksum,
advancing the LCG through the big pair without computing it, since
its literal pair sums cannot take the big line.

## Differential

`differential.kara` holds copies of the three arms and an oracle
that builds separate prefix sums for the two arrays and checks
every pair `i <= j` by subtracting prefixes. 1500 random pairs of
binary arrays of 1 to 12 elements.

| | property |
|---|---|
| P1 | the three arms equal the prefix-sum oracle |
| P2 | the answer is n iff the two total sums match |
| P3 | swapping the two arrays changes nothing |
| P4 | reversing both arrays changes nothing |
| P5 | appending an equal pair widens the answer by at most one |
| P6 | the arms agree |

All 13,500 checks pass: `1500 cases: checksum 302367112, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 50000-element biased
binary pairs from the LCG: each step's difference is +1 twice as
often as -1, so the prefix difference drifts and visits O(n)
distinct values -- a fair-coin pair would keep it within
O(sqrt(n)) values and the first-occurrence map would stay tiny,
measuring hits on a handful of keys instead of inserts and probes
over a growing map. Every implementation prints `100 rounds of
50000 biased pairs: checksum 652949309`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.6
at the start and 1.6 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 294 ms, Rust 527 ms (516 ms with overflow checks on),
C 196 ms, and Python 2.81 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
