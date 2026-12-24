# 3430. Maximum and Minimum Sums of At Most Size K Subarrays

Given an array `nums` and a positive integer `k`,
return the sum, over every subarray with at most
`k` elements, of that subarray's maximum plus its
minimum. There is no modulus.

```
nums = [1,2,3],  k = 2  ->  20
nums = [1,-3,1], k = 2  ->  -6
```

In the first example the one-element subarrays
contribute 2 + 4 + 6 and the two-element ones
`[1,2]` and `[2,3]` contribute 3 and 5. In the
second the singletons contribute 2 - 6 + 2 and the
pairs `[1,-3]` and `[-3,1]` contribute -2 each.
Note a one-element subarray contributes twice its
element: it is both the minimum and the maximum.

**Constraints:** `1 <= n <= 80000`;
`1 <= k <= n`; `-10^6 <= nums[i] <= 10^6`. Each
arm is `fn min_max_subarray_sum(nums: Vec[i64],
k: i64) -> i64` (the solution arm as
`Solution.min_max_subarray_sum`; the brute arm as
`min_max_subarray_sum_brute`). The arms also handle
inputs beyond the constraints, under one defined
extension: the empty array answers 0, `k <= 0` has
no subarrays and answers 0, and `k > n` is clamped
to `n` (every subarray qualifies anyway). Under
the constraints there are at most
`80000 * 80001 / 2 = 3,200,040,000` subarrays,
each contributing at most `2 * 10^6` in absolute
value, so the answer fits comfortably in i64
(|answer| <= 6,400,080,000,000,000).

The three arms are three ways of accounting for
the same extrema: charge each element for the
subarrays where it is the designated minimum or
maximum, split the array and enumerate only the
subarrays crossing the split, or just expand every
start and track the running minimum and maximum.

## Approaches

| file | mechanism |
|---|---|
| `maximum_and_minimum_sums_of_at_most_size_k_subarrays.kara` ★ | monotonic-stack contribution counting with a length cap. For the minimum pass the previous boundary is the nearest index to the left with a strictly smaller value and the next boundary the nearest to the right with a smaller or equal value (so among equal minima the rightmost is designated and no subarray is counted twice); the maximum pass mirrors this. With `left` choices for the start and `right` for the end, the subarrays through `i` are the extent pairs `(x, y)`, `0 <= x < left`, `0 <= y < right`, `x + y <= k - 1`, counted in O(1) by inclusion-exclusion over triangular numbers: `tri(k-1) - tri(k-1-left) - tri(k-1-right) + tri(k-1-left-right)` where `tri(t) = (t+1)(t+2)/2` for `t >= 0`, else 0. O(n) time, O(n) space |
| `maximum_and_minimum_sums_of_at_most_size_k_subarrays_solution.kara` | the Solution template's arm: divide and conquer. Subarrays inside either half are answered recursively; crossing subarrays are enumerated by walking the start left from the midpoint carrying the left part's running minimum and maximum, then walking the end right extending them, while the total length stays within `k`. A one-element segment contributes twice its element. Crossing enumeration costs O(min(k, segment)^2) per node, O(n * k) time overall in the worst case, O(log n) recursion space |
| `maximum_and_minimum_sums_of_at_most_size_k_subarrays_brute.kara` | the definition literally: for each start `l`, expand the end `r` up to `k` elements, updating the running minimum and maximum of `nums[l..=r]` one element at a time and adding their sum for every subarray. Nothing is shared between starts. O(n * k) time, O(1) extra space |
| `differential.kara` | the three arms against a rescan oracle (every subarray enumerated by its endpoints and rescanned from scratch for its minimum and maximum, carrying no running extrema between subarrays), twelve more properties, and fixed example / empty / `k = 0` / duplicate / large-value cases |

