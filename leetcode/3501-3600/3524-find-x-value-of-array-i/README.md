# 3524. Find X Value of Array I

You are given an array `nums` of
positive integers and a positive
integer `k`. In one operation you may
remove any non-overlapping prefix and
suffix of `nums`, so long as what
remains is non-empty; either removed
part may be empty. For each
`x` in `0..k - 1`, the x-value of
`nums` is the number of ways to perform
the operation so that the product of
the remaining elements leaves remainder
`x` modulo `k`. Return an array
`result` of size `k` where `result[x]`
is that count.

```
nums = [1, 2, 3, 4, 5], k = 3       -> [9, 2, 4]
nums = [1, 2, 4, 8, 16, 32], k = 4  -> [18, 1, 2, 0]
nums = [1, 1, 2, 1, 1], k = 2       -> [9, 6]
```

**Constraints:** `1 <= nums.length <=
10^5`; `1 <= nums[i] <= 10^9`;
`1 <= k <= 5`. Each arm is
`fn find_x_value(nums: ref Vec[i64],
k: i64) -> Vec[i64]` (the solution arm
as `Solution.find_x_value`; the brute
arm as `find_x_value_brute`), keeping
LeetCode's own method name
(`resultArray`) for the question. The
arms also handle the out-of-constraint
empty array (answer `k` zeros). Counts
reach `n * (n + 1) / 2`, about
`5 * 10^9` at the constraint maximum,
so entries are `i64`, not 32-bit.

## Approaches

Removing a prefix and a suffix leaves
exactly a non-empty contiguous
subarray, and every non-empty subarray
arises from exactly one removal, so the
answer counts non-empty subarrays by
the remainder of their product modulo
`k`. Only remainders ever need
multiplying -- `(a * b) mod k` depends
only on `a mod k` and `b mod k` -- so
the `10^9` element bound never
overflows anything, and with `k <= 5`
there are at most five remainder states
to track. Note that a prefix-product
frequency table does *not* work here:
remainders modulo `k` are not
invertible when an element shares a
factor with `k`, so a subarray's
remainder cannot be recovered by
dividing two prefix remainders. The
three arms count the subarrays three
different ways.

| file | mechanism |
|---|---|
| `find_x_value.kara` ★ | remainder DP over subarrays ending at the current position: `dp[r]` counts subarrays ending at the previous element with product remainder `r`; extending them by `x` moves each count to `(r * x) mod k`, the one-element subarray `[x]` starts at `x mod k`, and the new `dp` is added into the result, so every subarray is counted once, at its right end; two reused `k`-buffers, O(n * k) time, O(k) space |
| `find_x_value_solution.kara` | the Solution template's arm: divide and conquer over segment summaries -- each segment carries its whole-product remainder plus prefix, suffix and subarray remainder counts, and adjacent summaries merge directly (crossing subarrays are a suffix of the left half times a prefix of the right); no left-to-right DP state; O(n * k^2) time |
| `find_x_value_brute.kara` | the statement literally: enumerate every start and end, multiply the remaining elements out one by one reducing modulo `k`, tally the remainder; no DP state, no summaries; O(n^3) time, O(k) space |
| `differential.kara` | the three arms against an independent oracle (enumerate by right end, walking the left end backwards with a running product), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written: the
harness's `Vec[(Vec[i64], i64)]` case
list destructured in the loop (the
`Vec` arrives by reference, the `k` as
a copied `i64`), `Vec.filled(k, 0)`
buffers swapped through a temporary in
the star arm, the solution arm's
`Summary` struct with three `Vec[i64]`
fields (cloned where a unit vector
seeds all three) and its recursion over
`(lo, hi)` index pairs, the brute
arm's inclusive `start..=end` range,
the oracle's `(0..=end).rev()` backward
walk, `Vec` equality (`a != b`) on
`ref Vec[i64]` parameters and a bare
`[total]` literal passed where a
`ref Vec[i64]` is expected in the
differential tally, and `map` closures
capturing `k` in the properties. No gap
was hit and no silent workaround is
hidden anywhere.

