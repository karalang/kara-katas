# 3471. Find the Largest Almost Missing Integer

Given an integer array `nums` and an integer `k`, an
integer `x` is **almost missing** from `nums` if `x`
appears in *exactly* one subarray of size `k` within
`nums` (a repeat of `x` inside that one subarray still
counts as the one subarray). Return the largest almost
missing integer, or `-1` if none exists.

```
nums = [3,9,2,1,7],   k = 3  ->  7
nums = [3,9,7,2,1,7], k = 4  ->  3
nums = [0,0],         k = 1  ->  -1
```

**Constraints:** `1 <= nums.length <= 50`;
`0 <= nums[i] <= 50`; `1 <= k <= nums.length`. Each
arm is `fn largest_integer(nums: Vec[i64], k: i64) ->
i64` (the solution arm as `Solution.largest_integer`;
the brute arm as `largest_integer_brute`), keeping
LeetCode's own method name (`largestInteger`) for the
question.

## Approaches

| file | mechanism |
|---|---|
| `find_the_largest_almost_missing_integer.kara` ★ | a case split on `k`: at `k = 1` each size-1 subarray is one element, so almost missing means occurring once overall -- count occurrences in a `Map` and take the largest key with count `1`; at `k = n` there is a single subarray, the whole array, so every value present qualifies and the answer is `nums.iter().max()`; for `1 < k < n` an interior position lies in at least two size-`k` subarrays, and so does any value occurring at an interior position or at both ends, leaving only the two endpoints as candidates, each qualifying exactly when it occurs once in the whole array (`nums.iter().filter(...).count() == 1` per endpoint, via a closure); O(n) |
| `find_the_largest_almost_missing_integer_solution.kara` | the Solution template's arm, the statement read literally: walk every size-`k` subarray with `nums.windows(k)`, keep a per-window `Set` so a repeat inside one subarray counts once for it, tally per value in a `Map` in how many subarrays it appears, and fold the largest tally-`1` key out of the `Map` with `tally.iter().filter(...).map(...).max().unwrap_or(-1)` (a max, so `Map` iteration order cannot affect it); O(n·k) |
| `find_the_largest_almost_missing_integer_brute.kara` | no case split, no `windows`, no `Set` or `Map`: test every candidate value in the constraint range `0..50` in turn, scanning each size-`k` subarray element by element for it (stopping a subarray's scan at the first hit) and counting the subarrays containing it; the largest candidate with count exactly `1` wins; O(51·n·k) |
| `differential.kara` | the three arms against a literal materialised-subarrays oracle, thirteen more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report: the star
arm's `Map` occurrence count with `counts.get(x)
.unwrap_or(0)`, destructuring `for (x, c) in counts`
with an order-independent max fold,
`nums.iter().max().unwrap_or(-1)`, and the endpoint
closure capturing `nums` with a nested
`filter(|x| *x == nums[i]).count()`; the solution
arm's `nums.windows(k)` iterator with `window.iter()`,
the per-window `Set` (`contains`/`insert`), and the
`tally.iter().filter(|pair| pair.1 == 1)
.map(|pair| pair.0).max().unwrap_or(-1)` chain over
`Map` entries; the brute arm's candidate range loop
with `break` out of the inner scan; the harness's
`shown.iter().map(|x| f"{x}").collect()` joined with
`" "`; and the differential's `Vec[Vec[i64]]` of
materialised subarrays with `window.contains(x)`,
`nums.contains(want)`, `Vec.filled(51, 0)` frequency
table indexed by value, `nums.iter().rev().collect()`
and the shift/double `map` collect. No feature gap
found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[0]` and `[50]` at `k = 1`, `[0,0]` at
`k = 2` (a repeat inside the only subarray still
qualifies), `[9,9,3]` at `k = 3`, `[7,7,7,7]` at
`k = 2`, `[1,2,3,4]` and `[4,3,2,1]` at `k = 2`
(both endpoints unique), `[6,1,6,2]` and `[2,1,6,6]`
at `k = 2` (one endpoint repeated, the other the
answer), `[5,1,5]` at `k = 2` (both endpoints the
same repeated value), `[5,1,4]`, `[5,5,4,4,3]`,
`[0,1,0]` and `[50,0,50]` at `k = 1` (the last
answering a real `0`, not `-1`), `[50,0,49]` at
`k = 3`, `[3,3,3]` at `k = 1` and `k = 3`, and
`[10,20,30,40,50]` and `[50,20,30,40,10]` at
`k = 4`, space-joined (`7 3 -1 0 50 0 9 -1 4 4 2 2
-1 5 3 1 0 50 -1 3 50 50`); a big case, `n = 50`
(the constraint maximum) with
`nums[i] = (i * 2654435761) % 51` at `k = 25`, which
answers `49`; and 2000 random cases from the LCG
(`n` in `1..50`, `k` in `1..n`, values in `0..50`,
drawn in that order, within the constraints) (`2000
random cases: checksum 90434300`). The checksum folds
in each answer as `check = (check * 131 + got + 1) %
1000000007`, the `+ 1` keeping `-1` (none) and `0`
(a real answer) apart.
`find_the_largest_almost_missing_integer.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: materialise every size-`k`
subarray as its own `Vec`, then for each candidate
value in `0..50` count the subarrays containing it
(`Vec.contains`, so a repeat inside one subarray
counts once) and keep the largest candidate contained
in exactly one -- no case split, no `windows`, no
`Set` or `Map` tally. 1500 random cases from the LCG
(`n` in `1..12`, `k` in `1..n`, values in `0..6`, so
duplicates, repeated endpoints and every `k` regime
are common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is `-1` or a value present in `nums` |
| P3 | a real answer appears in exactly one size-`k` subarray |
| P4 | maximality: no larger present value appears in exactly one size-`k` subarray |
| P5 | at `k = 1` the answer is the largest value occurring exactly once (frequency table) |
| P6 | at `k = n` the answer is the maximum |
| P7 | for `1 < k < n` the answer is the larger unique endpoint, or `-1` |
| P8 | reversing the array preserves the answer |
| P9 | shifting every value by `7` shifts a real answer by `7`, `-1` stays |
| P10 | doubling every value doubles a real answer, `-1` stays |
| P11 | an all-equal array answers its value exactly when `k = n`, else `-1` |
| P12 | a single element at `k = 1` is the answer |
| P13 | the answer never exceeds the maximum |
| P14 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum
993187615, 25500 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer `+ 1`, as
in the harness.

## Benchmarks

The bench runs the ★ arm on 100 random arrays of
`n = 100000` from the LCG (values in `0..50`), scaled
far beyond the `n <= 50` constraint so the work is
measurable, with `k` cycling `1`, `n`, `n / 2` by
case index so all three branches of the case split
run, folding each answer `+ 1` into the checksum. At
this `n` and value range every value repeats many
times, so the `k = 1` and middle answers saturate at
`-1` and the `k = n` answer at `50`; each branch
still scans the whole array (the `Map` count, the
maximum, the two endpoint occurrence counts), so the
work is real even though the answers are not varied.
Every implementation prints `100 random cases:
checksum 346217795`; that sink was verified identical
across the Rust, C and Python mirrors, and `bench.sh`
checks the compiled Kara sink against the mirrors
before timing. Generation is inside the timed region
for every implementation; per case the generation
loop and the branch's scan are both linear passes
over the same 100,000 elements, so generation and the
algorithm are the same order of magnitude. The C
mirror counts the `k = 1` case in a 51-entry
frequency table over the value range where the other
mirrors use their hash map; the Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB
