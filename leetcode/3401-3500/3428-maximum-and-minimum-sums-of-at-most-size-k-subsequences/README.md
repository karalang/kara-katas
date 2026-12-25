# 3428. Maximum and Minimum Sums of at Most Size K Subsequences

Given an array `nums` and an integer `k`, consider
every non-empty subsequence of `nums` with at most
`k` elements, add its minimum and its maximum, and
return the sum over all such subsequences, modulo
`10^9 + 7`. A one-element subsequence is its own
minimum and maximum, so it contributes twice its
element.

```
nums = [1,2,3], k = 2 -> 24
nums = [5,0,6], k = 1 -> 22
nums = [1,1,1], k = 2 -> 12
```

In the first example the singletons contribute
2 + 4 + 6 = 12 and the pairs `[1,2]`, `[1,3]`,
`[2,3]` contribute 3 + 4 + 5 = 12. In the second,
`k = 1` admits only singletons: twice
5 + 0 + 6 = 22. In the third, the three singletons
and three pairs each contribute 1 + 1 = 2, for 12
-- duplicate values still give distinct
subsequences, one per choice of positions.

**Constraints:** `1 <= n <= 10^5`;
`0 <= nums[i] <= 10^9`; `1 <= k <= min(70, n)`. The
small cap on `k` against a large `n` is the hint:
counting by subsequence size costs O(n k), while
enumerating subsequences is exponential. Each arm
is `fn min_max_sums(nums: Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.min_max_sums`; the
brute arm as `min_max_sums_brute`). The arms also
handle inputs beyond the constraints, under one
defined extension: the empty array and `k <= 0`
answer 0, `k > n` is capped at `n` (every non-empty
subsequence counts), and negative values work --
the counting only depends on sorted position, and
values are reduced with `rem_euclid`, so `[-1,2]`
with `k = 2` answers -2 + 4 + 1 = 3. All
intermediate products stay inside i64: a value
modulo MOD times a count below `2 * MOD` is under
2e18, and the DP's `x * cnt[s]` is under MOD^2.

Sorting is what makes the counting tractable. In
sorted order, `a[i]` is the maximum of exactly the
subsequences that pick it plus fewer than `k`
elements from the `i` before it, and the minimum
of those that pick fewer than `k` from the
`n - 1 - i` after it, ties broken by position so
each subsequence is counted once on each side. The
three arms use that sorted order three ways --
count the extremum roles combinatorially, build
the min/max sums up by subsequence size, or do not
sort at all and enumerate.

## Approaches

| file | mechanism |
|---|---|
| `maximum_and_minimum_sums_of_at_most_size_k_subsequences.kara` ★ | sort, then `sum_i a[i] * (F[i] + F[n-1-i])` where `F[m] = sum_{t<k} C(m, t)` counts the ways to pick fewer than `k` companions from `m` elements. The F table comes from one truncated Pascal row `cur[t] = C(m, t)`, `t < k`, advanced by Pascal's rule, with F stepping by `F[m+1] = 2 * F[m] - C(m, k-1)`. O(n log n + n k) time, O(n + k) space |
| `maximum_and_minimum_sums_of_at_most_size_k_subsequences_solution.kara` | the Solution template's arm: a DP over subsequence sizes. Inserting sorted elements one at a time, `cnt[s]` counts size-`s` subsequences seen so far and `sum_min[s]` / `sum_max[s]` total their minima and maxima; the new element `x` is at least everything seen, so extending by `x` keeps the minimum and makes `x` the maximum (`sum_min[s+1] += sum_min[s]`, `sum_max[s+1] += x * cnt[s]`), sizes descending. O(n log n + n k) time, O(k) space beyond the sorted copy |
| `maximum_and_minimum_sums_of_at_most_size_k_subsequences_brute.kara` | the definition literally: a recursion picks the next element from the positions after the previous pick, carrying the running minimum and maximum, and every recursion node -- one non-empty subsequence of size at most `k` -- adds its min + max. No sorting, no counting shortcut. O(sum_{s<=k} C(n, s)) time, O(k) stack |
| `differential.kara` | the three arms against a literal bitmask oracle (every mask from 1 to `2^n - 1` with popcount at most `k`, min/max found by scanning its set bits), twelve more properties, and fixed example / empty / `k = 0` / `k > n` / negative / modulus-wrapping cases |

