# 1885. Count Pairs in Two Arrays

Given two integer arrays `nums1` and `nums2` of length `n`, count the
pairs of indices `(i, j)` such that `i < j` and `nums1[i] + nums1[j] >
nums2[i] + nums2[j]`. Return the number of pairs satisfying the
condition.

```
nums1 = [2,1,2,1],  nums2 = [1,2,1,2]    ->  1
nums1 = [1,10,6,2], nums2 = [1,4,1,5]    ->  5
```

**Constraints:** `n == nums1.length == nums2.length`, `1 <= n <= 10^5`,
`1 <= nums1[i], nums2[i] <= 10^5`.

The arms are `fn count_pairs(nums1: Vec[i64], nums2: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `count_pairs.kara` ★ | a pair is good when its two differences `nums1[i] - nums2[i]` sum above zero, whatever their order; the differences sorted and two ends walked in, as a largest that beats the smallest beats every one between them. O(n log n) |
| `count_pairs_binary.kara` | the differences sorted, and for each the later ones that beat it found by `partition_point`. O(n log n) |
| `count_pairs_counting.kara` | the differences counted by value over the range they span, and each value paired with the count of values above its negation, each pair met twice. O(n + max) |
| `count_pairs_fenwick.kara` | the differences in their own order, each paired with the earlier ones above its negation, counted in a Fenwick tree over the sorted distinct differences. O(n log n) |
| `count_pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ walk over `usize` ends), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1 5`);
seven edges, one place, two places whose sums tie, the pair just above
and just below a tie, every difference positive, every one negative, and
equal arrays (`0 0 1 0 6 0 0`); the constraints' most, 10^5 places at
random up to 32768, every difference 10^5 - 1, and differences
alternating 1 and -1 (`the most: 2512503432 4999950000 1249975000`); and
3000 random cases of 1 to 12 places of numbers from 1 to 6 (`3000 random
cases: 527 with no pair, checksum 124642101`). `count_pairs.py` mirrors
the ★ arm, and its output is byte-identical; Python's check of every
pair `i < j` agrees with it on 3000 more random cases. Every arm gives
the same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The counting arm was first written over the constraints' whole range,
the differences offset by 10^5, and it was right, but its two tables of
2 * 10^5 entries for each call took the differential's 10^4 calls to 9.5
s compiled; it counts over the differences' own span instead. The Rust
solution takes 14 fixes by `karac fix`'s count, and its diff is: `struct
Solution {}` added; `Vec<i32>` to `Vec[i32]` three times;
`sort_unstable()` to `sort()`; `let (mut l, mut r) = (0usize,
d.len() - 1)` to `let mut (l, r) = (0, d.len() - 1)`; `(r - l) as i64`
to `r - l`, as an index is an `i64`; and in the harness, `Solution::` to
`Solution.`. The solution takes `i32`s, so its harness narrows the
lists. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every pair `i < j` tried, and counted when `nums1[i] +
nums1[j] > nums2[i] + nums2[j]`. It runs 2000 random cases drawn as the
harness draws them. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the places in reverse order hold the same pairs |
| P3 | the good pairs, the good pairs with the arrays swapped, and the pairs whose sums tie are every pair |
| P4 | between none and every pair, and no fewer once every number of `nums1` is one higher |
| P5 | a place whose difference beats every other's pairs with each of them |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 849500966, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a pair whose sums are equal counted as good | P1 1357, P3 1357, P6 5428 |
| M2 | ★: the pair of the two ends left out of each count | P1 1623, P3 1799, P5 2000, P6 6492 |
| M3 | binary: a difference paired with itself | P1 1775, P3 1973, P4 309, P5 2000, P6 1775 |
| M4 | binary: a pair summing to zero counted as good | P1 1357, P3 1357, P6 1357 |
| M5 | counting: a difference of zero taken to pair with itself | P1 1172, P3 1231, P4 81, P5 85, P6 1172 |
| M6 | counting: each value counted as above itself | P1 1386, P3 1628, P4 221, P5 1558, P6 1386 |
| M7 | fenwick: an earlier difference equal to the negation counted as good | P1 1357, P3 1357, P6 1357 |
| M8 | fenwick: each difference recorded one place too high | P1 1633, P2 940, P3 1755, P6 1633 |
| M9 | solution: each count one too many | P1 1623, P3 1799, P4 210, P5 2000, P6 1623 |
| M10 | solution: the walk stopped with the two ends a place apart | P1 762, P3 1157, P5 179, P6 762 |

## Benchmarks

The bench builds 20 pairs of arrays of 10^5 numbers up to 32768 once, and
makes 200 calls of the ★ arm, each call's pair drawn from the checksum
so far. Each call is handed the lists themselves, not copies, and sorts
its differences with each language's own sort: C's `qsort`, Rust's
`sort_unstable`, the algorithm Kāra's integer `sort` uses, and Go's
`slices.Sort`. It checks clean as first written. Every implementation
prints `200 calls: checksum 556918278`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.53 s against Rust's 0.48 s (0.53 s with overflow checks
on), C's 2.9 s and Go's 2.1 s; Python takes 9.6 s.
