# 3511. Make a Positive Array

You are given an integer array `nums`. An
array is called **positive** if the sum of
every subarray with length at least 3 is
positive. In one operation, you may replace
any element with any value in
`[-10^18, 10^18]`. Return the **minimum**
number of operations needed to make `nums`
positive.

```
nums = [-4,1,2]       -> 1
nums = [0,0,0,0,0,0]  -> 2
nums = [2,-1,2]       -> 0
```

**Constraints:** `3 <= n == nums.length <=
10^5`; `-10^9 <= nums[i] <= 10^9`. Each arm
is `fn make_positive(nums: ref Vec[i64]) ->
i64` (the solution arm as
`Solution.make_positive`; the brute arm as
`make_positive_brute`). The arms also handle
the out-of-constraint arrays of length under
3, which need 0 operations.

## Approaches

Replacing an element by `10^18` makes every
subarray containing it positive (the rest of
such a subarray sums to at least
`-10^5 * 10^9 = -10^14`), and no smaller
replacement value can do better, so an
operation is exactly a point hitting every
**bad** subarray -- one of length at least 3
with sum at most 0 -- and the answer is the
minimum hitting set for those intervals.
Only lengths 3, 4 and 5 need collecting:
every longer length partitions into blocks
of lengths 3/4/5 (length `L >= 6` is a block
of 3 plus length `L - 3`), so a longer
subarray containing no replaced element and
with non-positive sum would contain a bad
block of length 3, 4 or 5. Length 5 cannot
be dropped: in `[-10, 0, 11, 4, -10]` every
length-3 window (1, 15, 5) and length-4
window (5, 5) is positive, but the whole
array sums to -5, so collecting only lengths
3/4 would wrongly answer 0 instead of 1.
The three arms differ in how they find the
hitting set: the brute arm uses none of this.

| file | mechanism |
|---|---|
| `make_positive.kara` ★ | prefix sums built with `scan`, collect every bad length-3/4/5 window as a `(right, left)` interval, `sort()` by right end, then greedily hit each still-uncovered interval at its right end (the classic optimal interval stabbing); O(n log n) time, O(n) space |
| `make_positive_solution.kara` | the Solution template's arm: one left-to-right pass carrying segment prefix sums and their running maximum; a bad subarray ending at `i` exists exactly when the current prefix is at most the largest prefix ending at or before `i - 3` in the segment, and then replacing `nums[i]` itself is the greedy right-end hit and a fresh segment starts after it; no interval list, no sort; O(n) time, O(n) space |
| `make_positive_brute.kara` | the statement literally: every subset of positions is tried as the replaced set by bitmask enumeration, a replaced element counting as `10^15` (above the largest possible negative magnitude `n * 10^9 <= 10^14`, so equivalent to `10^18` while keeping prefix sums in `i64` at the small `n` this arm runs at), and a subset works when every subarray of length at least 3 sums positive; no window-length reduction, no greedy; O(2^n * n^2) time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (subset enumeration in reverse mask order, subarray sums accumulated directly by extending the right end instead of prefix differences), thirteen more properties |

Idiomatic probing notes. The gaps found: the
natural `a.windows(3).map(...)` is rejected
with ``error[E0236]: no method 'map' on type
'Vec': iterator adaptors/terminals require an
explicit `.into_iter()` -- write
`a.windows(3).into_iter().map(...)```, so
`windows` materializes a `Vec` of windows;
the star arm therefore takes window sums
from `scan`-built prefix sums instead of
materializing windows. `a.reversed()` is
rejected with ``error[E0236]: no method
'reversed' on type 'Vec', did you mean
'reverse'?``, so the reversal property
clones and calls `reverse()` in place (ledger row
B-2026-12-24-10). And
in `(0..3).filter(|i| *i > 0)` the closure
parameter is an `i64` by value, rejected
with ``error[E0209]: unary '*' requires 'ref
T', 'mut ref T', or a raw pointer ... found
'i64'; a 'i64' is copied, so drop the `*` ``
-- unlike `iter()` closures, whose parameter
is a reference. Everything else probed
worked as written: `Vec[(i64, i64)]` tuple
`sort()` is lexicographic, so `(right, left)`
intervals sort by right end with no extra key
machinery; `a.windows(len).into_iter()
.enumerate()` with `w.iter().sum()`, and
`windows` past the end of a short array is
empty; the `scan` tuple-returning form
`|s, x| { let s = s + *x; Some((s, s)) }`
for prefix sums; `mask.count_ones()`,
`1 << n` and `(mask >> i) & 1` for subset
enumeration; `clone()` plus `push`, `take`,
`skip` and `Vec.filled(n, -7)` for the
differential properties. No silent workaround
is hidden anywhere else.

