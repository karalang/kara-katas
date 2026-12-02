# 2659. Make Array Empty

You are given an integer array `nums` containing distinct numbers, and
you can perform the following operations until the array is empty: if
the first element has the smallest value, remove it; otherwise, put the
first element at the end of the array. Return the number of operations
it takes to make `nums` empty.

```
nums = [3,4,-1]   ->  5
nums = [1,2,4,3]  ->  5
nums = [1,2,3]    ->  3
```

**Constraints:** `1 <= nums.length <= 10^5`; `-10^9 <= nums[i] <= 10^9`;
all values in `nums` are distinct.

## Approaches

| file | mechanism |
|---|---|
| `empty.kara` ★ | the numbers leave in increasing order. Every one costs its own removal, n in all; and when the next smallest sits before the one just removed, the front travels round past every number still there, n - i of them once i have gone. O(n log n) |
| `empty_fenwick.kara` | the front followed round the array: going to the next smallest costs one operation for every number still there from the front up to it, wrapping past the end when it lies behind, and a Fenwick tree over the places still present counts them. O(n log n) |
| `empty_naive.kara` | the operations done as the statement says, on a `VecDeque`: the front removed when it is the smallest left, which a sorted copy names, and moved to the back otherwise, each counted. O(answer), up to O(n^2) |
| `empty_rec.kara` | recursion: a recursion over the places in increasing order of their numbers adds n - i whenever the i-th lies before the one removed just ahead of it, on top of the n removals. Depth: n |
| `empty_iter.kara` | iterators: the places in increasing order of their numbers read in pairs with `windows(2)`, numbered by `enumerate`, the steps backwards kept by `filter`, each given its trip round by `map`, and `sum`med with the n removals |
| `empty_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `i64` out, the places sorted with `sort_unstable_by_key(\|&i\| nums[i])` into a `Vec<usize>`, and `(n - i) as i64` added for each step backwards; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (one number, a falling run, and the smallest last), then 2000
random arrays of 1 to 10 distinct numbers and 3 of 2000, as a total of
the answers and a checksum. The big cases are 2000 numbers, not 10^5,
because the naive arm does every operation, about n^2 / 4 of them.
`empty.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against the operations done one by one on a deque,
on 5000 random arrays of 1 to 9 distinct numbers, and the two agreed on
all of them.

## Check and fix

The iter arm was first written with `order.windows(2).enumerate()`.
`check` reports it (E0236: iterator adaptors and terminals need an
explicit `.into_iter()`, with two E0200s on the tuple patterns that
follow from it) and `karac fix` inserts `.into_iter()` in one call. It
appended the call to the `.windows(2)` line of the multi-line chain
rather than giving it a line of its own, so the chain was laid out by
hand afterwards. `check` flagged none of the other four Kāra arms, and
`karac fix` finds nothing on them.

The template wrote `Vec<i32>`, `Vec<usize>`, `sort_unstable_by_key` with
a `|&i|` closure, `n as i64` and `(n - i) as i64`, `struct Solution;`,
and an adapter with `Vec<i32>`, `|&x|` and a `Solution::` call. `check`
reports 7 errors and `karac fix` carries the arm in one call, reporting
14 edits. The generic brackets take Kāra's spelling, `usize` becomes
`i64`, the `&`s leave the closures, the struct gets its braces and the
`::` path becomes `.`. With `usize` gone the two `as i64` casts go too,
and `sort_unstable_by_key` becomes `sort_by_key`, the one Kāra has. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the array itself worked on, its first number removed when no
number left is smaller and moved to the end otherwise, until it is
empty, every operation counted. It checks 400 random arrays of 1 to 8
distinct numbers from -20 to 20, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every number x renamed 2x + 7: the same answer |
| P3 | the array rotated by one place, its first number moved to the end: the answer less one, when that first number was not the smallest |
| P4 | a new smallest number placed in front: the answer plus one |
| P5 | the numbers in decreasing order: n (n + 1) / 2, as the front goes round once for every number but the last |
| P6 | each arm agrees with at least three of the other five |

P5 was first a new largest number placed at the end, the answer plus
one. Every arm failed it on 1872 checks: the front passes that number
on each trip round, so it adds one operation per trip, not one in all.
The property was wrong, not the arms, and it was replaced.

The differential prints `400 arrays, total 3933: checksum 219833071,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
operations done one by one in Python. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each trip one short | P1 312, P3 77, P5 349, P6 312 |
| M5 | ★: every trip round the whole array | P1 312, P3 258, P4 312, P5 349, P6 312 |
| M6 | ★: the second number's trip never counted | P1 170, P3 76, P4 170, P5 349, P6 170 |
| M7 | fenwick: the removal not counted going forward | P1 400, P3 77, P4 400, P5 400, P6 400 |
| M8 | fenwick: nothing taken out of the tree | P1 349, P4 400, P5 349, P6 349 |
| M9 | fenwick: the front put back at 0 each time | P1 199, P3 217, P6 199 |
| M12 | naive: each move counted twice | P1 312, P3 258, P5 349, P6 312 |
| M13 | naive: the largest removed first | P1 265, P3 77, P4 400, P5 349, P6 265 |
| M16 | naive: the removals not counted | P1 400, P4 400, P5 400, P6 400 |
| M18 | rec: the places gone counted, not those left | P1 220, P3 239, P4 312, P6 220 |
| M20 | rec: only the first trip counted | P1 216, P3 142, P5 301, P6 216 |
| M21 | rec: one more at the end | P1 400, P5 400, P6 400 |
| M22 | iter: the steps forward taken as trips | P1 316, P3 258, P4 400, P5 349, P6 316 |
| M24 | iter: the places read in threes | P1 157, P3 143, P5 349, P6 157 |
| M26 | iter: the gap between the places counted | P1 218, P3 179, P5 301, P6 218 |
| M28 | solution: each place compared with the first | P1 213, P3 181, P4 258, P6 213 |
| M30 | solution: the places sorted by size | P1 278, P2 222, P3 98, P4 400, P5 306, P6 278 |

P1 and P6 kill all seventeen, P5 fourteen, P3 thirteen, P4 ten, and P2
one: renaming keeps the order of the numbers, and only an edit that
looks at their values rather than their order tells the two apart.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Thirteen fail with the same counts as a kept edit, because the same slip
fails alike in every arm: each trip one long or one short, in the
Fenwick, rec, iter and template arms (M11, M17, M23, M27, as M1); the
steps forward taken as trips in the ★ arm, or the naive arm's array
loaded backwards (M2, M15, as M22); the removals not counted (M3, M19,
as M16); the places sorted largest first (M4, as M13); one operation
too many or too few in all (M14, M25, M29, as M21); and the last trip
never counted in the template arm (M31, as M24). The fourteenth, the
Fenwick arm's place at the front taken as behind it (M10), fails in a
way of its own but would leave that arm with four.

## Verification

Every arm prints the same output as `empty.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.31 to 0.60 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 2.6 s; the differential
takes 0.63 to 0.76 s.

## Benchmarks

The bench builds 200000 distinct numbers, 7x - 100000 for a shuffle of
0 to 199999, once from its own generator, then makes 30 passes, each
swapping 100 pairs of places the generator picks and asking for the
answer, and folds every answer plus the pass into the checksum. It uses
the ★ arm's sort of the places and count of steps backwards in all five
languages: `sort_by_key` in Kāra and Rust, `qsort` in C, `sort.Slice`
in Go and `sorted` with a key in Python. The numbers are distinct, so
every sort gives the same order. Every implementation prints `30 passes
over 200000 numbers: checksum 288257400`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
