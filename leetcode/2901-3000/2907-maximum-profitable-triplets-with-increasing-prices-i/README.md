# 2907. Maximum Profitable Triplets With Increasing Prices I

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

**Constraints:** `3 <= n == prices.length == profits.length <= 2000`;
`1 <= prices[i] <= 10^6`; `1 <= profits[i] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `triplets.kara` ★ | middle out: for each middle item, the best profit to its left at a lower price and the best to its right at a higher price; a middle with both makes a triplet. O(n²), which 2000 items allow |
| `triplets_chain.kara` | the triplet grown one item at a time: the best increasing pair ending at each item, as an `Option`, then the best triplet as such a pair plus a dearer later item. O(n²), two passes |
| `triplets_fenwick.kara` | middle out with two prefix-maximum Fenwick trees over the prices' ranks, one filled left to right and one right to left over the ranks reversed. O(n log n), as part II's 50000 items would need |
| `triplets_iter.kara` | middle out as iterator chains: each side a `filter` and a `max` that is `None` when the side is empty, the sides joined by `and_then`, the triplets folded with `filter_map` and `max`. O(n²) |
| `triplets_solution.kara` | a Rust solution as LeetCode's Rust users write it: middle out over `usize` indices on `i32` arrays, `if let (Some(l), Some(r))` on the two sides' maxima, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples, then how
many of 2005 random cases have no triplet, the total profit of the
rest and a checksum: 2000 cases of 3 to 200 items and 5 of 2000,
LeetCode's most, with prices below a random bound (a small one makes
ties) and profits up to 10^6. `triplets.py` mirrors the ★ arm and its
output is byte-identical.

```
19 15 -1
2005 random cases: 25 with no triplet, profits total 5590950599, checksum 40328228
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every triplet `i < j < k`, kept when its prices
strictly rise, and the largest profit sum among them. It draws 2000
random cases of 3 to 40 items, half with prices below 10 or less so
that ties are common, half below a bound up to 10^6, and profits up to
10^6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer equals the literal reading |
| P2 | every profit one larger: the answer 3 larger, or still -1 |
| P3 | the items reversed and each price p made 2000001 - p: the same answer |
| P4 | every price doubled: the same answer |
| P5 | -1 exactly when the prices have no strictly rising triplet, found by patience: the smallest last price of a rising pair so far |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 324 with no triplet: checksum
517102824, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an equal price taken on the left | P1 434, P3 551, P5 123, P6 434 |
| M2 | ★: a middle with one side enough | P1 244, P2 244, P5 214, P6 244 |
| M3 | chain: the last pair kept, not the best | P1 1033, P3 1364, P6 1033 |
| M4 | chain: an equal price closes a triplet | P1 413, P3 551, P5 110, P6 413 |
| M5 | fenwick: the left side reads its own rank | P1 434, P3 551, P5 123, P6 434 |
| M6 | fenwick: the right side reads its own rank | P1 413, P3 551, P5 110, P6 413 |
| M7 | iter: an empty right side counted as 0 | P1 204, P2 204, P3 130, P5 178, P6 204 |
| M8 | iter: no triplet answered 0 | P1 324, P2 324, P5 324, P6 324 |
| M9 | solution: the second item never a middle | P1 61, P3 114, P5 15, P6 61 |
| M10 | solution: the middle's profit left out | P1 1676, P2 1676, P6 1676 |

## Benchmarks

The bench draws 16 cases of 2000 items, LeetCode's most, with prices
below a random bound and profits up to 10^6, all first, then answers
each twice by the ★ arm in all five languages. Every implementation
prints `16 cases of 2000, 2 rounds: profits total 95819506, checksum
359501967`.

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

The four arms of my own checked clean as written.

LeetCode's Rust template took 16 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `let mut ans = -1` became `let mut ans: i32 = -1`,
the type the method returns; the `|&i|` and `|&x|` patterns lost their `&`;
`Solution::` took `.`, and the `as i64` that widens the `i32` answer
was dropped as lossless.