All three arms print the same 3 lines:
the three examples above plus
`([1], 1)`, `([5], 5)`, `([7], 5)`,
`([2, 3], 3)`, `([1, 1, 1], 5)`,
`([5, 5, 5], 5)`, `([1000000000], 5)`,
`([2, 2, 2, 2], 4)`, `([], 3)` (out of
constraint, answer `[0, 0, 0]`),
`([3, 1, 4, 1, 5], 3)` and
`([6, 10, 15], 5)`, in order:
`[9, 2, 4]; [18, 1, 2, 0]; [9, 6]; [1];
[1, 0, 0, 0, 0]; [0, 0, 1, 0, 0];
[2, 0, 1]; [0, 6, 0, 0, 0];
[6, 0, 0, 0, 0]; [1, 0, 0, 0, 0];
[6, 0, 4, 0]; [0, 0, 0]; [5, 6, 4];
[5, 1, 0, 0, 0]`; a big case, 50 values
in `1..=20` from the LCG (seed
`1234567`) with `k = 5` (`big case:
checksum 827154895`, the answer's
entries folded from `0`) -- long enough
to be interesting, short enough that
the brute arm's literal enumeration
stays feasible on the identical
generation; and 1000 random cases from
the LCG (seed `3524`: length in
`1..=12` drawn first, then `k` in
`1..=5`, then values in `1..=10`, the
small values forcing plenty of products
divisible by `k`) (`1000 random cases:
checksum 476225921`). The checksum
folds in each answer's entries, in
remainder order, as `check = (check *
131 + entry) % 1000000007`.
`find_x_value.py` mirrors the ★ arm
(the ending-at remainder DP) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
enumerate subarrays by their right end,
walking the left end backwards from it
while carrying the running product
remainder, tallying each subarray when
the walk reaches its left end. No
ending-at DP state (the star arm), no
segment summaries (the solution arm),
no fresh product per subarray (the
brute arm). 1000 random cases from the
LCG (seed `3524`, the same generation
as the harness: length in `1..=12`,
then `k` in `1..=5`, values in
`1..=10`).

| | property |
|---|---|
| P1 | the three arms equal the backward-walk oracle |
| P2 | the entries sum to `n * (n + 1) / 2` |
| P3 | the answer has `k` entries, none negative |
| P4 | `k = 1` answers `[n * (n + 1) / 2]` |
| P5 | scaling every element by `k` puts the whole total on remainder 0 |
| P6 | adding `k` to every element, or reducing every element modulo `k`, changes nothing |
| P7 | appending a multiple of `k` adds `n + 1` to remainder 0 and nothing elsewhere |
| P8 | prepending a multiple of `k` does the same |
| P9 | an all-ones array puts the whole total on remainder `1 mod k` |
| P10 | reversing the array changes nothing |
| P11 | joining two copies with a multiple of `k` between them doubles every entry and adds `(n + 1)^2` to remainder 0 |
| P12 | the empty array answers `k` zeros on every arm |
| P13 | a single element lands entirely on its own remainder |
| P14 | the arms agree |

All 21,000 checks pass: `1000 cases:
checksum 476225921, 21000 checks over 3
arms: 0 failures`. The checksum folds
in each oracle answer's entries as in
the harness.

## Benchmarks

The bench runs the ★ arm on 100 arrays
of length `100000` (the constraint
maximum) with `k = 5` and values in
`1..=20` from the LCG (seed `3524`),
folding each array's answer entries,
in remainder order, into the checksum.
The star arm is O(n * k) with a tiny
constant, so the workload needs tens of
millions of elements -- 10 million here,
each touching all five remainder
states -- before the DP is measurable
at all. Every implementation is
expected to print `100 arrays: checksum
757635009`; that sink was derived from
an independent Python replica of the
generation and DP (cross-checked
against the generic DP on small cases),
and `bench.sh` checks the compiled Kara
sink against the Rust, C and Go mirrors
before timing. Generation is inside the
timed region for every implementation;
it draws the same 10 million values the
DP then scans, so generation and DP are
the same order of work.
BENCHTAB

Measured by hand under the build lock (load about 2.2, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 184 ms, Rust 187 ms (175 ms overflow-checks), C 165 ms, Python 13.86 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.


