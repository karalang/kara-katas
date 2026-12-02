# 2616. Minimize the Maximum Difference of Pairs

You are given a 0-indexed integer array `nums` and an integer `p`. Find
`p` pairs of indices of `nums` such that the maximum difference amongst
all the pairs is minimized, making sure no index appears more than once
amongst the `p` pairs. The difference of a pair of elements at the
indices `i` and `j` is `|nums[i] - nums[j]|`. Return the minimum maximum
difference among all `p` pairs; the maximum of an empty set is 0.

```
nums = [10,1,2,7,1,3], p = 2  ->  1
nums = [4,2,1,2], p = 1       ->  0
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] <= 10^9`;
`0 <= p <= nums.length / 2`.

## Approaches

| file | mechanism |
|---|---|
| `pairs.kara` ★ | sorted, the best pairs are neighbours, and whether p pairs fit within a limit is answered greedily: walking left to right, a neighbour pair within it is taken and both skipped. The limit is binary-searched. O(n log n + n log m) for numbers up to m |
| `pairs_gaps.kara` | the answer is 0 or a gap between sorted neighbours, so those gaps are sorted and binary-searched, and the pairs within a limit counted by dynamic programming: the best over the first i numbers is the best over i - 1, or over i - 2 with the last two paired. O(n log n) |
| `pairs_naive.kara` | every difference between two of the numbers is a candidate, tried smallest first, and the first under which the greedy walk finds p pairs is the answer. O(n^2 log n + n^3) |
| `pairs_rec.kara` | recursion: the binary search recurses on the half that holds the answer, and the pairs within a limit are counted by a recursion over the sorted numbers. Depth: log m for the search, n / 2 or more for the count |
| `pairs_iter.kara` | iterators: the neighbour gaps come from `windows(2)`, the smallest gap (or 0) under which p pairs fit is found with `find`, and the pairs are counted by a `fold` carrying the count and whether the last number is taken |
| `pairs_solution.kara` | LeetCode's Rust template: `mut nums: Vec<i32>` and `p: i32` in, `i32` out, `sort_unstable()`, a closure with a declared `-> i32` for the greedy count, a `usize` index, and `let (mut lo, mut hi)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (no pairs asked, one pair far apart, a run whose close pairs sit
side by side, and one where the closest pair would spoil the rest),
then 2000 random arrays of 1 to 10 numbers below 20 and 3 of 300
numbers below 1000000000, each with 0 to n / 2 pairs asked, as a total
of the answers and a checksum. `pairs.py` mirrors the ★ arm and its
output is byte-identical. The mirror was checked against a brute force
that tries every way to choose p pairs of distinct places, on 4000
random arrays of 1 to 9 numbers up to 3, 20 or 100, and the two agreed
on all of them.

## Check and fix

The iter arm was first written with `sorted.windows(2).map(...)` and
`sorted.windows(2).fold(...)`. `check` reports both (E0236: `windows`
gives a `Vec`, and an adapter needs `.into_iter()`), with two errors
that follow from them, and `karac fix` inserts `.into_iter()` in both
places in one call; the rest go with them. `check` flagged none of the
other four Kāra arms, and `karac fix` finds nothing on them.

The template wrote `mut nums: Vec<i32>`, `nums.sort_unstable()`, a
`|limit: i32| -> i32` closure, `let mut i: usize`, `let (mut lo, mut hi)
= (0, ...)`, `struct Solution;`, a `Solution::` call, a `|&x|` closure,
and `as i32` and `as i64` casts in the adapter. `check` reports 8
errors and `karac fix` carries the arm in one call, reporting 16 edits.
`mut nums` becomes `nums: own Vec[i32]` with `let mut nums = nums;` at
the top of the body; `sort_unstable` becomes `sort`; the closure loses
its return type and its binding gains `Fn(i32) -> i32`; `usize` becomes
`i64`; the `mut`s leave the tuple pattern for `let mut (lo, hi) = (0i32,
...)`; the generic brackets, the struct and the `::` path take Kāra's
spelling; the `&` leaves the closure, and the adapter's `as i64` goes,
as the `i32` result widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way to choose p pairs of distinct places, none used
twice, and the smallest largest difference among them. It checks 400
random arrays of 1 to 8 numbers below 20, each with 0 to n / 2 pairs
asked, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the same answer |
| P3 | every number x made 3x + 7: three times the answer |
| P4 | one pair fewer asked: no more; one pair more: no less |
| P5 | a copy with every number raised by 1000 placed after it, and twice the pairs asked: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 626: checksum 343879667,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python brute force. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a pair at the limit not taken | P1 199, P3 199, P5 30, P6 199 |
| M4 | ★: the numbers never sorted | P1 151, P2 90, P5 24, P6 151 |
| M6 | ★: one pair more asked | P1 252, P5 171, P6 252 |
| M7 | gaps: the pairs overlapping | P1 50, P6 50 |
| M8 | gaps: the gaps left unsorted | P1 74, P4 16, P5 18, P6 74 |
| M9 | gaps: a pair at the limit not counted | P1 171, P5 58, P6 171 |
| M13 | naive: the differences signed | P1 158, P2 237, P4 2, P5 171, P6 158 |
| M14 | naive: the largest candidate first | P1 312, P5 400, P6 312 |
| M16 | naive: one pair more asked | P1 278, P4 228, P5 104, P6 278 |
| M19 | rec: the low half searched without mid | P1 76, P3 107, P5 110, P6 76 |
| M20 | rec: the search stopping one early | P1 99, P3 127, P5 49, P6 99 |
| M21 | rec: a pair one over the limit taken | P1 180, P3 180, P6 180 |
| M23 | iter: the gaps unsorted | P1 64, P6 64 |
| M24 | iter: the last fitting gap found | P1 284, P5 400, P6 284 |
| M26 | iter: each gap one wider | P1 130, P3 180, P6 130 |
| M29 | solution: after a pair, three steps | P1 73, P5 103, P6 73 |
| M30 | solution: the high end one less | P1 30, P3 30, P5 30, P6 30 |

P1 and P6 kill all seventeen, P5 thirteen, P3 six, P4 three and P2 two.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Four fail with the same counts as a kept edit, because the same slip
fails alike in every arm: a pair stepping one place on, so that pairs
overlap (M2, M18, M22, as M7); a pair at the limit not taken, in the
template arm (M27, as M1); and the search moving past a fit (M3, as
M19). Two more pairs fail alike with each other and no kept edit: the
walk started from the third number (M5, M17), and one pair fewer taken
as enough (M25, M31). The last five each fail in a way of their own
but would leave their arm with four: the largest gap never searched
and the first two never paired in the gaps arm (M10, M11), 0 not a
candidate and the numbers unsorted for the walk in the naive arm (M12,
M15), and the numbers reversed rather than sorted in the template arm
(M28).

One edit was replaced before the final run because it survived the
first by changing nothing: the gaps arm's last two paired whenever they
fit, rather than the better of pairing them or not, which is the same,
as the best over i - 1 numbers is never more than one above the best
over i - 2. Its place went to M11.

## Verification

Every arm prints the same output as `pairs.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing
on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.25 to 0.63 s under every lane (compile included where there is one),
and the differential 0.48 to 1.1 s.

## Benchmarks

The bench builds 20000 numbers below 1000000000 once from its own
generator, then makes 600 passes, each giving 100 places the generator
picks a new number and asking for the answer with a number of pairs it
picks, and folds every answer plus the pass into the checksum. It uses
the ★ arm's sort, binary search and greedy count in all five languages.
Every implementation prints `600 passes over 20000 numbers: checksum
902581731`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
