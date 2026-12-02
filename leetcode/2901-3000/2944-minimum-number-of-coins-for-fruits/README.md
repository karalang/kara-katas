# 2944. Minimum Number of Coins for Fruits

You are given a **1-indexed** integer array `prices` where `prices[i]`
denotes the number of coins needed to purchase the `i`th fruit.

The fruit market has the following reward for each fruit:

- If you purchase the `i`th fruit at `prices[i]` coins, you can get
  any number of the next `i` fruits for free.

**Note** that even if you **can** take fruit `j` for free, you can
still purchase it for `prices[j]` coins to receive its reward.

Return *the **minimum** number of coins needed to acquire all the
fruits*.

```
prices = [3, 1, 2]                         ->  4
prices = [1, 10, 1, 1]                     ->  2
prices = [26, 18, 6, 12, 49, 7, 45, 45]   ->  39
```

**Constraints:** `1 <= prices.length <= 1000`; `1 <= prices[i] <=
10^5`.

## Approaches

| file | mechanism |
|---|---|
| `coins.kara` ★ | from the back: the cheapest way to have fruits `i` onward with `i` bought is its price plus the cheapest next purchase among `i + 1` to `2i + 1`, past the end costing nothing. O(n^2) |
| `coins_deque.kara` | the same costs, the window `i + 1` to `2i + 1` kept as a monotonic `VecDeque`: its front the cheapest, indices past `2i + 1` dropped as `i` falls, costs no cheaper than a new one dropped before it joins. O(n) |
| `coins_forward.kara` | forwards: the cheapest way to have fruits 1 to `i` with `i` bought, the purchase before it some `j` whose free run reaches `i - 1`; the answer the cheapest purchase whose free run reaches the last fruit. O(n^2) |
| `coins_memo.kara` | top down: a recursion on the fruit bought next, each answer kept in a `Map`. O(n^2) |
| `coins_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `dp` vector from the back over `usize` indices, each entry the price plus `*dp[i + 1..=hi].iter().min().unwrap()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
fruits, LeetCode's most, at random prices up to 10^5, then 1000 fruits
at price 1; then a coins total and a checksum over 2000 random cases of
1 to 200 fruits at prices up to 10, 1000 or 10^5. `coins.py` mirrors
the ★ arm and its output is byte-identical.

```
4 2 39
67398 9
2000 random cases: coins total 33220670, checksum 273846993
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of fruits to buy, kept when it buys the first
and every other fruit is bought or falls in the free run of one bought
before it, and the cheapest such set's price. It draws 1000 random
cases of 1 to 9 fruits at prices up to 3, 20 or 1000, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every price doubled: the answer doubled |
| P3 | one fruit's price raised by 5: the answer no lower, at most 5 higher |
| P4 | a fruit at price 7 added at the end: the answer no lower, at most 7 higher |
| P5 | the answer is at least the first price and at most the sum of all |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, coins total 274889: checksum
347742281, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the statement over the same
cases gives the same total and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the very next fruit never the next purchase | P1 254, P6 254 |
| M2 | ★: the window's far end left out | P1 753, P6 753 |
| M3 | deque: the window one short at the far end | P1 753, P6 753 |
| M4 | deque: the dearer costs kept at the back | P1 880, P6 880 |
| M5 | forward: a free run must reach the bought fruit | P1 560, P4 157, P6 560 |
| M6 | forward: a free run ending on the last fruit not enough | P1 264, P4 111, P6 264 |
| M7 | memo: a full free run never taken | P1 753, P6 753 |
| M8 | memo: an answer kept under the next fruit | P1 560, P4 157, P6 560 |
| M9 | solution: the window's far end left out | P1 753, P6 753 |
| M10 | solution: the answer read one fruit late | P1 939, P5 352, P6 939 |

## Benchmarks

The bench draws 1000 cases of 1000 fruits, LeetCode's most, at prices
up to 10^5, all first, then answers each 5 times by the ★ arm in all
five languages. Every implementation prints `1000 cases of 1000 fruits,
5 rounds: checksum 75999810`.

BENCHTAB

## Verification

All five arms print the same output as `coins.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The deque arm first named its window `Deque[i64]`. The check refused
the name (E0100, E0104) and asked whether `VecDeque` was meant, and its
fix wrote `VecDeque`. The other arms checked clean as written.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![0; n + 2]` became `Vec.filled(n + 2, 0i32)`,
its element typed from the `i32` prices it is added to; the wrapper's
`as i64` on the `i32` answer was dropped as lossless; `Solution::` took
`.`, and the `|&x|` lost its `&`. The `..=` slice, the deref of
`min()`'s item and the `unwrap()` passed as written.
