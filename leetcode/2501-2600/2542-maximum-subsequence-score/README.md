# 2542. Maximum Subsequence Score

You are given two **0-indexed** integer arrays `nums1` and `nums2` of
equal length `n` and a positive integer `k`. You must choose a
**subsequence** of indices from `nums1` of length `k`.

For chosen indices `i0`, `i1`, ..., `ik - 1`, your **score** is defined
as:

- The sum of the selected elements from `nums1` multiplied with the
  **minimum** of the selected elements from `nums2`.
- It can be defined simply as: `(nums1[i0] + nums1[i1] + ... +
  nums1[ik - 1]) * min(nums2[i0], nums2[i1], ..., nums2[ik - 1])`.

Return the **maximum** possible score.

A **subsequence** of indices of an array is a set that can be derived
from the set `{0, 1, ..., n-1}` by deleting some or no elements.

```
nums1 = [1,3,3,2], nums2 = [2,1,3,4], k = 3          ->  12
nums1 = [4,2,3,1,1], nums2 = [7,5,10,9,6], k = 1     ->  30
```

**Constraints:** `n == nums1.length == nums2.length`;
`1 <= n <= 10^5`; `0 <= nums1[i], nums2[j] <= 10^5`; `1 <= k <= n`.

## Approaches

Taken by `nums2` from the largest down, every index seen before `i` has
a `nums2` at least as large, so with `i` as the minimum the best sum is
the `k` largest `nums1` seen so far.

| file | mechanism |
|---|---|
| `score.kara` ★ | the indices sorted by `nums2` from the largest down (`sort_by_key`), and a smallest-first `PriorityQueue` of the `k` largest `nums1` seen, with their sum; each full queue a candidate with the current `nums2`. O(n log n) |
| `score_sorted.kara` | the ★ arm's pass with the `k` largest kept in an ascending `Vec`, each value put in at its `partition_point` and the smallest `remove`d from the front. O(n k) |
| `score_naive.kara` | each index tried as the minimum: the other `k - 1` from those whose `nums2` is at least as large, the largest `nums1` among them. O(n^2 log n) |
| `score_rec.kara` | recursion: the ★ arm's pass as a recursion along the order, the queue lent down the calls by `mut ref`, the sum and the best carried; tail calls, as deep as the arrays are long |
| `score_iter.kara` | iterators: the pairs `zip`ped, sorted by `nums2` from the largest down, and a `fold` that carries the queue, the sum and the best in a tuple through them |
| `score_solution.kara` | LeetCode's Rust template: two `Vec<i32>` and an `i32` in, `i64` out; the pairs sorted by `sort_unstable_by` and Rust's max-first `BinaryHeap` made smallest first with `Reverse`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more (a lone pair with a `nums2` of 0, a `nums1` of zeros, ties
throughout, the constraint's top, and a large `nums1` whose `nums2` is
too small to take); then 2000 random cases of 1 to 8 values to 9, and
20 of 1 to 1000 values to 10^5, each with a `k` from 1 to n, as a total
and a checksum. `score.py` mirrors the ★ arm and its output is
byte-identical, and the mirror was checked on 3000 random cases of 1 to
7 values against every choice of `k` indices, and the two agreed on
every case. The naive arm runs in under five seconds under `karac
__mir-run` at 1000 values; the bench takes cases of 10^5.

## Check and fix

`check` reported nothing on the five Kāra arms as first written,
including the iter arm's `fold` over a tuple of a queue and two sums,
whose closure rebinds the queue `let mut heap = heap;` to push and pop.

