# 2952. Minimum Number of Coins to be Added

You are given a **0-indexed** integer array `coins`, representing the
values of the coins available, and an integer `target`.

An integer `x` is **obtainable** if there exists a subsequence of
`coins` that sums to `x`.

Return *the **minimum** number of coins **of any value** that need to
be added to the array so that every integer in the range* `[1, target]`
*is **obtainable***.

A **subsequence** of an array is a new **non-empty** array that is
formed from the original array by deleting some (**possibly none**) of
the elements without disturbing the relative positions of the
remaining elements.

```
coins = [1, 4, 10], target = 19                ->  2
coins = [1, 4, 10, 5, 7, 19], target = 19      ->  1
coins = [1, 1, 1], target = 20                 ->  3
```

**Constraints:** `1 <= target <= 10^5`; `1 <= coins.length <= 10^5`;
`1 <= coins[i] <= target`.

## Approaches

| file | mechanism |
|---|---|
| `coins.kara` ★ | greedy over the coins sorted: while every amount up to `reach` is makeable, a coin `c <= reach + 1` stretches that to `reach + c`, and otherwise a coin of `reach + 1` is added, the most one coin can stretch it. O(n log n + log target) |
| `coins_heap.kara` | the same greedy with the coins in a `PriorityQueue`, smallest first, `peek` guarded by a match arm `Some(c) if *c <= reach + 1`. O(n log n + log target) |
| `coins_counted.kara` | the coins tallied in a `SortedMap` of value to count, each value taken whole (`reach += value * count`) once the gap below it is filled. O(n log n + log target) |
| `coins_fold.kara` | the sorted coins folded with a `(reach, added)` state, each gap below a coin filled by a recursive `doubled_until`. O(n log n + log target) |
| `coins_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut coins: Vec<i32>` sorted in place, walked by a `usize` index with an `i64` reach, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
random coins up to 10^5 with target 10^5, LeetCode's most, then 10^5
coins all of 10^5; then a total and a checksum over 20000 random cases
of 1 to 100 coins up to 10, 1000 or 10^5 with a target up to 10^5.
`coins.py` mirrors the ★ arm and its output is byte-identical.

```
2 1 3
0 17
20000 random cases: 181281 coins added, checksum 120134009
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every multiset of 0, 1, 2, ... added coins of value 1
to `target` tried in turn, the first whose subsequence sums, with the
given coins, make every amount 1 to `target` (a bitset of the sums).
It draws 1000 random cases of 1 to 4 coins up to 3, 8 or 20 with a
target up to 12, and an extra coin up to 20 for P3, all before any arm
answers. The coins may exceed the target here, which the constraints
rule out; every arm takes them.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the coins reversed: the same answer |
| P3 | one more coin of any value: no more coins needed |
| P4 | the target one higher: no fewer coins needed |
| P5 | never more than the target's bit length (1, 2, 4, ... always do) |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, 1891 coins added: checksum
352766852, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases (every multiset
through `combinations_with_replacement`, the sums as a set) gives the
same total and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a coin of exactly reach + 1 refused | P1 428, P6 428 |
| M2 | ★: stops one short of the target | P1 203, P6 203 |
| M3 | heap: a coin of reach + 2 taken | P1 338, P6 338 |
| M4 | heap: the coin taken never leaves the heap | P1 407, P6 407 |
| M5 | counted: each value counted once | P1 103, P6 103 |
| M6 | counted: the gap filled past the target | P1 190, P3 66, P5 160, P6 190 |
| M7 | fold: the gap filled to the coin, not one below | P1 428, P6 428 |
| M8 | fold: the last stretch one short | P1 50, P3 30, P6 50 |
| M9 | solution: stops when only the target is missing | P1 203, P6 203 |
| M10 | solution: a coin of 1 added, not of x | P1 591, P5 411, P6 591 |

## Benchmarks

The bench draws 20000 purses of 500 coins up to 10^5 with a target up
to 10^9, all first, then answers each 10 times by the ★ arm in all five
languages, each answer folded into the checksum. The sort of each
purse's copy is most of the work. Every implementation prints `20000
purses of 500 coins, 10 rounds: checksum 988027750`.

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

The four arms of my own checked clean as written. The heap arm's
`PriorityQueue` gives up its least value first, so the greedy reads
the coins in the same order as the sorted arms.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the `mut
coins: Vec<i32>` parameter became `coins: own Vec[i32]` with a `let
mut coins = coins;` rebinding; `sort_unstable` became `sort`; `let
(mut ans, mut x, mut i)` became `let mut (ans, x, i)`, and the `1i64`
and `0usize` suffixes went, the types coming from use; `&&` became
`and`; the `&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::`
took `.`, and `|&x|` lost its `&`. The fix also dropped the widening
`as i64` from `x += coins[i] as i64` and from the wrapper's return, as
an `i32` widens to `i64` where one is wanted, and kept the one in
`coins[i] as i64 <= x`.