Idiomatic probing notes. There is no binomial
builtin: `comb(5, 2)` is `error[E0100]`, undefined
name `comb` (probed) -- the Python mirror uses
`math.comb` for exactly the counts the star arm
builds from its Pascal row. There is also no
iterator `sorted`: `a.iter().sorted().collect()` is
`error[E0236]`, no method `sorted` on type
`VecIter` (probed), but `nums.sorted()` copies and
sorts the Vec, leaving the original untouched
(probed), and that is what both sorted arms use.
The brute arm has no `combinations` iterator to
lean on either: `a.iter().combinations(2)` is
`error[E0236]`, no method `combinations` on type
`VecIter` (probed), so the combination recursion is
by hand, passing the array as `ref Vec[i64]` and
the accumulator as `mut ref i64` (ledger row
B-2026-12-24-14). Descending size
loops spell as `for t in (1..kk).rev()`, and
`rem_euclid` on i64 handles both the negative-value
extension and the `2 * F[m] - C(m, k-1)` step,
which can dip below zero (both probed by use).
`karac fmt --check` would collapse the harness's
shown-case list onto one line, exactly as it would
for the neighbouring katas; it stays in the
pattern's shape.

All three arms print the same 3 lines: the examples
above plus `[] k=1`, `[7] k=1`, `[0] k=1`,
`[2,4] k=2`, `[4,1] k=2`, `[1,2,3] k=3`,
`[1,2,3] k=1`, `[10,20,30,40] k=2`,
`[3,3,3,3] k=2`, `[-1,2] k=2`,
`[1000000000,1000000000] k=2`, `[1,2,3] k=5` and
`[1,2,3] k=0`
(`24 22 12 0 14 0 18 15 28 12 500 60 3 999999965 28 0`);
a big case of 24 values up to the `10^9` value
constraint, `((i * i) % 997) * 1000000 +
(i * 12345) % 1000000` with `k = 12`, where millions
of subsequences times values near `10^9` wrap the
modulus many times yet the brute arm can still
enumerate (`big case: 773677762`); and 2000 random
cases from the LCG (`n` in 1..12, small enough for
the brute arm, `k` in 1..n, values in 0..100 so
duplicates are frequent)
(`2000 random cases: checksum 951322612`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`; answers
are already reduced modulo MOD, so no range fix-up
is needed.
`maximum_and_minimum_sums_of_at_most_size_k_subsequences.py`
mirrors the ★ arm (sorted order, F from
`math.comb`) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal bitmask oracle: every mask from 1 to
`2^n - 1` is one non-empty subsequence, those with
popcount at most `k` add their min + max, found by
scanning the set bits. `k <= 0` admits no mask and
`k > n` admits every mask, so both extensions fall
out of the oracle with no special case. No arm
enumerates masks: the star counts extremum roles
in sorted order, the solution DP accumulates
min/max sums by size, and the brute generates
combinations by next position. 1500 random cases
from the LCG (`n` in 0..10, values in -3..6, so the
empty array, negatives and duplicates all occur,
with `k` in -1..11, so `k <= 0` and `k > n` occur
too), plus fixed example, empty, `k = 0`, `k > n`,
negative and `[1000000000,1000000000] -> 999999965`
cases on all three arms and the oracle before the
loop.

| | property |
|---|---|
| P1 | the three arms equal the bitmask oracle |
| P2 | `k = 1` answers twice the sum (singletons only) |
| P3 | the cap: `k = n + 5` answers as `k = n` |
| P4 | reversing the array changes nothing (subsequences are sets of positions) |
| P5 | monotonicity on nonnegative values: raising `k` never lowers the answer |
| P6 | a constant array answers `2 * c * (number of subsequences)` |
| P7 | shifting every value by 5 grows the answer by 10 per subsequence |
| P8 | scaling every value by 3 scales the answer by 3 |
| P9 | all zeros answer 0 |
| P10 | a singleton answers twice its element at any `k >= 1` |
| P11 | bounds on nonnegative values: at least `2 * sum` (the singletons), at most `2 * max * (number of subsequences)` |
| P12 | the `k` increment is exactly the subsequences of size `k + 1` (mask oracle restricted to that size) |
| P13 | the arms agree |

All 24,032 checks pass: `1500 cases: checksum
938509790, 24032 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 arrays from the
LCG, each 20000 values in 0..32767 with `k = 70` --
the constraint maximum for `k` at a fifth of the
maximum `n`, so the O(n k) Pascal counting is
measurable -- folding each answer into the
checksum. Every implementation prints
`10 queries: checksum 709698389`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 2.7-3.8 with sibling katas running, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 77 ms, Rust 70 ms, C 97 ms, Python 3.37 s. The Go mirror is written but untested -- no Go toolchain on this machine.