The template wrote `use std::cmp::Reverse;`, `use
std::collections::BinaryHeap;`, `struct Solution;`, `Vec<i32>` twice
and `Vec<(i32, i32)>`, a `&a.1` argument and `BinaryHeap::new()`.
`check` reports those 8 errors and `karac fix` carries the arm in one
call, reporting 21 edits: both `use` lines deleted, `PriorityQueue.new()`
for the heap, and every `Reverse(..)` taken off (Kāra's queue pops the
smallest first), `sort_by` for `sort_unstable_by`, `k as i64` for `k as
usize`, `own` on the two parameters that `into_iter` consumes, and the
`as i64` casts on `i32` values dropped, since they widen on their own.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every choice of `k` indices, as a bit mask, its sum times its
minimum. It checks 300 random cases of 1 to 7 values to 9 with `k` from
1 to n, 50 whose `nums2` holds only 1 and 2, and 50 whose `nums1` holds
only 0 and 1; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | both arrays reversed: the same answer |
| P3 | `k` = n: the whole sum times the whole minimum |
| P4 | `k` = 1: the largest product of a pair |
| P5 | a pair (0, 0) appended: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 16169: checksum 66018401,
14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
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
| M3 | ★: a score taken before the queue is full | P1 109, P3 261, P6 109 |
| M4 | ★: the popped value not taken off the sum | P1 117, P4 265, P6 117 |
| M5 | ★: the queue holds one more than `k` | P1 321, P3 278, P4 360, P6 321 |
| M6 | sorted: the largest taken off | P1 87, P2 64, P4 141, P6 87 |
| M7 | sorted: the order ascending | P1 278, P3 319, P4 187, P6 278 |
| M10 | sorted: the sum not raised by a value put in at the front | P1 333, P2 115, P3 256, P4 350, P6 333 |
| M11 | naive: the others strictly larger | P1 63, P3 59, P6 63 |
| M13 | naive: the index itself among its others | P1 246, P3 306, P6 246 |
| M14 | naive: `k` others, not `k - 1` | P1 241, P3 278, P4 184, P6 241 |
| M16 | rec: the walk ends one early | P1 142, P2 21, P3 278, P4 72, P5 142, P6 142 |
| M17 | rec: the best only from the last step | P1 211, P4 297, P5 278, P6 211 |
| M18 | rec: the sum restarted from the value let in | P1 249, P2 112, P3 219, P4 114, P6 249 |
| M21 | iter: the pairs by `nums1` | P1 238, P2 44, P3 212, P4 187, P6 238 |
| M23 | iter: the best also `nums2` squared | P1 98, P3 41, P4 234, P6 98 |
| M25 | iter: the best seeded with 1 | P1 36, P3 122, P4 16, P6 36 |
| M27 | solution: the score taken before the pop | P1 113, P4 262, P6 113 |
| M28 | solution: `k` one less | P1 359, P3 323, P4 384, P6 359 |

P1 and P6 kill all seventeen, P4 fourteen, P3 thirteen, P2 five and P5
two. P5 kills only the rec arm's two edits that end on the last step:
the (0, 0) pair comes last in the order, and an arm that answers from
the last step answers 0.

One edit was replaced: the template's best taken with `b.min(sum)` was
refused by `check`, an `i64` sum where the `i32` `min` wants its own
type. It became the edit listed above as M31, which is not kept.

Fourteen are not kept, and none survives. Ten fail exactly as a kept
one: the ★, rec and template arms' order ascending and the sorted and
rec arms' score with the first index's `nums2` (M1, M9, M19, M30) as the
sorted arm's ascending order (M7); the ★ and iter arms' largest-first
queue, the sorted arm's value put at the front and the iter arm's queue
never trimmed (M2, M8, M22, M24) as the sorted arm's largest taken off
(M6); the template's pairs by `nums1` (M26) as the iter arm's (M21); and
its popped value never taken off (M29) as the ★ arm's (M4). The other
four (M12, M15, M20, M31) fail in ways of their own, in arms that
already hold their kept edits.

## Verification

Every arm prints the same output as `score.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 0.6 s, the naive arm 4.4 s, and the
differential 1.0 s; under `karac __mir-llvm-asan` the arms take 0.5 to
0.9 s and the differential 0.9 s.

## Benchmarks

The bench builds 20 cases of 10^5 pairs of values to 10^5 once from its
own generator, each with a `k` from 1 to 10^5, then makes 10 passes.
Each pass asks every case, starting at an offset the checksum so far
picks, and folds each answer plus the pass into the checksum. The bench
reads each case as `let (nums1, nums2, k) = ref cases[..]`. The bench
uses the ★ arm in all five languages, each sorting the indices and
keeping its heap per call: C with `qsort` and a hand-written binary
heap, Rust's `sort_by_key` and `BinaryHeap` of `Reverse`, Go's
`slices.SortStableFunc` and `container/heap`, and Python's `sorted` and
`heapq`. Ties in `nums2` may come in any order without changing the
answer. Every implementation prints `10 passes over 20 cases of 100000
pairs: checksum 83289261`.

BENCHTAB
