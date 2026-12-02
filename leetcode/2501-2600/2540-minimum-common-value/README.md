# 2540. Minimum Common Value

Given two integer arrays `nums1` and `nums2`, sorted in non-decreasing
order, return the **minimum integer common** to both arrays. If there is
no common integer amongst `nums1` and `nums2`, return `-1`.

Note that an integer is said to be **common** to `nums1` and `nums2` if
both arrays have **at least one** occurrence of that integer.

```
nums1 = [1,2,3], nums2 = [2,4]            ->  2
nums1 = [1,2,3,6], nums2 = [2,3,4,5]      ->  2
```

**Constraints:** `1 <= nums1.length, nums2.length <= 10^5`;
`1 <= nums1[i], nums2[j] <= 10^9`; both arrays are sorted in
non-decreasing order.

## Approaches

| file | mechanism |
|---|---|
| `common.kara` ★ | two pointers, one in each array: equal values are the answer, since every value passed was smaller than something in the other array and not in it; otherwise the smaller value is passed. O(n + m) |
| `common_search.kara` | each value of the shorter array, smallest first, looked up in the longer with `binary_search`; the first found is the answer. O(n log m), n the shorter |
| `common_naive.kara` | the statement as written: every value of the first array against every value of the second, the smallest equal pair kept. O(n m) |
| `common_rec.kara` | recursion: the ★ arm's pointers as a recursion on the two arrays' remainders (`a[1..]`), equal heads the answer, the smaller head dropped; tail calls, as deep as the arrays are long together |
| `common_iter.kara` | iterators: the second array `collect`ed into a `Set`, and the first value of the first array the set holds `find`s the answer. O(n + m) |
| `common_solution.kara` | LeetCode's Rust template: two `Vec<i32>` in, `i32` out; the ★ arm's pointers over `usize` indices, the values compared with `cmp` and a `match` on the `Ordering`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and five
more (no common value, one value each, repeats, the second array's last
value, and 10^9, the constraint's top); then 2000 random pairs of 1 to 8
values to 12, 20 of 1 to 1000 values to 10^6 and 20 to 10^4, as how
many have a common value, their sum, and a checksum. `common.py`
mirrors the ★ arm and its output is byte-identical, and the mirror was
checked on 3000 random pairs of 1 to 8 values to 12 against the
smallest value of the two arrays' sets' intersection, and the two
agreed on every case. The harness stays at 1000 values so that the
naive arm runs in under seven seconds under `karac __mir-run`; the
bench takes arrays of 10^5.

## Check and fix

`check` reported nothing on the ★, naive, rec and iter arms as first
written.

The search arm asked `long.binary_search(x).is_ok()`, Rust's spelling,
where `binary_search` returns a `Result`. Kāra's returns an `Option`
(docs/library/collections.md), so `check` warned that `is_ok()` on an
`Option` is deprecated and means `is_some()`, with that rewrite as its
machine fix. `karac fix` applied it, and a second call finds nothing.

The template wrote `use std::cmp::Ordering;`, `struct Solution;`,
`Vec<i32>` twice, `let (mut i, mut j) = (0usize, 0usize);`, `&&`, a
`&nums2[j]` argument, `Ordering::Equal`, `Ordering::Less`,
`Ordering::Greater` and a `Solution::get_common` call. `check` reports
those 12 errors and `karac fix` carries the arm in one call, reporting
18 edits: the `use` line deleted (`Ordering` is in the prelude), `let
mut (i, j) = (0, 0)`, and the adapter's `as i64` dropped, since the
`i32` widens on its own. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every value of the first array looked for in the second with
`contains`, the smallest found kept. It checks 300 random pairs of 1 to
8 values to 12, 50 that share nothing (odd values against even), and 50
of values to 3; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the arrays swapped: the same answer |
| P3 | a 0 put in front of both: 0 |
| P4 | a value larger than any (100) appended to both: the same answer, or 100 when there was none |
| P5 | every value written twice: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, 245 with a common value: checksum
396810220, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the count and checksum of the literal answers were
checked against a Python reading of the statement. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: both pointers moved on a mismatch | P1 134, P4 248, P6 134 |
| M4 | ★: none found is 0 | P1 155, P4 155, P6 155 |
| M5 | ★: the walk starts at the first array's second value | P1 94, P2 92, P3 400, P5 94, P6 94 |
| M6 | search: the next value looked for | P1 252, P2 39, P3 224, P4 128, P6 252 |
| M8 | search: the longer searched but its last value | P1 24, P2 5, P4 179, P5 24, P6 24 |
| M9 | search: the shorter walked but its first value | P1 116, P2 13, P3 400, P5 116, P6 116 |
| M12 | naive: a value at most one of the second counted common | P1 252, P2 324, P4 27, P6 252 |
| M13 | naive: the inner walk stops at the first value not equal | P1 123, P2 91, P4 278, P6 123 |
| M14 | naive: the second array but its first value | P1 86, P2 92, P3 400, P5 86, P6 86 |
| M17 | rec: both heads dropped on a mismatch | P1 79, P2 138, P4 154, P6 79 |
| M18 | rec: the head compared with the second array's last | P1 186, P2 82, P3 400, P4 129, P6 186 |
| M20 | rec: equal heads give the next value | P1 137, P2 159, P3 400, P4 46, P5 137, P6 137 |
| M21 | iter: the last value the set holds | P1 112, P3 245, P4 245, P6 112 |
| M22 | iter: the first value the set does not hold | P1 400, P2 389, P3 400, P4 44, P6 400 |
| M25 | iter: the set built from the first array's own values | P1 153, P2 267, P6 153 |
| M27 | solution: `Equal` moves on instead of answering | P1 245, P3 400, P4 400, P6 245 |
| M30 | solution: none found is the first pointer less one | P1 128, P2 130, P4 128, P5 128, P6 128 |

P1 and P6 kill all seventeen, P2 and P4 thirteen each, P3 nine and P5
six.

Four of the edits were replaced, all equivalent. The search arm's
shorter and longer arrays swapped still finds the smallest common
value, since the walk is over sorted values either way. The naive
arm's first common value kept and its value less than the best counted
common change nothing, because the first array is walked in order, so
the first common value found is already the smallest, and no later
value is less than it. And the rec arm ending its walk at a one-value
array, with that value looked for in the other, answers the same. They
became the edits listed above as M6, M12, M13 and M18.

Fourteen are not kept, and none survives. Three fail exactly as a kept
one: the search and naive arms' last or largest common value (M7, M11)
as the iter arm's last value the set holds (M21), and the iter arm's
set without the second array's first value (M23) as the naive arm's
(M14). Six fail exactly as one another: the larger value passed, in
the ★, rec and template arms and the template's compare reversed (M1,
M16, M26, M28), and the walk ended at the last value of one array (M2,
M15). The other five (M10, M19, M24, M29, M31) fail in ways of their
own, in arms that already hold their kept edits.

## Verification

Every arm prints the same output as `common.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.5 s and the naive arm 6.8 s; under
`karac __mir-llvm-asan` the arms take 0.4 to 1.3 s.

## Benchmarks

The bench builds 40 pairs of sorted arrays once from its own generator:
10^5 even values to 10^9 against 10^5 odd ones, and one value to 10^9
put in both, so that the walk runs until it reaches that value. It then
makes 10 passes. Each pass asks every pair, starting at an offset the
checksum so far picks, and folds each answer plus the pass into the
checksum. The bench reads each case as `let (a, b) = ref cases[..]`.
The bench uses the ★ arm in all five languages. Every implementation
prints `10 passes over 40 pairs of 100001 values: checksum 352332006`.

BENCHTAB
