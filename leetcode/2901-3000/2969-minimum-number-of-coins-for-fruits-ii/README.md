# 2969. Minimum Number of Coins for Fruits II

You are at a fruit market with different types of exotic fruits on
display.

You are given a **1-indexed** array `prices`, where `prices[i]`
denotes the number of coins needed to purchase the `i`th fruit.

The fruit market has the following offer:

- If you purchase the `i`th fruit at `prices[i]` coins, you can get
  the next `i` fruits for free.

**Note** that even if you **can** take fruit `j` for free, you can
still purchase it for `prices[j]` coins to receive a new offer.

Return *the **minimum** number of coins needed to acquire all the
fruits*.

```
prices = [3, 1, 2]                         ->  4
prices = [1, 10, 1, 1]                     ->  2
prices = [26, 18, 6, 12, 49, 7, 45, 45]   ->  39
```

**Constraints:** `1 <= prices.length <= 10^5`; `1 <= prices[i] <=
10^5`.

This is [2944](../2944-minimum-number-of-coins-for-fruits/) with 100
times as many fruits, so the O(n^2) scans that 2944's ★, forward and
memo arms make over each window are out: every arm here keeps the
window's minimum as it slides.

## Approaches

| file | mechanism |
|---|---|
| `coins.kara` ★ | from the right: best[i] is fruit i's price plus the cheapest best[j] over the next purchase it leaves open, i + 1 ..= 2i + 2 (0-indexed), past the end costing nothing; the window's minimum kept in a `VecDeque`, indices rising front to back and costs falling, so the back is the cheapest and leaves first. O(n) |
| `coins_heap.kara` | the same costs, the window's minimum read off a `PriorityQueue` of (cost, index) pairs whose top is thrown away while its index has slid out past the right end. O(n log n) |
| `coins_tree.kara` | the same costs, each written into a bottom-up segment tree of minimums over places 0..=n, and the window asked for its minimum by walking up from both ends. O(n log n) |
| `coins_forward.kara` | from the left: the least spent to own fruits 0..i with fruit i bought is its price plus the cheapest purchase k before it whose free fruits reach i - 1, a window sliding right with its minimum in a `VecDeque`; the answer is the cheapest purchase whose free fruits reach the end. O(n) |
| `coins_solution.kara` | a Rust solution as LeetCode's Rust users write it: 1-indexed over `(1..=n).rev()`, the costs summed into `prices` in place, and a `VecDeque<usize>` read with `while let Some(&j) = q.front()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
prices, LeetCode's most, up to 10^5, and 10^5 falling prices; then a
total and a checksum over 20000 random cases of 1 to 60 prices up to
10, 1000 or 10^5. `coins.py` mirrors the ★ arm and its output is
byte-identical.

```
4 2 39
203092 1468962
20000 random cases: 862853848 coins, checksum 340776297
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of fruits to buy taken in turn, kept when
each fruit is bought or free from a bought one (buying the i-th,
1-indexed, frees the next i), and the cheapest kept. It draws 2000
random cases of 1 to 12 prices up to 5, 20 or 100, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every price doubled: twice the cost |
| P3 | one more fruit at the end: never cheaper |
| P4 | the first price plus 5: the cost plus 5 |
| P5 | from the first price to the sum of all prices |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 81377 coins: checksum 400477864,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the window one short on the right | P1 1606, P6 1606 |
| M2 | ★: the newest cost read, not the window's cheapest | P1 1834, P6 1834 |
| M3 | heap: a purchase at the window's right end thrown away | P1 1834, P3 532, P6 1834 |
| M4 | heap: each fruit's price pushed, not its cost | P1 1172, P6 1172 |
| M5 | tree: the place past the last fruit costing 1 | P1 2000, P2 2000, P5 166, P6 2000 |
| M6 | tree: each fruit's price stored, not its cost | P1 1172, P6 1172 |
| M7 | forward: the window starting one place late | P1 1296, P6 1296 |
| M8 | forward: the last purchases tried one too few | P1 537, P3 68, P6 537 |
| M9 | solution: the window one short on the right | P1 1296, P6 1296 |
| M10 | solution: the last fruit that frees nothing past the end left unsummed | P1 964, P6 964 |

## Benchmarks

The bench draws 200 lists of 10000 prices up to 10^5, all first, then
answers each 5 times by the ★ arm in all five languages, every cost
folded into the checksum. The C and Go mirrors keep the deque on an
array of n + 1 slots, its front growing downward, where Rust and
Python use their library deques. Every implementation prints `200
lists of 10000 prices, 5 rounds: checksum 47733852`.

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

The four arms of my own and the differential checked clean as written:
`window.back().is_some_and(|j| *j > reach)` on a `VecDeque[i64]`,
`best[window.back() ?? n]`, the heap arm's `while let Some((_, j)) =
heap.peek()` destructuring the pair, and `match window.front() { Some(k)
=> paid[k], None => 0 }` as an operand of `+`.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: the `use std::collections::VecDeque;` line went, and
`VecDeque<usize>` became `VecDeque[i64]`; `struct Solution {}` came
for the `impl`; the `mut prices: Vec<i32>` parameter became `prices:
own Vec[i32]` rebound by `let mut prices = prices;`; both `while let
Some(&j) = q.front()` and `q.back()` became `while let Some(j) =
q.front().cloned()`; the `&Vec<i64>` parameter became `ref Vec[i64]`;
the widening `as i64` on the call went; `Solution::` took `.`, and
`|&x|` lost its `&`. `(1..=n).rev()`, `*q.front().unwrap() - 1` and
the in-place `prices[i - 1] += ..` passed as written.
