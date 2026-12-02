# 2921. Maximum Profitable Triplets With Increasing Prices II

Given the **0-indexed** arrays `prices` and `profits` of length `n`.
There are `n` items in a store where the `i`th item has a price of
`prices[i]` and a profit of `profits[i]`.

We have to pick three items with the following condition:

- `prices[i] < prices[j] < prices[k]` where `i < j < k`.

If we pick items with indices `i`, `j` and `k` satisfying the above
condition, the profit would be `profits[i] + profits[j] + profits[k]`.

Return *the **maximum profit** we can get, and* `-1` *if it's not
possible to pick three items with the given condition.*

```
prices = [10, 2, 3, 4],    profits = [100, 2, 7, 10]     ->  19
prices = [1, 2, 3, 4, 5],  profits = [1, 5, 3, 4, 6]     ->  15
prices = [4, 3, 2, 1],     profits = [33, 20, 19, 87]    ->  -1
```

**Constraints:** `3 <= n == prices.length == profits.length <= 50000`;
`1 <= prices[i] <= 5000`; `1 <= profits[i] <= 10^6`.

Part I (kata 2907) allows 2000 items and prices up to 10^6; here the
items reach 50000, so its quadratic arms are out, and the prices stop
at 5000, so a tree can be indexed by the price itself.

## Approaches

Every arm works middle out: for each middle item, the best profit
before it at a lower price and the best after it at a higher price.

| file | mechanism |
|---|---|
| `triplets.kara` ★ | two prefix-maximum Fenwick trees indexed by the price itself, one filled left to right and one right to left over the prices reversed. O(n log P) |
| `triplets_segment.kara` | an iterative segment tree over the prices 0 to 5000 as a `struct MaxTree` with methods: leaves at `size + price`, an update climbing by halving, a range maximum walking both ends inward. One tree per side. O(n log P) |
| `triplets_offline.kara` | offline by price: the items sorted by price with `sort_by_key` and taken a price at a time, a Fenwick tree over positions answering the best before an item among the cheaper ones; every item of a price is asked before any of them goes in, so ties never count. The right side is the same from the dearest down over positions reversed, passed in as a closure. O(n log n) |
| `triplets_stairs.kara` | a `SortedMap` kept as a staircase from price to best profit, every entry a cheaper one already matches removed, read with `lower`; the right side the mirror image with `higher` and `ceiling`. O(n log n) |
| `triplets_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `struct Bit` of prefix maxima over `usize` prices with `&mut self` and `&self` methods and `i.wrapping_neg()`, `i32` profits, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples, then how
many of 2003 random cases have no triplet, the total profit of the rest
and a checksum: 2000 cases of 3 to 300 items and 3 of 50000, LeetCode's
most, with prices up to a bound of 5, 100 or 5000 (a small one makes
ties) and profits up to 10^6. `triplets.py` mirrors the ★ arm and its
output is byte-identical.

```
19 15 -1
2003 random cases: 11 with no triplet, profits total 5726358448, checksum 501203315
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every `i < j < k` with rising prices tried and the
largest profit sum kept, -1 when there is none. It draws 1800 random
cases of 3 to 30 items, prices up to a bound of 3, 10 or 5000 and
profits up to 1000, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the items reversed with every price `p` made `5001 - p`: the same answer |
| P3 | every profit raised by 1: -1 stays -1, any other answer grows by 3 |
| P4 | the prices replaced by their ranks among the distinct prices: the same answer |
| P5 | the answer is -1 exactly when no three prices rise (a quadratic longest-rising table), and at most the three largest profits together |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 241 with no triplet: checksum
604429554, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a cheaper item may cost the same | P1 566, P2 763, P5 85, P6 566 |
| M2 | ★: a dearer item may cost the same | P1 590, P2 763, P5 81, P6 590 |
| M3 | segment: the left range takes the middle's price | P1 566, P2 763, P5 85, P6 566 |
| M4 | segment: a raise overwrites instead of keeping the larger | P1 978, P2 245, P4 376, P6 978 |
| M5 | offline: the items taken dearest first on the left | P1 1670, P5 229, P6 1670 |
| M6 | offline: the right side's positions not reversed | P1 1660, P2 1708, P5 147, P6 1660 |
| M7 | stairs: the left side reads an equal price | P1 566, P2 763, P5 85, P6 566 |
| M8 | stairs: the falling side drops the better cheaper entries | P1 515, P2 779, P6 515 |
| M9 | solution: the right tree read at the item's own price | P1 590, P2 763, P5 81, P6 590 |
| M10 | solution: one side is enough | P1 265, P3 265, P5 209, P6 265 |

## Benchmarks

The bench draws 10 cases of 50000 items, LeetCode's most, prices up to
5000 and profits up to 10^6, all first, then answers each 8 times by
the ★ arm in all five languages. Every implementation prints `10 cases
of 50000 items, 8 rounds: checksum 978473530`.

BENCHTAB

## Verification

All five arms print the same output as `triplets.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written. The stairs arm
removes entries from the `SortedMap` inside `while let Some((q, best))
= rising.higher(p)`, the key read out of the map's own entry, and the
check accepts it.

LeetCode's Rust template took 36 `karac fix` edits in one run, the
wrapper included. Here every `usize` became `i64`, the struct's field
and `prices[i] as usize` included, where kata 2920's template kept its
`usize`s. A `mut i: usize` parameter became `i: i64` with a `let mut i
= i;` at the top of the body; `&mut self` and `&self` became `mut ref
self` and `self`; `let mut r = 0;` and `let mut ans = -1;` took an
`i32` annotation they need once nothing else fixes their type;
`prices[i] as usize` in `m + 1 - prices[i] as usize` was dropped,
leaving an `i32` subtracted from an `i64`. `i.wrapping_neg()` stayed.
`vec![0; n]` became `Vec.filled(n, 0)`, `Bit::new` and `Solution::`
took `.`, `&&` became `and`, and `struct Solution {}` came for the
`impl`.
