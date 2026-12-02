# 2580. Count Ways to Group Overlapping Ranges

You are given a 2D integer array `ranges` where `ranges[i] = [start_i,
end_i]` holds every integer from `start_i` to `end_i`. Split the ranges
into two (possibly empty) groups so that every range is in exactly one
group and any two overlapping ranges (sharing at least one integer) are
in the same group. Return the number of ways to split them, modulo
`10^9 + 7`.

```
ranges = [[6,10],[5,15]]                ->  2
ranges = [[1,3],[10,20],[2,5],[4,8]]    ->  4
```

**Constraints:** `1 <= ranges.length <= 10^5`; `0 <= start_i <= end_i
<= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `groups.kara` ★ | ranges that overlap, directly or through others, must share a group, so the answer is 2 to the number of such clusters; sort by start and sweep, keeping the furthest end so far: a range starting past it begins a new cluster. O(n log n) |
| `groups_events.kara` | a sweep over events: each range opens at its start and closes just past its end; sorted, with a close before an open at the same point, the count of open ranges falls to 0 exactly between clusters. O(n log n) |
| `groups_naive.kara` | every pair of ranges compared, the overlapping ones joined in a union-find, and the answer 2 to the number of roots left. O(n^2) |
| `groups_rec.kara` | recursion over the ranges sorted by start, carrying the furthest end of the cluster so far: a range past it doubles the count of the rest. n deep |
| `groups_iter.kara` | iterators: the ranges sorted and `fold`ed into (clusters, reach), then 2 to the clusters by `fold`ing a doubling over `0..clusters`. O(n log n) |
| `groups_solution.kara` | LeetCode's Rust template: a `mut ranges: Vec<Vec<i32>>` parameter sorted with `sort_unstable_by_key(\|r\| r[0])`, and a loop doubling `ans` at each range that starts past the reach so far; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, then 2000 random sets of 1 to 12 ranges inside 0 to 40 with
lengths to 5, and 20 of 1 to 1000 ranges inside 0 to 10^9 with lengths
to 10^6, each set as a total of the answers and a checksum. The sets
stop at 1000 ranges, short of the constraint's 10^5, so that the naive
arm's O(n^2) comparison finishes under the MIR interpreter.
`groups.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against every split of the ranges into two groups,
on 3000 random sets of 1 to 9 ranges, and the two agreed on all of
them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `struct Solution;`, a `mut ranges: Vec<Vec<i32>>`
parameter, `sort_unstable_by_key`, `for r in &ranges` and a
`Solution::` call. `check` reports 5 errors and `karac fix` carries the
arm in one call, reporting 10 edits: the parameter becomes `ranges: own
Vec[Vec[i32]]` with a `let mut ranges = ranges;` rebinding,
`sort_unstable_by_key` becomes `sort_by_key`, `&ranges` becomes `ref
ranges`, the struct gets its braces, the path is written with `.`, and
the wrapper's `as i64` widening goes. The `const MOD` inside the
function body and the `1_000_000_007` literal stand. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way to put each range in group 1 or group 2 tried, a
way counted when every two ranges that share a point are in the same
group. It checks 400 random sets of 1 to 8 ranges, starts from 0 to 30
and lengths to 5, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the ranges in reverse order: the same answer |
| P3 | every range moved 1000 to the right: the same answer |
| P4 | a range covering all of them put on: 2 |
| P5 | a range past all of them put on: twice the answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 sets, total 5070: checksum 196426704,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: the ranges not sorted | P1 267, P2 249, P4 222, P6 267 |
| M4 | ★: the reach starting at 0 | P1 51, P3 51, P4 400, P6 51 |
| M5 | ★: each cluster tripling | P1 400, P4 400, P5 400, P6 400 |
| M7 | events: the close at the end itself | P1 194, P4 171, P6 194 |
| M8 | events: an open sorted before a close | P1 111, P6 111 |
| M11 | events: the events sorted by point alone | P1 62, P2 94, P6 62 |
| M14 | naive: next ranges in the list never compared | P1 135, P4 274, P6 135 |
| M15 | naive: a root found one step up | P1 6, P2 11, P4 2, P6 6 |
| M16 | naive: only one end of the pair compared | P1 289, P2 223, P5 400, P6 289 |
| M17 | rec: the reach not carried | P1 30, P2 19, P4 334, P6 30 |
| M19 | rec: the last range skipped | P1 273, P5 127, P6 273 |
| M20 | rec: a range ending past the reach taken as new | P1 200, P2 57, P4 51, P6 200 |
| M22 | iter: the doubling done at most once | P1 337, P5 400, P6 337 |
| M24 | iter: the reach the latest end | P1 20, P4 334, P6 20 |
| M26 | iter: touching ranges kept apart | P1 116, P4 14, P6 116 |
| M27 | solution: the ranges sorted by end | P1 27, P2 20, P4 337, P6 27 |
| M29 | solution: touching ranges kept apart | P1 111, P2 20, P4 12, P6 111 |

P1 and P6 kill all seventeen, P4 twelve, P2 eight, P5 four and P3 one.
P3 catches only a reach that starts at 0, which a set starting at 0
fools and the same set moved right does not.

All thirty-one first edits were killed, so none was replaced. None
crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Eight fail exactly as a kept
edit: touching ranges kept apart in the ★ and naive arms (M1, M12, as
M26); the ★ arm's reach taken as the last end (M2, as M24); the iter
arm's ranges not sorted (M25, as M3); the rec arm's ranges sorted by
end (M18, as M27); the template's reach the last end (M28, as M17); and
its reach starting at 0 (M31, as M4); and the events arm's close
counted as an open (M10, as M22). Six fail alike in groups, none of
them as a kept edit: the count started one cluster high in the ★, rec,
iter and template arms (M6, M21, M23, M30), and the events arm's every
open counted with the naive arm's union never made (M9, M13).

## Verification

Every arm prints the same output as `groups.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.6 s, except the naive arm at 3.0 s,
and the differential 1.8 s; under `karac __mir-llvm-asan` (compile
included) the arms take 0.4 to 0.7 s and the differential 0.7 s.

## Benchmarks

The bench builds 20 sets of 50000 ranges inside 0 to 10^9 with lengths
to 20000 once from its own generator, then makes 10 passes. Each pass
sets one range of every set (picked by the generator) to a new one,
then asks every set, starting at an offset the checksum so far picks,
and folds each answer plus the pass into the checksum. The bench uses
the ★ arm in all five languages; each sorts a fresh copy of the set
per call by (start, end), C with `qsort` and Go with `sort.Slice`.
Every implementation prints `10 passes over 20 sets of 50000 ranges:
checksum 732329672`.

BENCHTAB
