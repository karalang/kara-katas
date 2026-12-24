# 3479. Fruits Into Baskets III

Given arrays `fruits` and `baskets` of equal length,
place the fruits one at a time from left to right:
each fruit goes into the leftmost still-available
basket whose capacity is at least its quantity, and
each basket holds at most one fruit. A fruit with no
fitting available basket is unplaced. Return the
number of unplaced fruits.

```
fruits = [4,2,5], baskets = [3,5,4]  ->  1
fruits = [3,6,1], baskets = [6,4,7]  ->  0
```

**Constraints:** `fruits.length == baskets.length`,
`1 <= n <= 10^5`; `1 <= fruits[i], baskets[i] <=
10^9`. Each arm is `fn num_of_unplaced_fruits(fruits:
Vec[i64], baskets: Vec[i64]) -> i64` (the solution
arm as `Solution.num_of_unplaced_fruits`; the brute
arm as `num_of_unplaced_fruits_brute`), keeping
LeetCode's own method name (`numOfUnplacedFruits`)
for the question.

## Approaches

| file | mechanism |
|---|---|
| `fruits_into_baskets_iii.kara` ★ | an iterative segment tree over basket capacities storing each segment's maximum in a flat `Vec` of `2 * size` entries (`size` the next power of two): if the root maximum is below the fruit it is unplaced, otherwise descend from the root preferring the left child whenever its maximum can hold the fruit, landing on the leftmost available fitting basket; zero that leaf (capacities are `>= 1`, so `0` marks a used basket) and refresh the maxima back up to the root; O(n log n) |
| `fruits_into_baskets_iii_solution.kara` | the Solution template's arm, sqrt decomposition: split a copy of the capacities into blocks of about `sqrt(n)` (found by growing `block` while `(block + 1)^2 <= n`) with a per-block maximum, skip blocks whose maximum is too small, scan the first block that can hold the fruit for its leftmost fitting basket, zero it and recompute that block's maximum; blocks and baskets are both scanned left to right, so the leftmost fit is preserved; O(n·sqrt(n)) |
| `fruits_into_baskets_iii_brute.kara` | no index structure: a `Vec[bool]` of used flags, and for each fruit a left-to-right scan for the first unused basket with capacity at least the quantity, marking it used; a fruit the scan cannot place is counted unplaced; O(n^2) |
| `differential.kara` | the three arms against a literal remaining-baskets oracle, thirteen more properties |

Idiomatic probing notes. Almost everything probed
worked as written: the star arm's flat segment tree
with `Vec.filled(2 * size, 0)`, the build and update
`while` loops with `tree[2 * node].max(tree[2 * node
+ 1])` and the left-preferring descent; the solution
arm's block-size growth loop, `(start + block)
.min(n)` block end and per-block maximum recompute;
the brute arm's `Vec.filled(n, false)` used flags;
the harness's `shown.iter().map(|x| f"{x}")
.collect()` joined with `" "`; and the differential's
`remaining.remove(at)` on a `Vec`, `iter().min()` /
`iter().max()` with `unwrap_or`, and `filter(...)
.count()` over both arrays. One diagnostic to
report, from the solution arm's first draft:
`let mut caps = baskets;` followed by `caps[i] = 0`
is rejected with `E0517`, because `caps` is bound
from the bare parameter `baskets`, which borrows, so
an assignment through `caps` cannot modify it; the
diagnostic itself suggests declaring the parameter
`own` or `mut ref`. The arm keeps the plain
signature the other arms use and instead copies
explicitly with `baskets.iter().collect()`, which is
also what the differential's oracle does for its
remaining-baskets `Vec`. That is the ownership
semantics working as designed, not a feature gap;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[1]/[1]` and `[2]/[1]` (single exact fit
and single miss), `[1]/[1000000000]` and
`[1000000000]/[999999999]` (the value ceiling, both
ways), `[5,5]/[5,5]` (duplicate exact fits),
`[5,6]/[6,5]` (the leftmost trap: the `5` takes the
`6` basket and the `6` is stranded) against
`[6,5]/[6,5]`, `[3,3,3]/[2,2,2]` (nothing fits),
`[1,1,1]/[9,9,9]` (everything fits early baskets),
`[2,1]/[1,2]` (skipping a too-small basket),
`[4,4,4]/[4,3,4]`, `[1,2,3,4]/[4,3,2,1]` and its
reverse `[4,3,2,1]/[4,3,2,1]`, `[10,1,10]/
[10,10,1]`, `[1,10]/[10,1]` (leftmost trap again),
`[7,7,1]/[7,1,7]`, `[8,2,8,2]/[2,8,2,8]`,
`[9,1,9]/[9,9,8]`, `[2,2,1]/[1,2,2]` and
`[1000000000,1]/[1000000000,1000000000]`,
space-joined (`1 0 0 1 0 1 0 1 0 3 0 0 1 2 0 1 1 0
0 1 0 0`); a big case, `n = 5000` (sized so the
brute arm's O(n^2) scan stays feasible on the same
harness) with `fruits[i] = (i * 2654435761) %
1000000000 + 1` and `baskets[i] = (i * 3266489917 +
12345) % 1000000000 + 1`, which answers `179`; and
2000 random cases from the LCG (`n` in `1..60`, then
fruits and baskets with values in `1..30`, drawn in
that order, within the constraints) (`2000 random
cases: checksum 145273529`). The checksum folds in
each answer as `check = (check * 131 + got) %
1000000007`. `fruits_into_baskets_iii.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: keep the remaining baskets in
a `Vec` in order, and for each fruit scan it from
the left for the first capacity that fits, removing
that basket (`Vec.remove`, so later baskets shift
left and stay in order); a fruit with no fitting
remaining basket is unplaced -- no segment tree, no
blocks, no used flags. 1500 random cases from the
LCG (`n` in `1..12`, fruits then baskets with values
in `1..6`, so exact fits, leftmost traps, duplicates
and unplaceable fruits are all common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between `0` and `n` |
| P3 | fruits larger than the largest basket are a lower bound on the answer |
| P4 | the placed count is at most the number of baskets holding the smallest fruit |
| P5 | scaling every quantity and capacity by `3` preserves the answer |
| P6 | shifting every quantity and capacity by `7` preserves the answer |
| P7 | enlarging the first basket by `10` does not increase the answer |
| P8 | shrinking the first fruit to `1` does not increase the answer |
| P9 | if the smallest basket holds the largest fruit, the answer is `0` |
| P10 | if the largest basket is below the smallest fruit, the answer is `n` |
| P11 | a single pair is placed exactly when capacity reaches quantity |
| P12 | all fruits equal to all baskets answers `0` |
| P13 | every fruit one above every basket answers `n` |
| P14 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum
280343372, 25500 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 10 random cases of
`n = 20000` from the LCG (fruits then baskets, values
in `1..1000000000`, within the constraints), folding
each unplaced count into the checksum. Every
implementation prints `10 random cases: checksum
124750574`; that sink was verified identical across
the Rust, C and Python mirrors, and `bench.sh`
checks the compiled Kara sink against the mirrors
before timing. Generation is inside the timed region
for every implementation; per case it draws 40,000
LCG values against the segment tree's `n log n`
descent-and-update work over 20,000 fruits, so
generation is the smaller share but not negligible.
The Go mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.6 at the start and 1.1 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 34 ms, Rust 39 ms (39 ms overflow-checks), C 35 ms, Python 1.23 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
