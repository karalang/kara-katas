# 3487. Maximum Unique Subarray Sum After Deletion

You are given an integer array `nums`. You are allowed
to delete any number of elements from `nums` without
making it empty. After performing the deletions,
select a subarray of `nums` such that all elements in
the subarray are unique and the sum of the elements
in the subarray is maximized. Return the maximum sum
of such a subarray.

```
nums = [1,2,3,4,5]        ->  15
nums = [1,1,0,1,1]        ->  1
nums = [1,2,-1,-2,1,0,-1] ->  3
```

**Constraints:** `1 <= nums.length <= 100`;
`-100 <= nums[i] <= 100`. Each arm is `fn
max_sum(nums: Vec[i64]) -> i64` (the solution arm as
`Solution.max_sum`; the brute arm as `max_sum_brute`),
keeping LeetCode's own method name (`maxSum`) for the
question.

## Approaches

Deletions are free, so contiguity in the original
array never binds: any set of elements can be made
into a subarray by deleting everything else and
selecting the whole remainder, and every selectable
subarray is such a set. The best unique subarray
therefore keeps each distinct positive value exactly
once and drops every non-positive value and every
duplicate copy. The one exception is an array with no
positive value: the remainder must stay non-empty, so
the answer is the largest element alone -- `0` when a
zero is present, the least negative otherwise. The
three arms differ only in how they recognise a
distinct positive value.

| file | mechanism |
|---|---|
| `maximum_unique_subarray_sum_after_deletion.kara` ★ | one pass with a `Set[i64]` of the positive values already counted, tracking the largest element in the same pass for the no-positive case; O(n) expected |
| `maximum_unique_subarray_sum_after_deletion_solution.kara` | the Solution template's arm: sort a copy, answer the last element when it is not positive, otherwise sum the positive values that differ from their predecessor, duplicates recognised by adjacency; O(n log n) |
| `maximum_unique_subarray_sum_after_deletion_brute.kara` | no set, no sort: a positive value contributes exactly at its first occurrence, decided by scanning every earlier element for an equal one; O(n^2) |
| `differential.kara` | the three arms against a literal oracle that enumerates every non-empty survivor mask and every subarray of the survivors, twelve more properties |

Idiomatic probing notes. Everything probed worked as
written: `Set[i64]` with `seen.contains(x)` and
`seen.insert(x)`, iterating `nums.iter()` with the
element used directly as an `i64`, `nums.clone()` then
`sort()` on the copy, early `return` inside the
`Solution` impl, bit tests `(mask >> i) & 1` and
`1 << n` in the oracle, and
`nums.iter().rev().cloned().collect()`,
`nums.iter().map(|x| x * 2).collect()` and
`nums.iter().filter(|x| x >= 0).cloned().collect()` in
the differential. One arithmetic correction, from a
probe: Kara's `%` is truncated (`-5 % 3 == -2`) where
the Python mirror's `%` is floored, and answers here
can be as low as `-100`, so every checksum folds
`got + 100` -- the shift by the constraint floor --
instead of `got`, keeping all mirrors identical. No
feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[5]`, `[-5]`, `[0]`, `[0,0]`,
`[-3,-1,-7]` (all negative), `[5,5,5]` (one distinct
positive), `[100,-100,100]` and `[-100]` (the
constraint extremes), `[100,99,98]`, `[2,-1,2,-1,3]`,
`[0,-1]`, `[-1,0,-2]`, `[7,7,7,7]`, `[-2,-2]`,
`[1,-100,2,-100,3]`, `[10,20,10,20,30]` and
`[-100,-99]`, the answers space-joined (`15 1 3 5 -5
0 0 -1 5 100 -100 297 5 0 0 7 -2 6 60 -99`); a big
case, 20 instances of `n = 1000` values in `-100..100`
from the LCG (seed 1234567), sized so the brute arm's
first-occurrence scan still finishes while the star
and solution arms are near-linear at and beyond the
constraint maximum, which answers `big case: checksum
266348642`; and 1000 random cases from the LCG (seed
3487: `n` in `1..12`, then each value in `-3..5`, a
narrow range so duplicates, zeros and all-nonpositive
arrays are all common) (`1000 random cases: checksum
937306775`). The checksums fold in each answer as
`check = (check * 131 + got + 100) % 1000000007`.
`maximum_unique_subarray_sum_after_deletion.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: enumerate every non-empty set
of survivors (a mask over the indices; the complement
is deleted), then every subarray of the survivors in
order, keep the subarrays whose elements are pairwise
distinct, and take the largest sum -- exactly as the
statement reads, with no distinct-positives shortcut
and no maximum fallback. 1200 random cases from the
LCG (seed 3487: `n` in `1..9`, then each value in
`-3..5`, so duplicates, zeros and all-nonpositive
arrays are all common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is at least the largest element and at most the positive sum counted with duplicates |
| P3 | the answer is negative exactly when every value is, zero exactly when the largest value is zero |
| P4 | reversing the order changes nothing |
| P5 | appending a duplicate of an existing element changes nothing |
| P6 | appending `-100` changes nothing |
| P7 | appending `0` lifts an all-negative answer to `0`, otherwise changes nothing |
| P8 | appending a fresh `100` adds it to the distinct positives, or stands alone when there were none |
| P9 | doubling every element doubles the answer |
| P10 | deleting every negative element up front changes nothing |
| P11 | sorting the input changes nothing |
| P12 | keeping only first occurrences changes nothing |
| P13 | the arms agree |

All 19,200 checks pass: `1200 cases: checksum
782011979, 19200 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 100 random instances of
`n = 20000` values in `-5000..5000` from the LCG
(seed 3487), folding each answer into the checksum.
The value range is widened past the constraints
(`-100..100`) so the set holds thousands of distinct
positives instead of saturating at 100 and answering
the same sum every case. Every implementation prints
`100 random cases: checksum 945141073`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors, and `bench.sh` checks the compiled Kara sink
against the mirrors before timing. Generation is
inside the timed region for every implementation; per
case it builds 20000 values and probes the set for
each positive one (a flat open-addressing hash table
in the C mirror, where the other mirrors use a set
type), so generation and the set pass are the same
order of magnitude. The Go mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 69 ms, Rust 59 ms (62 ms overflow-checks), C 32 ms, Python 1.19 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
