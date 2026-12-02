# 2600. K Items With the Maximum Sum

There is a bag that consists of items, each item has a number 1, 0, or
-1 written on it. You are given four non-negative integers `numOnes`,
`numZeros`, `numNegOnes`, and `k`: the bag initially holds `numOnes`
items with 1 written on them, `numZeros` with 0, and `numNegOnes` with
-1. We want to pick exactly `k` items among the available items. Return
the maximum possible sum of numbers written on the items.

```
numOnes = 3, numZeros = 2, numNegOnes = 0, k = 2  ->  2
numOnes = 3, numZeros = 2, numNegOnes = 0, k = 4  ->  3
```

**Constraints:** `0 <= numOnes, numZeros, numNegOnes <= 50`;
`0 <= k <= numOnes + numZeros + numNegOnes`.

## Approaches

| file | mechanism |
|---|---|
| `items.kara` ★ | the best k items are the 1s first, then the 0s, then the -1s, so the sum is the 1s taken, `k.min(ones)`, less the -1s that k still reaches once the 1s and 0s are used up, `(k - ones - zeros).max(0)`. O(1) |
| `items_greedy.kara` | greedy, a bag at a time: as many 1s as k allows, then as many 0s from what is left, then -1s for the rest |
| `items_naive.kara` | every item put in one `Vec`, sorted, reversed to largest first, and the first k summed. O(n log n) for n items |
| `items_rec.kara` | recursion, one item a call: the best item left (a 1 if any, else a 0, else a -1) taken and the rest chosen the same way. k deep |
| `items_iter.kara` | iterators: `repeat(1).take(ones)`, `repeat(0).take(zeros)` and `repeat(-1).take(negs)` `chain`ed, already in order, and the first k summed. O(k) |
| `items_solution.kara` | LeetCode's Rust template: four `i32`s in, `i32` out, branching on where k falls and using `std::cmp::min`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and four
more (an empty bag, every item taken from the fullest bag, only -1s,
and a 1 and a -1 with no 0 between), then every bag of up to 10 of each
kind with every k it allows, 21296 cases, as a total of the answers and
a checksum. `items.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against a brute force that tries
every choice of k items, on every bag of up to 4 of each kind and every
k, 875 cases, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms as first written, and `karac
fix` finds nothing on them.

The template wrote `std::cmp::min`, `struct Solution;` and a
`Solution::` call. `check` reports 3 errors and `karac fix` carries the
arm in one call, reporting 4 edits: the path leaves `min` bare, the
struct gets its braces, the `::` path becomes `.`, and the adapter's
`as i64` on the `i32` result goes, since Kāra widens it on its own. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the bag written out item by item, every way of picking
exactly k of the items tried by recursion, and the largest sum kept. It
checks every bag of up to 3 of each kind and every k it allows, 352
cases.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | one more 1 and k one larger: one more |
| P3 | one more -1, the same k: the same answer |
| P4 | every item taken: the 1s less the -1s |
| P5 | one more 0 and k one larger: one more while k is below the 1s, else the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `352 cases, total 288: checksum 285641765,
12672 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python brute force over the same cases. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one 1 more than the bag holds | P1 192, P4 342, P5 64, P6 192 |
| M2 | ★: at least one -1 always taken | P1 256, P4 64, P6 256 |
| M3 | ★: the 0s not counted before the -1s | P1 168, P4 288, P5 256, P6 168 |
| M8 | greedy: the 1s not counted against k | P1 108, P2 96, P3 96, P6 108 |
| M9 | greedy: the 0s skipped | P1 108, P3 96, P5 96, P6 108 |
| M11 | greedy: one item fewer taken | P1 256, P4 298, P5 64, P6 256 |
| M12 | naive: the list left smallest first | P1 216, P2 192, P3 192, P5 136, P6 216 |
| M13 | naive: the first item skipped | P1 246, P2 112, P4 297, P5 54, P6 246 |
| M14 | naive: a -1 written as a 1 | P1 168, P3 96, P4 288, P5 96, P6 168 |
| M17 | rec: the last item never taken | P1 192, P2 64, P4 297, P5 96, P6 192 |
| M18 | rec: the last 1 never taken | P1 192, P2 64, P4 288, P5 48, P6 192 |
| M19 | rec: a 1 taken without using it up | P1 144, P2 48, P4 279, P5 192, P6 144 |
| M23 | iter: one item too many summed | P1 192, P3 64, P5 48, P6 192 |
| M25 | iter: the 0s before the 1s | P1 108, P2 96, P5 96, P6 108 |
| M26 | iter: half the 0s | P1 84, P3 64, P5 48, P6 84 |
| M30 | solution: the 0s branch giving the 0s | P1 72, P2 96, P4 39, P5 148, P6 72 |
| M31 | solution: the 0s and -1s passed the wrong way round | P1 112, P3 96, P4 264, P5 160, P6 112 |

P1 and P6 kill all seventeen, P5 fifteen, P4 eleven, P2 eight and P3
seven.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and none
survives. Two fail with the same counts as a kept edit: the iter arm's
one 1 too many (M22, as M1) and the rec arm's 0s skipped while -1s are
left (M21, as M9). Nine fail alike in two groups that no kept edit
matches, and each would have taken a place from an arm's own edits.
Seven are the -1s miscounted in one way or another and fail as `P1 96,
P4 288`: the -1s added in the ★ and greedy arms (M4, M10), one -1 fewer
reached in the ★ arm (M5), one 0 too many and every item counted by its
size in the naive arm (M15, M16), a -1 taken as nothing in the rec arm
(M20), and the -1s left out in the iter arm (M24). Two are every 1
counted whatever k in the ★ and greedy arms (M6, M7). Three fail alone
and are left out only for the template's two-edit limit: k one past the
1s still all 1s (M27), the 0s branch bounded by the 0s alone (M28), and
the 0s not counted before the -1s (M29).

## Verification

Every arm prints the same output as `items.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.2 to 0.5 s under every lane (compile included where there is one),
and the differential 0.5 to 0.7 s.

## Benchmarks

The bench makes 600 sweeps over every bag the constraints allow, 0 to
50 of each kind (132651 bags), asking each bag for one k that the bag
and the sweep pick, and folds every answer plus the sweep into the
checksum. It uses the ★ arm's closed form in all five languages. Every
implementation prints `600 sweeps over 132651 bags: checksum
556359679`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
