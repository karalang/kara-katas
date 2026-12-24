# 3477. Fruits Into Baskets II

Given two arrays `fruits` and `baskets`, both of
length `n`, where `fruits[i]` is the quantity of the
`i`-th type of fruit and `baskets[j]` is the capacity
of the `j`-th basket, place the fruits in order from
left to right: each fruit goes into the leftmost
available basket whose capacity is at least its
quantity, and each basket holds at most one fruit. A
fruit with no such basket is unplaced. Return the
number of unplaced fruits.

```
fruits = [4,2,5], baskets = [3,5,4]  ->  1
fruits = [3,6,1], baskets = [6,4,7]  ->  0
```

**Constraints:** `1 <= n <= 100`;
`1 <= fruits[i], baskets[i] <= 1000`. Each arm is
`fn num_of_unplaced_fruits(fruits: Vec[i64], baskets:
Vec[i64]) -> i64` (the solution arm as
`Solution.num_of_unplaced_fruits`; the brute arm as
`num_of_unplaced_fruits_brute`), keeping LeetCode's
own method name (`numOfUnplacedFruits`) for the
question.

## Approaches

| file | mechanism |
|---|---|
| `fruits_into_baskets_ii.kara` ★ | a segment tree of basket capacities in a flat array of twice the next power of two, each internal node holding its segment's maximum: a fruit whose quantity exceeds the root maximum fits nowhere and is unplaced, otherwise descend from the root taking the left child whenever its maximum fits the fruit (the right child only when it does not), which lands on the leftmost basket with capacity >= the fruit; zero that leaf (capacities are >= 1, so `0` marks a used basket) and recompute the maxima back up to the root; O(n log n) |
| `fruits_into_baskets_ii_solution.kara` | the Solution template's arm, sqrt decomposition: split the baskets into blocks of about `sqrt(n)` (block size found by a `while` loop) and keep each block's maximum remaining capacity; for each fruit scan the block maxima left to right -- a block whose maximum is too small cannot hold it, and the first block whose maximum fits contains the leftmost fitting basket, found by scanning inside the block -- then zero that basket and recompute the block's maximum; O(n sqrt n) |
| `fruits_into_baskets_ii_brute.kara` | no index structure at all: a `used` flag per basket (`Vec[bool]`), and for each fruit in order a plain left-to-right scan for the first unused basket whose capacity fits it, marking it used; a fruit that reaches the end of the scan is counted unplaced; O(n^2) |
| `differential.kara` | the three arms against a literal remaining-capacities oracle, thirteen more properties |

Idiomatic probing notes. Everything probed worked as
written: the star arm's `while` descent and ascent
over `Vec.filled(2 * size, 0)` with
`tree[2 * node].max(tree[2 * node + 1])` and
`continue` for an unplaced fruit; the solution arm's
`while (block + 1) * (block + 1) <= n` block sizing,
`baskets.clone()` for the mutable capacities,
`(start + block).min(n)` and the nested block scan
with `break`; the brute arm's `Vec.filled(n, false)`
used flags; the harness's
`shown.iter().map(|x| f"{x}").collect()` joined with
`" "`; and the differential's `clone()` + `sort()`
with `iter().rev().collect()` for descending fruits,
`filter(|x| *x > max_basket).count()` capturing a
local, `iter().min()`/`max()`, and the shift/scale
`map` collects. The one diagnostic met was `E0500`
(value moved) when a probe assigned `let mut sorted =
baskets;` and then reused `baskets`; the compiler's
own help suggested `baskets.clone()`, which is what
the arms and differential use. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[1]`/`[1]` (exact fit), `[2]`/`[1]`,
`[1]`/`[1000]` and `[1000]`/`[999]` (the constraint
extremes), `[5,5]`/`[5,4]` (the second fruit has
nowhere to go), `[5,4]`/`[4,5]` (skipping a too-small
basket), `[4,5]`/`[4,5]` and `[5,4]`/`[5,4]`,
`[3,3,3]`/`[3,3,3]` and `[3,3,3]`/`[2,2,2]` (all
placed, all unplaced), `[1,2,3]`/`[3,2,1]` (the
leftmost-greedy trap: `1` takes the `3` basket and
`3` is left unplaced) and its mirror
`[3,2,1]`/`[3,2,1]`, `[2,1]`/`[1,2]` and
`[1,2]`/`[1,2]`, `[10,1,10]`/`[10,10,1]` (the `1`
wastes the second `10` basket) and
`[10,10,1]`/`[10,10,1]`, `[7,7,7,7]`/`[7,6,7,6]`,
`[1000,1,1000]`/`[1000,1000,1]`, `[1,1000]`/`[1000,1]`
and `[2,3,4]`/`[4,3,2]`, space-joined (`1 0 0 1 0 1
1 0 0 0 0 3 1 0 0 0 1 0 2 1 1 1`); a big case,
`n = 100` (the constraint maximum) with
`fruits[i] = (i * 2654435761) % 1000 + 1` and
`baskets[i] = ((i + 37) * 3266489917) % 1000 + 1`,
which answers `13`; and 2000 random cases from the
LCG (`n` in `1..100`, fruits then baskets, values in
`1..1000`, drawn in that order, within the
constraints) (`2000 random cases: checksum
762210700`). The checksum folds in each answer as
`check = (check * 131 + got) % 1000000007`.
`fruits_into_baskets_ii.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: a mutable copy of the remaining
capacities walked with explicit `while` loops -- for
each fruit in order, scan the remaining capacities
from the left for the first one that fits, zero it,
and count the fruit unplaced when the scan runs off
the end. No segment tree, no block maxima, no used
flags. 1500 random cases from the LCG (`n` in
`1..12`, fruits then baskets, values in `1..6`, so
exact fits, ties and leftmost-greedy traps are
common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between `0` and `n` |
| P3 | fruits larger than the largest basket are certainly unplaced, so their count bounds the answer from below |
| P4 | when every basket fits every fruit, the answer is `0` |
| P5 | scaling every fruit and basket by `3` preserves the answer |
| P6 | shifting every fruit and basket by `7` preserves the answer |
| P7 | growing every basket by `1` does not increase the answer |
| P8 | growing every fruit by `1` does not decrease the answer |
| P9 | baskets in ascending order (leftmost fit = smallest sufficient, the optimal matching) do not increase the answer |
| P10 | processing the fruits in descending order does not increase the answer |
| P11 | all fruits equal and all baskets equal: the answer is `0` if the basket fits the fruit, else `n` |
| P12 | a single fruit is placed exactly when the single basket fits it |
| P13 | the placement is valid: placed fruits fit their original baskets, no basket is used twice, unplaced fruits had no remaining basket that fit, and the total is the answer |
| P14 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum
700674056, 25500 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 50 random cases of
`n = 20000` from the LCG (fruits then baskets, values
in `1..1000`), scaled far beyond the `n <= 100`
constraint so the work is measurable, folding each
unplaced count into the checksum. Every implementation
prints `50 random cases: checksum 979289668`; that
sink was verified identical across the Kara, Rust, C
and Python mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case generation draws 40,000 LCG
values while the segment tree processes 20,000 fruits
at about 15 descent and 15 ascent steps each, so the
algorithm dominates the generation. The C mirror
fixes the tree size at `32768` (the next power of two
above `n`) where the other mirrors compute it; the Go
mirror is written but untested -- no Go toolchain on
this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.6 at the start and 1.1 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 155 ms, Rust 182 ms (200 ms overflow-checks), C 268 ms, Python 8.07 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
