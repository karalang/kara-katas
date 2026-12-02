# 2593. Find Score of an Array After Marking All Elements

You are given an array `nums` of positive integers. Starting with
`score = 0`, apply the following algorithm: choose the smallest integer
of the array that is not marked (on a tie, the one with the smallest
index), add its value to `score`, and mark it and its two adjacent
elements, if they exist; repeat until all the array elements are
marked. Return the score you get after applying the algorithm.

```
nums = [2,1,3,4,5,2]  ->  7    (1, then 2, then 4)
nums = [2,3,5,1,3,2]  ->  5    (1, then 2, then 2)
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | the order of choosing depends only on (value, index), never on the marks, so the indices are sorted by that pair once with `sort_by_key` and walked: an unmarked one adds its value and marks itself and its neighbours, in a `Vec[bool]` padded by one at each end so both neighbours always exist. O(n log n) |
| `score_heap.kara` | a `PriorityQueue[(i64, i64)]` of (value, index), smallest first, which is the statement's choice exactly: pop until an unmarked pair comes up, take it, mark it and its neighbours. O(n log n) |
| `score_naive.kara` | the statement by hand: while anything is unmarked, scan the whole array for the smallest unmarked value, the first on a tie. O(n^2) |
| `score_rec.kara` | no sort, by runs: from position i, follow the numbers while each is strictly smaller than the one before. The bottom j of the run is chosen before anything around it and marks j - 1, which frees j - 2 to be the least of what is left of the run, and so on back to i; j + 1 is marked, so the next run starts at j + 2. One run per recursive call. O(n) |
| `score_iter.kara` | iterators: the indices sorted by (value, index), `filter`ed to the ones still unmarked when reached, the filter's closure marking the neighbours as it passes, and their values `sum`med |
| `score_solution.kara` | LeetCode's Rust template: `Vec<i32>` in and `i64` out, Rust's max-first `BinaryHeap` made smallest first with `Reverse((value, index))`, and a `vec![false; n + 2]` of marks shifted by one; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and four
more (a lone number, four equal ones where ties go to the smaller
index, a falling run, a rising one), then 3000 numbers `(37 i) % 1000 *
1000 + 1000`, each multiple of 1000 up to 10^6 three times in a
scattered order, then 2000 random arrays of 1 to 12 values from 1 to 5
and 20 of 1 to 300 values from 1 to 10^6, each as a total of the
answers and a checksum. `score.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against a brute force that runs
the algorithm as stated, on 3000 random arrays of 1 to 10 values from
1 to 4, and the two agreed on all of them.

## Check and fix

`check` found nothing on any of the five Kāra arms as first written,
and `karac fix --dry-run` had nothing to apply. The iter arm's `filter`
closure writes the marks it reads, through a `Vec[bool]` it captures,
and that passes as written.

The template wrote `use std::cmp::Reverse;`, `use
std::collections::BinaryHeap;`, `Vec<i32>`, `BinaryHeap::new()`, `for
(i, &x) in`, `heap.push(Reverse((x, i)))`, `vec![false; n + 2]`, `while
let Some(Reverse((x, i))) = heap.pop()`, `ans += x as i64`, `struct
Solution;` and a `Solution::` call. `check` reports 7 errors and `karac
fix` carries the arm in one call, reporting 13 edits. E0001 says Kāra
has no need of `Reverse` here, since its `PriorityQueue` pops the
smallest first, and the fix deletes both `use` lines, writes
`PriorityQueue.new()` for `BinaryHeap::new()`, and drops `Reverse` from
the push and from the `while let` pattern. It also drops the `&` from
the pattern, writes `Vec.filled(n + 2, false)`, drops the `as i64`
widening, gives the struct its braces and the paths Kāra's `.`, and the
generic brackets Kāra's spelling. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a list of the (value, index) pairs still unmarked, the least
pair taken each time with `min`, and it and the pairs at the indices
beside it struck from the list with `retain`, until the list is empty.
It checks 400 random arrays of 1 to 7 numbers from 1 to 4, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every number doubled: twice the answer |
| P3 | every number one more: the answer grows by the count chosen, at least a third of the numbers and at most half, rounded up |
| P4 | two copies either side of a number larger than all: twice the answer, or that plus the number |
| P5 | a number larger than all put on at the end: the same answer, or that plus the number |
| P6 | each arm agrees with at least three of the other five |

