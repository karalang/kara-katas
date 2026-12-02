# 2570. Merge Two 2D Arrays by Summing Values

You are given two 2D integer arrays `nums1` and `nums2`. Each
`nums[i] = [id, val]` says the number with that `id` has value `val`.
Each array holds unique ids sorted in ascending order. Merge the two
arrays into one array, sorted by id, such that only ids that appear in
at least one of the two arrays are included, each id appears only once,
and its value is the sum of its values in the two arrays (a value
absent from one array counts as 0).

```
nums1 = [[1,2],[2,3],[4,5]], nums2 = [[1,4],[3,2],[4,1]]  ->  [[1,6],[2,3],[3,2],[4,6]]
nums1 = [[2,4],[3,6],[5,5]], nums2 = [[1,3],[4,3]]        ->  [[1,3],[2,4],[3,6],[4,3],[5,5]]
```

**Constraints:** `1 <= nums1.length, nums2.length <= 200`; `1 <= id,
val <= 1000`; each array's ids are unique and ascending.

## Approaches

| file | mechanism |
|---|---|
| `merge.kara` ★ | both lists are sorted by id, so merge them with two pointers: the smaller id goes out alone, and equal ids go out once with their values summed. O(n + m) |
| `merge_table.kara` | a table: ids run from 1 to 1000, so every value is added into a slot per id and the filled slots read out in order. O(n + m + 1000) |
| `merge_naive.kara` | the statement as written: every id in either list taken once, its value looked up in both lists by a scan (0 where it is absent), and the result sorted by id. O((n + m)^2) |
| `merge_rec.kara` | recursion on the two lists' heads: an empty list leaves the other as it is, and otherwise the smaller head, or the two equal heads summed, goes before the merge of what remains |
| `merge_iter.kara` | iterators: both lists `chain`ed and `fold`ed into a `SortedMap` from id to the sum of its values, which iterates in id order, then `map`ped back to pairs |
| `merge_solution.kara` | LeetCode's Rust template: a `BTreeMap<i32, i32>` filled through `entry(..).or_insert(0)` over both lists, then `into_iter` into `vec![k, v]` pairs; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random cases with ids to 12 and 20 with ids to 1000,
each id in a list one time in three with a value to 1000, as the count
of pairs, the sum of their values and a checksum. `merge.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against a dictionary summing both lists, on 20000 random cases with ids
to 3, 12 or 50, and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written. The
rec arm wrote Rust's `let (head, mut rest) = ..`; `check` says `mut`
goes before the whole pattern, and `karac fix` makes it `let mut (head,
rest) = ..` in 2 edits.

The template wrote `use std::collections::BTreeMap;`, `struct
Solution;`, `Vec<Vec<i32>>`, `BTreeMap<i32, i32>`, `BTreeMap::new()`,
`vec![k, v]` and a `Solution::` call. `check` reports 8 errors and
`karac fix` carries the arm in one call, reporting 18 edits: the `use`
line goes, `BTreeMap` becomes `SortedMap`, the generics take brackets,
the paths take `.`, and `vec![k, v]` becomes `[k, v]`. The
`*map.entry(v[0]).or_insert(0) += v[1]` line is Kāra as it stands. A
second call finds nothing on either arm.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: both lists put together, then the smallest id left taken out
again and again, with every pair holding it summed. It checks 400
random cases with ids to 12, each id in a list one time in three with a
value to 20; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the two lists swapped: the same answer |
| P3 | every value doubled: every value of the answer doubled |
| P4 | every id raised by 5: every id of the answer raised by 5 |
| P5 | `nums1` merged with itself: `nums1` with its values doubled |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, 2646 pairs: checksum 432912984,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal pairs were checked against a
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
| M1 | ★: equal ids not summed | P1 309, P2 304, P5 400, P6 309 |
| M3 | ★: the first list's tail dropped | P1 322, P6 322 |
| M6 | ★: the ids swapped for the values | P1 309, P2 304, P3 309, P5 400, P6 309 |
| M7 | table: ids past 6 dropped | P1 398, P4 395, P5 359, P6 398 |
| M10 | table: a sum of 1 dropped | P1 95, P3 95, P6 95 |
| M11 | table: the id written one high | P1 400, P5 400, P6 400 |
| M13 | naive: the second list's value left out | P1 400, P2 400, P5 400, P6 400 |
| M14 | naive: the second list's ids left out | P1 382, P2 400, P6 382 |
| M15 | naive: an absent id worth 1 | P1 400, P3 400, P6 400 |
| M17 | rec: the first list's leftover dropped | P1 161, P2 322, P6 161 |
| M20 | rec: the head put last | P1 400, P5 376, P6 400 |
| M21 | rec: the smaller head of the second list taken from the first | P1 349, P2 397, P6 349 |
| M23 | iter: only the first five ids | P1 284, P5 75, P6 284 |
| M24 | iter: an absent id starting at 1 | P1 400, P3 400, P5 400, P6 400 |
| M25 | iter: the pairs written value first | P1 400, P3 400, P4 400, P5 399, P6 400 |
| M29 | solution: an id starting at its value | P1 400, P2 304, P5 400, P6 400 |
| M30 | solution: the values capped at 30 | P3 247 |

P1 and P6 kill sixteen, P5 ten, P2 seven, P3 six and P4 two. M30 is
killed by P3 alone: the differential's values stay at 20 or below, so
the cap bites only once they are doubled.

None of the thirty-one first edits survived, crashed or failed
differently under the two backends. One was replaced all the same: the
iter arm's repeated id overwritten (the first M23) failed exactly as
the ★ arm's equal ids not summed, and with it the rec, naive, table and
iter arms could not each keep three of distinct patterns. Only the
first five ids took its place.

Fourteen are not kept, and none survives. Eleven fail exactly as a kept
edit: a tie taking one list's pair or moving one pointer in the ★ arm,
the table's second list overwriting, and a tie keeping one value or one
head in the rec arm (M2, M4, M5, M9, M18, M19, as M1); the table's
second list counted twice and the iter arm's second list left out (M8,
M22, as M13); the naive arm's ids left unsorted (M12, as M21) and
sorted backwards (M16, as M20); and the iter arm's last id dropped
(M26, as M11). The other three (M27, M28, M31) fail in ways of their
own and are left out only because the template keeps two.

## Verification

Every arm prints the same output as `merge.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 1.1 s, except the naive arm at 3.4 s,
and the differential 1.8 s; under `karac __mir-llvm-asan` the arms take
0.5 to 0.8 s and the differential 1.0 s.

## Benchmarks

The bench builds 1000 lists with ids to 1000 once from its own
generator, each id in a list one time in two with a value to 1000, then
makes 10 passes. Each pass raises one value of every list (picked by
the generator) by the pass, then merges every list with the next,
starting at an offset the checksum so far picks, and folds each pair of
each merge plus the pass into the checksum. The bench uses the ★ arm in
all five languages: Rust's and Go's lists of two-number vectors,
Python's lists, and in C a struct of two numbers written into one
reused output array. Every implementation prints `10 passes over 1000
lists of ids to 1000: checksum 725513822`.

BENCHTAB
