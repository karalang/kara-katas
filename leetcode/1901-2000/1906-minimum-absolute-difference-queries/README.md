# 1906. Minimum Absolute Difference Queries

The minimum absolute difference of an array `a` is defined as the
minimum value of `|a[i] - a[j]|`, where `0 <= i < j < a.length` and
`a[i] != a[j]`. If all elements of `a` are the same, the minimum
absolute difference is `-1`.

For example, the minimum absolute difference of the array `[5,2,3,7,2]`
is `|2 - 3| = 1`. Note that it is not `0` because `a[i]` and `a[j]` must
be different.

You are given an integer array `nums` and the array `queries` where
`queries[i] = [li, ri]`. For each query `i`, compute the minimum
absolute difference of the subarray `nums[li...ri]` containing the
elements of `nums` between the 0-based indices `li` and `ri`
(inclusive).

Return an array `ans` where `ans[i]` is the answer to the `ith` query.

A subarray is a contiguous sequence of elements in an array.

The value of `|x|` is defined as `x` if `x >= 0`, and `-x` if `x < 0`.

```
nums = [1,3,4,8],       queries = [[0,1],[1,2],[2,3],[0,3]]   ->  [2,1,4,1]
nums = [4,5,2,2,7,10],  queries = [[2,3],[0,2],[0,5],[3,5]]   ->  [-1,1,1,3]
```

**Constraints:** `2 <= nums.length <= 10^5`, `1 <= nums[i] <= 100`, `1
<= queries.length <= 2 * 10^4`, `0 <= li < ri < nums.length`.

The arms are `fn min_difference(nums: Vec[i64], queries: Vec[Vec[i64]])
-> Vec[i64]`. The harness also asks ranges of one place, `li == ri`,
which the constraints leave out; each arm answers them `-1`, as the
definition reads.

## Approaches

| file | mechanism |
|---|---|
| `min_difference.kara` ★ | a running count of each value, 1 to 100, before every place, kept as a fixed `[0; 101]` copied forward; a value is present in a range when its count grows across it, and the values present are walked in order for the least gap. O((n + q) * 100) |
| `min_difference_positions.kara` | each value's places in order; a value is present when the first of its places at the range's start or after, found by `partition_point`, is inside the range. O(q * 100 log n) |
| `min_difference_masks.kara` | the values in each run of 2^k places as the bits of a `u128`, in a sparse table of unions; a range is the union of two runs that cover it, its set bits walked with `trailing_zeros`. O(n log n + q * 100) |
| `min_difference_mo.kara` | Mo's order: the ranges sorted by their start's block of about √n places, then by their end, and one window of counts slid from each range to the next. O((n + q) √n + q * 100) |
| `min_difference_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ counts in `[i32; 101]` arrays, `i32::MAX` for no gap), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[2, 1, 4,
1] [-1, 1, 1, 3]`); five edges, two equal places, 1 and 100 and the
range of 100 alone, one value repeated, the same value at both ends of a
range of others with a range of one place, and 1 between two 100s (`[-1]
[99, -1] [-1, -1] [11, 20, -1] [99, 99]`); the constraints' most, 10^5
places at random from 1 to 100 under 2 * 10^4 random ranges, each
within the first 32768 places, with the answers folded, the same places
under 2 * 10^4 ranges of one place each with how many answer -1, and
10^5 places of 1 and 100 alternating under
the whole range 2 * 10^4 times with the first and last answers (`the
most: 881140887 20000 99 99`); and 3000 random cases of 2 to 10 places
from 1 to 12, each under 1 to 6 random ranges (`3000 random cases: 2613
ranges of one value, checksum 766441739`). `min_difference.py` mirrors
the ★ arm, and its output is byte-identical. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★ and Mo arms and the harness check clean as first
written. The positions arm takes one fix: `present.windows(2).map(..)`
to `present.windows(2).into_iter().map(..)`, as `windows` builds a `Vec`
and an adaptor needs its iterator (`E0236`). The masks arm takes one,
from a warning: `bits.trailing_zeros() as i64` to
`bits.trailing_zeros()`, as the count is already an `i64` (`W0309`). The
Rust solution takes 28 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<i32>` and `Vec<Vec<i32>>` to `Vec[..]`;
`vec![[0i32; 101]; n + 1]` to `Vec.filled(n + 1, [0i32; 101])`;
`Vec::with_capacity` to `Vec.with_capacity`; `i32::MAX` to `i32.MAX`
twice; and in the harness, `Vec<..>` to `Vec[..]`, `|&x|` to `|x|` three
times, and `Solution::` to `Solution.`. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every pair of places `i < j` in the range whose values
differ, the least of their absolute differences, or -1 when there is
none. It runs 2000 random cases of 2 to 10 places, every second from 1
to 6 and the rest from 1 to 100, each under 1 to 6 random ranges. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the places in reverse, each range mirrored, give the same answers |
| P3 | each value `v` turned to `101 - v` keeps every difference, and so the answers |
| P4 | a range without its first place has no smaller answer, and a range of one value leaves one value without its first place |
| P5 | -1 exactly when the range holds one value, and otherwise the difference of two values it holds |
| P6 | the ★ arm's answers |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 324513966, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum,
and its own check of every pair agrees on every case.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the range's last place left out of its counts | P1 1545, P2 1183, P5 1241, P6 6180 |
| M2 | ★: the largest gap between neighbouring values kept, not the least | P1 1236, P4 366, P6 4944 |
| M3 | positions: a value at the range's first place not found | P1 1542, P2 1183, P5 1241, P6 1542 |
| M4 | positions: the largest gap kept, not the least | P1 1236, P4 366, P6 1236 |
| M5 | masks: the two covering runs intersected, not joined | P1 1121, P4 1007, P5 923, P6 1121 |
| M6 | masks: each run of 2^k holding only its first half's values | P1 1754, P2 1207, P4 762, P5 1561, P6 1754 |
| M7 | mo: a place dropped from the window's end left in its counts | P1 246, P2 373, P4 114, P5 246, P6 246 |
| M8 | mo: a value present once taken as absent | P1 1821, P5 1805, P6 1821 |
| M9 | solution: each count recorded one place early | P1 1838, P5 1838, P6 1838 |
| M10 | solution: a range of one value answered 0, not -1 | P1 1069, P4 1241, P5 1069, P6 1069 |

## Benchmarks

The bench builds 10^5 places at random from 1 to 100, the constraints'
most, and 8 sets of 2 * 10^4 ranges of 1 to 1000 places once, and makes
20 calls of the ★ arm, each call's set drawn from the checksum so far.
Each call is handed the lists themselves, not copies. Each call builds
its own table of 10^5 + 1 rows of 101 counts, about 81 MB, so the time
is mostly that table's memory: the system time is about twice the user
time in Kāra, C and Rust alike. It checks clean as first written. Every
implementation prints `20 calls: checksum 801302393`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 1.1 s against Rust's 1.0 s (0.97 s with overflow checks on),
C's 1.0 s and Go's 0.88 s; Python takes 9.9 s.
