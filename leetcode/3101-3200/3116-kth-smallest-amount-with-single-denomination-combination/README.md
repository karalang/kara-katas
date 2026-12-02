# 3116. Kth Smallest Amount With Single Denomination Combination

You are given an integer array `coins` representing coins of different
denominations and an integer `k`. You have an infinite number of coins
of each denomination, but you are not allowed to combine coins of
different denominations.

Return the `k`-th **smallest** amount that can be made using these
coins.

```
coins = [3,6,9], k = 3  ->  9
coins = [5,2],   k = 7  ->  12
```

**Constraints:** `1 <= coins.length <= 15`; `1 <= coins[i] <= 25`; `1
<= k <= 2 * 10^9`; `coins` contains pairwise distinct integers.

## Approaches

An amount can be made exactly when some denomination divides it.

| file | mechanism |
|---|---|
| `kth.kara` ★ | binary search on the amount; the reachable amounts up to x counted by inclusion-exclusion, the sum of ±x / lcm over the subsets, each subset's lcm and sign built once from the subset without its lowest bit. O(2^m (m + log(k min))) |
| `kth_pointers.kara` | the amounts walked in order as a merge of the multiples: one pointer per denomination, the smallest taken and every pointer on it moved on. O(k m) |
| `kth_heap.kara` | a smallest-first `PriorityQueue` of (amount, denomination), each pop pushing the next multiple, an amount popped again not counted twice. O(k m log m) |
| `kth_dfs.kara` | the ★'s binary search with the count as a recursive walk over subsets that stops where a subset's lcm passes x. O(2^m log(k min)) at worst |
| `kth_solution.kara` | a Rust solution as LeetCode's Rust users write it: a counting closure recomputing every mask's lcm with a nested `fn gcd`, the sign from `count_ones()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the 15
denominations 11 to 25 for k = 200000, and 19, 21, 23, 25 for k =
150000; then 5000 random sets of 1 to 6 different denominations from 1
to 25 with k from 1 to 300, the amounts summed and a checksum. The k in
the harness stays small enough for the pointer and heap arms, which
walk every amount up to the answer. `kth.py` mirrors the ★ arm, and its
output is byte-identical.

```
9 12
398107 874667
5000 random sets: amount sum 3726786, checksum 234730088
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the amounts 1, 2, 3, ... are walked, each kept when
some denomination divides it, until the k-th is kept. It draws 2000
random sets of 1 to 5 different denominations from 1 to 15 with k from
1 to 60, all before any arm answers.

| | property |
|---|---|
| P1 | the amount is the literal reading's |
| P2 | the denominations listed backwards: the same amount |
| P3 | twice the first denomination added when missing: the same amount |
| P4 | every denomination doubled: twice the amount |
| P5 | k + 1: a larger amount |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 sets, amount sum 215668: checksum
176437893, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same sets, the same walk over
the amounts, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every subset counted with a plus | P1 1407, P3 1492, P5 645, P6 1407 |
| M2 | ★: the search after more than k amounts | P1 1124, P6 1124 |
| M3 | ★: a subset's product taken for its lcm | P1 804, P3 1347, P4 1260, P5 111, P6 804 |
| M4 | pointers: only the first pointer on a shared amount moved | P1 1407, P3 1502, P5 369, P6 1407 |
| M5 | pointers: every denomination's first multiple skipped | P1 2000, P6 2000 |
| M6 | heap: a shared amount counted once per denomination | P1 1407, P3 1502, P5 369, P6 1407 |
| M7 | heap: every other multiple pushed | P1 1939, P3 1504, P6 1939 |
| M8 | dfs: the walk stops at the first denomination past x | P1 417, P2 569, P3 380, P4 2, P5 88, P6 417 |
| M9 | dfs: the sign never flipped | P1 1407, P3 1492, P5 645, P6 1407 |
| M10 | solution: the signs swapped | P1 1124, P6 1124 |

## Benchmarks

The bench runs the ★ arm on 6000 random sets of 8 different
denominations from 1 to 25 with k up to 2 * 10^9, built first, in all
five languages, every amount folded into the checksum. Every
implementation prints `6000 sets of 8 denominations: checksum
933051016`.

BENCHTAB

## Verification

All five arms print the same output as `kth.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm's counting closure was first written with its return type,
`|x: i64| -> i64 { .. }`; `karac check` names it E0001 and the `-> i64`
was removed as the fix offers. The other three arms of my own and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run of
20 fixes; a second run found nothing left. The nested `fn gcd` was
moved above `impl Solution` and `struct Solution {}` added; the
closure's `-> i64` was dropped; the `0i64`, `1i64` suffixes and the
`as i64` on `k` in the comparison were dropped; `let (mut lo, mut hi) =
(1i64, ..)` became `let mut (lo, hi) = (1, ..)`; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&x|` became `|x|` and `Solution::`
became `Solution.`. `1u32 << n`, `mask.count_ones()` and the
`*coins.iter().min().unwrap()` deref were kept as written.