Idiomatic probing notes. No language gap was hit
writing this kata. The stack top is read as
`stack[stack.len() - 1]`: `stack.last()` exists
but returns an `Option` (`Some(4)` on `[3, 1, 4]`,
probed), which the `while` pop condition would
have to unwrap on every test. `stack.clear()`
between the two boundary passes checks and runs,
as does the reverse index loop
`for i in (0..n).rev()` (both probed; the Python
mirror spells the same pass `range(n - 1, -1, -1)`
and `stack.clear()` identically). Slicing
`a[1..4]` and `a.iter().min()` / `.max()` (the
latter returning `Option`s) also check (probed),
but no arm needs them: the oracle rescans by index
so it shares no mechanism with the brute arm's
running extrema. Answers can be negative, so the
harness checksum folds with
`(check * 131 + got).rem_euclid(1000000007)`,
keeping the check in `[0, 1000000007)`; the Python
mirror's `%` is already Euclidean, so the outputs
match byte for byte. `karac fmt --check` would
expand the star arm's one-line `if`/`else` pop
conditions and collapse the harness's shown-case
list onto one line, exactly as it would for the
neighbouring katas; they stay in the pattern's
shape.

All three arms print the same 3 lines: the
examples above plus `[]` (k=1), `[5]`, `[-5]`,
`[1,2,3]` at k=1, k=3 and k=10 (clamped),
`[2,2,2]` (k=2), `[3,1,2]` (k=2), `[-1,-2,-3]`
(k=2), `[0,0]` (k=2), `[4,1,5,2]` (k=2),
`[1,-3,1]` at k=3 and `[7]` at k=0
(`20 -6 0 10 -10 12 24 24 20 19 -20 0 42 -8 0`);
a big case, 20000 values `((i * i) % 2001) - 1000`
in -1000..1000 at k=100, so the quadratic steps
and their modulo wraps keep changing which element
of a window is the minimum or maximum
(`big case: -25445093`); and 2000 random cases
from the LCG (`n` in 1..60, `k` in 1..n, values in
-1000..1000) (`2000 random cases: checksum
393884158`). The checksum folds each answer in as
`check = (check * 131 + got) mod 1000000007`
(Euclidean remainder, since answers can be
negative).
`maximum_and_minimum_sums_of_at_most_size_k_subarrays.py`
mirrors the ★ arm (the same two monotonic-stack
passes and inclusion-exclusion count) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a rescan oracle: every subarray of length at
most `k` is enumerated by its endpoints and then
rescanned from scratch for its minimum and
maximum. No arm works this way: the star
designates extrema by stack boundaries, the
solution splits the array, and the brute carries
running extrema across each expansion. 1500 random
cases from the LCG (`n` in 0..12, `k` in 0..n+2,
values in -4..4, so the empty array, `k = 0`,
`k > n`, duplicates, zeros and negatives all
occur), plus fixed example, empty, `k = 0`,
all-duplicate and `[1000000, 1000000] -> 6000000`
cases on all three arms and the oracle before the
loop.

| | property |
|---|---|
| P1 | the three arms equal the rescan oracle |
| P2 | k = 1 answers twice the sum (each element is its own min and max) |
| P3 | k beyond n clamps: k = n + 5 answers the same as k = n |
| P4 | k = 0 and negative k answer 0 (no subarrays) |
| P5 | on a positive array the answer is nondecreasing in k (in general it is not: added subarrays can contribute negatively) |
| P6 | scaling: tripling every value triples the answer; negating swaps min and max and negates it |
| P7 | reversal invariance |
| P8 | a constant array of 3s answers 6 per subarray, times the subarray count |
| P9 | global bounds: between twice the global minimum and twice the global maximum, per subarray |
| P10 | raising k by one adds exactly the subarrays of the new length |
| P11 | appending an element adds exactly the subarrays ending at the new last index |
| P12 | shifting every value by 5 grows the answer by 10 per subarray |
| P13 | a single element answers twice itself (k >= 1) or 0 (k = 0); the arms agree |

All 28,524 checks pass: `1500 cases: checksum
456821238, 28524 checks over 3 arms: 0 failures`.
The checksum folds each answer in with the
Euclidean remainder, since answers can be negative
on these signed cases.

## Benchmarks

The bench runs the ★ arm on 12 arrays from the
LCG, each 50000 values in -1000..1000 with
k = 1000, so the monotonic stacks churn on
duplicate and sign-changing values, folding each
answer into the checksum. Every implementation
prints `12 queries: checksum 979789152`; that sink
was verified identical across the Kara, Rust, C
and Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 3.6-3.8 with sibling katas running, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3; Rust built with `rustc -O`, C with `cc -O2`): Kara 81 ms, Rust 99 ms, C 80 ms, Python 3.99 s. The Go mirror is written but untested -- no Go toolchain on this machine.
