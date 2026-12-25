# 2519. Count the Number of K-Big Indices

Given a **0-indexed** integer array `nums` and a positive
integer `k`, an index `i` is **k-big** if at least `k`
indices `j < i` have `nums[j] < nums[i]` and at least `k`
indices `j > i` have `nums[j] < nums[i]`. Return the
number of k-big indices.
Constraints: `1 <= nums.length <= 10^5`,
`1 <= nums[i], k <= nums.length`.

```
nums = [2,3,6,5,2,3], k = 2  ->  2
nums = [1,1,1],       k = 3  ->  0
```

In the first, indices `2` (value `6`, smaller values `2, 3`
before it and `5, 2, 3` after it) and `3` (value `5`,
`2, 3` before and `2, 3` after) are the 2-big indices. In
the second every value is equal, and equal values never
count as smaller, so no index has even one smaller value
on either side. That strictness is the whole subtlety:
both side counts are counts of values strictly below
`nums[i]`, so duplicates of the current value contribute
nothing wherever they stand. A k-big index also needs `k`
indices on each side, so it lies in `k..n-k` and there are
at most `n - 2k` of them -- none at all when `2k >= n`.
The empty array, outside the stated constraints, answers
`0` in all arms so the harnesses can exercise it.

Each arm answers the same two questions per index -- how
many strictly smaller values stand before it, and how
many after it -- with a different data structure. The
star arm compresses the values to their ranks among the
sorted distinct values and sweeps a Fenwick tree in both
directions, each query reading the prefix below the
current rank. The solution arm keeps a `SortedMap` of
value counts and sums the counts over the keys below the
current value. The brute arm counts both sides literally.
The stated bound `nums[i] <= n` would let the star arm
index its tree by value directly; compressing first makes
it independent of that bound and exactly as wide as the
number of distinct values.

Each arm is `fn k_big_indices(nums: Vec[i64], k: i64) ->
i64` (the solution arm as `Solution.k_big_indices`; the
brute arm as `k_big_indices_brute`).

## Approaches

| file | mechanism |
|---|---|
| `k_big.kara` ★ | coordinate compression plus Fenwick tree both passes: each element becomes its 1-based rank among the sorted distinct values (`sort`/`dedup`/`binary_search`), a left-to-right pass records indices with at least `k` smaller values before them (prefix below the rank), a right-to-left pass over a fresh tree counts those also reaching `k` after them. O(n log n) |
| `k_big_solution.kara` | the Solution template's arm: a `SortedMap[i64, i64]` of counts in each direction; the smaller count is the sum over `seen.range(i64.MIN, x)`, walked because the map has no rank query (below). O(n * d) for d distinct values |
| `k_big_brute.kara` | the definition literally: for every index, count the strictly smaller values before it and after it in full, no early exit, and count the index when both reach `k`. O(n^2), harness keeps n <= 12 |
| `differential.kara` | the three arms against a literal oracle (two filtered counts per index), seven more properties |

Probing notes: the one gap is order statistics on
`SortedMap` -- there is no rank or prefix-count query, so
the solution arm cannot ask the map how many seen values
lie below `x` in logarithmic time and instead sums
`seen.range(i64.MIN, x)` entry by entry, which is what
makes that arm O(n * d) rather than O(n log n). Repro:
`m.rank(3)` on a `SortedMap[i64, i64]` fails `karac
check` with `error[E0236]: no method 'rank' on type
'SortedMap'` (and likewise `count_less`; ledger
row B-2026-12-24-13). Everything else idiomatic
works as written: `sort` then `dedup` for the
distinct values, `distinct.binary_search(x).unwrap() + 1`
for the rank inside a `map`/`collect`, `Vec.filled(n,
false)` for the left-pass record, `(0..n).rev()` for the
right-to-left passes, `seen.get(x).unwrap_or(0)` for the
count update, a `(Vec[i64], i64)` tuple return from the
harness's `random_case`, `n.min(4)` bounding `k`, and the
oracle's `(0..i).filter(|j| nums[j] < nums[i]).count()`.
A probe beyond the arms also checks and runs:
`PriorityQueue.max_first()` with `push`/`peek`/`pop`, the
bounded-heap-of-k-smallest route, which none of the arms
needed. No silent workaround was needed anywhere; the
only gap is the missing `SortedMap` rank query, and the
solution arm's range sum is the documented cost of it.

The three arms print the same 3 lines: the examples above
plus a singleton, the empty array, a peak reaching `k = 1`
but not `k = 2`, a valley, a plateau of two equal peaks
(both counted, since equals do not block each other),
all-equal, strictly rising and strictly falling arrays
(nothing on one side is ever smaller), two longer cases
at `k = 1` and `k = 2`, and the first example again at
`k = 1` and `k = 3`
(`2 0 0 0 1 0 0 1 0 2 0 0 0 4 1 2 3 3 0`); every array of
length 0..7 over `{1, 2, 3}` at each of `k = 1, 2, 3`
(`big sweep: 9840 cases, 7038 k-big indices in all,
checksum 257554939`); and 2000 random cases from the LCG
(1..12 elements, values 1..8, `k` in 1..min(n, 4))
(`2000 random cases: 2059 k-big indices in all, checksum
298180688`). Every checksum folds in the answer via
`(check * 131 + got) % 1000000007`. `k_big.py` mirrors
the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
the literal oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between 0 and `n - 2k`, and 0 when `2k >= n` |
| P3 | reversing the array changes nothing (the two sides swap) |
| P4 | adding 10 to every element changes nothing (only strict order is read) |
| P5 | doubling every element changes nothing |
| P6 | `k + 1` answers no more than `k` |
| P7 | appending or prepending a new largest element changes nothing (it is smaller than nothing there, and its outer side is empty) |
| P8 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 503109164,
18000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random cases from the LCG
(1..32768 elements each -- the LCG's output range -- `k`
in 1..100, values 1..32768, about 1.7 million elements in
all; the values are not held to the stated `nums[i] <= n`
bound, which the compression makes irrelevant). Every
implementation prints `100 random cases: checksum
843046369`.

BENCHTAB

Measured by hand under the build lock (load average about 1.6; mins in parentheses), medians of 5 runs after warmup, Python 3: Kara 323.7 ms (322.4), Rust 255.6 ms (254.5), C 637.5 ms (634.6), Python 6618 ms. Generation is inside the timed region for every implementation.

The Go mirror is
written but untested -- no Go toolchain on this machine.