All three arms print the same 3 lines: the
three examples above plus `[]`, `[5]`,
`[-5,-5]`, `[0,0,0]`, `[-1,-1,-1]`,
`[1,1,1]`, `[-10,0,11,4,-10]` and
`[-2,1,2,0,-1]` (bad only at length 5),
`[3,-1,-1,3]`, `[-5,10,-5,10,-5]`,
`[10^9,-10^9,10^9]`, `[-10^9,10^9,-10^9]`,
`[0,0,0,0,0]` and nine `-1`s, in order
(`1 2 0 0 0 0 1 1 0 1 1 0 1 0 1 1 3`); a big
case, 16 values in `-5..=5` from the LCG
(seed 1234567), which answers `big case:
checksum 5`; and 1000 random cases from the
LCG (seed 3511: length in `3..=10` drawn
first, then values in `-5..=5`) (`1000 random
cases: checksum 620796219`). Small `n` in
both lines keeps the brute arm's subset
enumeration feasible on the identical
generation. The checksums fold in each answer
as `check = (check * 131 + got) %
1000000007`. `make_positive.py` mirrors the
★ arm (prefix sums via `itertools.accumulate`,
bad-interval list, sort, greedy) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle: every subset
of positions as the replaced set, enumerated
in reverse mask order (the brute arm goes
forward), replaced elements counting as
`10^15`, with subarray sums accumulated
directly by extending the right end rather
than by prefix differences. 1000 random cases
from the LCG (seed 3511, the same generation
as the harness: length in `3..=10`, values in
`-5..=5`).

| | property |
|---|---|
| P1 | the three arms equal the reverse-order subset oracle |
| P2 | bounds: between 0 and `n / 3 + 1` operations (replacing every third position hits every length-at-least-3 subarray) |
| P3 | 0 operations exactly when every length-at-least-3 subarray is already positive, checked literally |
| P4 | scaling every value by 3 leaves the count unchanged |
| P5 | reversing the array leaves the count unchanged |
| P6 | constant arrays: all `-7` needs `n / 3` operations, all `7` needs 0 |
| P7 | appending `10^9` leaves the count unchanged |
| P8 | prepending `10^9` leaves the count unchanged |
| P9 | shifting every value up by 10 (all positive) needs 0 operations |
| P10 | monotonicity: raising one element never raises the count, lowering one never lowers it |
| P11 | dropping the last element never raises the count |
| P12 | dropping the first three: the suffix count is a lower bound, and it plus one (replace index 2) is an upper bound |
| P13 | fewer than three elements need 0 operations |
| P14 | the arms agree |

All 20,000 checks pass: `1000 cases: checksum
620796219, 20000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 random cases
of 100000 values in `-10^9..=10^9` from the
LCG (seed 3511; each value combining two LCG
outputs), folding every answer into the
checksum. Every implementation prints `20
random cases: checksum 770878474`; that sink
was verified identical across the Python and
C mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for
every implementation; per case it draws
100000 values and then collects and sorts the
bad length-3/4/5 intervals (about half of
the roughly 300000 windows are bad at these
values), so interval collection and sorting
dominate. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 660 ms, Rust 154 ms (109 ms overflow-checks), C 444 ms, Python 4.19 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