P3 holds because adding 1 everywhere keeps the order of choosing, so
the same elements are chosen, and each choice marks at most three
elements while no two chosen elements are adjacent. P4 and P5 hold
because a number larger than all is chosen last, so the copies around
it are scored as they would be alone, and it is added only when
neither neighbour was chosen. The differential prints `400 arrays,
total 1673: checksum 622612236, 14400 checks over 6 arms: 0 failures`
under every lane in Verification; the total and checksum of the
literal answers were checked against a Python reading of the
statement. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: each value counted twice | P1 400, P3 385, P4 38, P5 133, P6 400 |
| M5 | ★: the mark read one place left | P1 237, P3 54, P4 155, P6 237 |
| M6 | ★: the indices left in order | P1 185, P4 141, P6 185 |
| M7 | heap: the first index never marked as a neighbour | P1 122, P3 62, P4 122, P6 122 |
| M8 | heap: the last index never marked as a neighbour | P1 133, P3 71, P4 133, P5 133, P6 133 |
| M9 | heap: the largest popped first | P1 272, P4 290, P5 236, P6 272 |
| M12 | naive: ties going to the last index | P1 59, P6 59 |
| M15 | naive: index 0 never chosen | P1 245, P3 80, P4 245, P6 245 |
| M16 | naive: the largest chosen | P1 272, P4 283, P5 235, P6 272 |
| M18 | rec: every number of the run taken | P1 213, P3 160, P6 213 |
| M20 | rec: the run's first number never taken | P1 346, P3 337, P4 95, P6 346 |
| M21 | rec: the bottom of the run skipped | P1 371, P3 337, P6 371 |
| M24 | iter: one more for each value taken | P1 400, P2 400, P4 38, P5 133, P6 400 |
| M25 | iter: a marked index kept | P1 343, P3 343, P6 343 |
| M26 | iter: two to the right marked | P1 160, P3 28, P4 105, P6 160 |
| M28 | solution: the mark read one place right | P1 251, P3 142, P4 100, P6 251 |
| M31 | solution: the right neighbour left unmarked | P1 279, P3 236, P6 279 |

P1 and P6 kill all seventeen, P3 and P4 twelve each, P5 five, and P2
one. Doubling every number scales whatever an arm does, right or
wrong, so P2 sees only an edit that adds a fixed amount per choice:
the iter arm's one more for each value taken (M24).

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and all
fourteen fail with the same counts as a kept edit, since the same slip
in the tie order or the marks fails alike in every arm: ties going to
the larger or last index in the ★, naive and iter arms, and an equal
number continuing a run in the rec arm (M1, M17, M22, as M12); the left
neighbour left unmarked in the ★, naive, iter and template arms (M2,
M13, M23, M29, as M18, the rec arm's every number of the run taken);
the right neighbour left unmarked in the ★, naive and template arms,
and the rec arm's next run starting beside the bottom (M3, M14, M19,
as M31); one more or one less for each value taken in the heap arm and
the template (M10, M30, as M24); the heap arm's marked pair taken
anyway (M11, as M25); and the template's largest popped first (M27, as
M9).

## Verification

Every arm prints the same output as `score.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.8 s, the naive arm 2.5 s, and the
differential 0.8 s; under `karac __mir-llvm-asan` (compile included)
the arms take 0.5 to 0.7 s and the differential 0.7 s.

## Benchmarks

The bench builds 4 arrays of 100000 values from 1 to 10^6 once from its
own generator, then makes 30 passes. Each pass sets one value of every
array (picked by the generator) to a new one, then asks every array,
starting at an offset the checksum so far picks, and folds each score
plus the pass into the checksum. Every ask sorts a fresh array of
indices by (value, index), so the bench mostly measures that sort. The
bench uses the ★ arm in all five languages: Rust's `sort_by_key` on a
tuple, C's `qsort` with a comparator reading the values through a
global pointer, Go's `sort.Slice`, and Python's `sorted` with a tuple
key. Every implementation prints `30 passes over 4 arrays of 100000
values: checksum 407292317`, under both a `KARAC_AUTO_PAR=0` build and
a default one.

BENCHTAB
