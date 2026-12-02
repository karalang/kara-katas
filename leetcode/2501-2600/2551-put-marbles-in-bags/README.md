# 2551. Put Marbles in Bags

You have `k` bags. You are given a **0-indexed** integer array `weights`
where `weights[i]` is the weight of the `i`th marble. You are also
given the integer `k`.

Divide the marbles into the `k` bags according to the following rules:

- No bag is empty.
- If the `i`th marble and `j`th marble are in a bag, then all marbles
  with an index between the `i`th and `j`th indices should also be in
  that same bag.
- If a bag consists of all the marbles with an index from `i` to `j`
  inclusively, then the cost of the bag is `weights[i] + weights[j]`.

The **score** after distributing the marbles is the sum of the costs of
all the `k` bags.

Return the **difference** between the **maximum** and **minimum** scores
among marble distributions.

```
weights = [1,3,5,1], k = 2  ->  4    [1],[3,5,1] scores 6, [1,3],[5,1] scores 10
weights = [1,3],     k = 2  ->  0    one way: [1],[3]
```

**Constraints:** `1 <= k <= weights.length <= 10^5`;
`1 <= weights[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `marbles.kara` ★ | a split's score is `w[0] + w[n - 1]` plus, for each of its `k - 1` cuts between `i` and `i + 1`, `w[i] + w[i + 1]`. The ends cancel in the difference, so it is the `k - 1` largest neighbour sums less the `k - 1` smallest, the sums sorted once. O(n log n) |
| `marbles_heaps.kara` | two bounded heaps: the `k - 1` largest sums kept in a smallest-first `PriorityQueue` that drops its least, the `k - 1` smallest in a `max_first` one that drops its greatest. O(n log k) |
| `marbles_naive.kara` | the statement as written: the best and the worst score of the first `j` marbles in `b` bags, by where the last bag starts, each bag costing its first and last weight. O(n^2 k) |
| `marbles_rec.kara` | recursion: the neighbour sums sorted by a recursive merge sort, then the two ends summed from slices |
| `marbles_iter.kara` | iterators: the sums from the weights `zip`ped with themselves `skip`ped by one, sorted, and the `rev().take(k - 1)` sum less the `take(k - 1)` sum |
| `marbles_solution.kara` | LeetCode's Rust template: `i32` weights, the sums from `windows(2)` widened to `i64` before they add, sorted, and the two ends summed from slices with `sum::<i64>()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more (one marble, equal weights, `k = n`, weights at 10^9 alternating
with 1, and `k = 1`); then 2000 random cases of 1 to 8 weights to 20
and 20 of 1 to 60 weights to 10^9, each with a `k` from 1 to `n`, as a
total and a checksum. The harness stops at 60 weights because the naive
arm is cubic. `marbles.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every way to put the
marbles in the bags, on every array of 1 to 7 weights from 1 to 4 with
every `k` (145636 cases), and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the five Kāra arms as first
written. The heaps arm was first written for a largest-first queue,
pushing each sum negated; Kāra's `PriorityQueue` pops the smallest
first, so it printed every answer negated. That was the author's
misreading of a documented library choice, not a compiler gap, and the
arm now uses `PriorityQueue.new()` and `PriorityQueue.max_first()`.

The rec arm wrote Rust's `let (mut a, mut b) = (0, 0);`; `check`
reports that Kāra puts `mut` before the whole pattern, and `karac fix`
writes `let mut (a, b) = (0, 0);`, reporting 3 edits.

The template wrote `struct Solution;`, two `Vec<..>`s, two `sum::<i64>()`
turbofishes and a `Solution::put_marbles` call. `check` reports those 6
errors and `karac fix` carries the arm in one call, reporting 11 edits:
past the six, `windows(2)` takes an `.into_iter()`, `sort_unstable`
becomes `sort`, and `as usize` becomes `as i64`. The `as i64` widening
of each weight inside the `map` and the `i32` adapter stand as written.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of `k - 1` cuts among the `n - 1` gaps (a bit per
gap), each bag costing its first and last weight, the most less the
least. It checks 300 random cases of 1 to 8 weights to 20, 50 of
weights to 10^9, and 50 of one weight repeated, each with a `k` from 1
to `n`; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the weights reversed: the same answer |
| P3 | every weight 5 more: the same answer |
| P4 | every weight doubled: twice the answer |
| P5 | `n + 1 - k` bags in place of `k`: the same answer |
| P6 | each arm agrees with at least three of the other five |

P5 holds because `n - k` cuts leave out `k - 1` gaps: the largest `n -
k` sums less the smallest `n - k` are the whole less the smallest `k -
1`, less the whole less the largest `k - 1`.

The differential prints `400 cases, total 19915161216: checksum
337901233, 14400 checks over 6 arms: 0 failures` under every lane in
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
| M1 | ★: k cuts, not k - 1 | P1 187, P5 248, P6 187 |
| M2 | ★: the largest less one place | P1 216, P5 242, P6 216 |
| M5 | ★: only the largest summed | P1 163, P5 247, P6 163 |
| M7 | heaps: the largest kept k | P1 261, P3 261, P5 300, P6 261 |
| M8 | heaps: the first pair skipped | P1 128, P2 78, P5 127, P6 128 |
| M10 | heaps: the smallest left in | P1 119, P2 149, P5 100, P6 119 |
| M11 | naive: a bag costs its first weight twice | P1 153, P2 111, P6 153 |
| M12 | naive: the worst also the best | P1 399, P3 400, P4 123, P5 322, P6 399 |
| M15 | naive: the bags from one fewer | P1 264, P3 264, P5 300, P6 264 |
| M16 | rec: the merge takes the right unless the left is 2 below | P1 28, P2 44, P4 28, P6 28 |
| M17 | rec: the right half dropped | P1 96, P2 108, P6 96 |
| M19 | rec: the bottom one more | P1 264, P4 264, P5 179, P6 264 |
| M21 | iter: the pairs unsorted | P1 137, P2 149, P6 137 |
| M23 | iter: each weight with itself | P1 236, P5 281, P6 236 |
| M24 | iter: one fewer at the top | P1 264, P3 264, P5 179, P6 264 |
| M26 | solution: the sum less the second | P1 146, P6 146 |
| M30 | solution: the answer cut to 20 bits | P1 21, P4 13, P6 21 |

P1 and P6 kill all seventeen, P5 eleven, P2 six, and P3 and P4 four
each. A uniform shift or scale of the weights moves every arm's sums
alike, so P3 and P4 catch only edits that count a wrong number of sums
or add a fixed amount: P3 the heaps arm's largest kept `k`, the naive
arm's worst as the best and bags from one fewer, and the iter arm's one
fewer at the top (M7, M12, M15, M24); P4 the naive arm's worst as the
best, the rec arm's merge and bottom one more, and the template's answer
cut to 20 bits (M12, M16, M19, M30).

Five of the thirty-one first edits were replaced, each for crashing the
same way under both backends: the naive arm's empty bag allowed (an
index past the end) and its last bag from the first marble (an
`i64.MIN` left in a sum overflowing), the rec arm's top read from one
place lower (a slice past the end), and the template's `k` left as
given and its windows of 3 (each a slice past the end on short inputs).
They became M13, M14, M18, M27 and M29.

Fourteen are not kept, and none survives. Eight fail exactly as another
edit: the ★ arm's sums unsorted and the template's sort dropped (M3,
M28) as the iter arm's pairs unsorted (M21); the ★ arm's neighbours two
apart and the iter arm's weights two apart (M4, M25) alike; the heaps
arm's sum doubled from the left and the naive arm's last weight twice
(M9, M13) as M11; and the heaps arm's both heaps smallest first and the
iter arm's top from the front (M6, M22) alike. The other six (M14, M18,
M20, M27, M29, M31) fail in ways of their own and are left out only
because each arm keeps three and the template two.

## Verification

Every arm prints the same output as `marbles.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.7 s and the differential 0.8 s; under
`karac __mir-llvm-asan` the arms take 0.4 to 0.6 s.

## Benchmarks

The bench builds 5 arrays of 10^5 weights to 10^9 once from its own
generator, then makes 10 passes. Each pass asks every array, starting
at an offset the checksum so far picks, with `k` set by the pass (1,
9974, 19947, ...), and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages: the C twin
sorts with `qsort`, the others with their library sort. Every
implementation prints `10 passes over 5 arrays of 100000 weights:
checksum 617832010`.

BENCHTAB
