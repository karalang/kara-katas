# 3098. Find the Sum of Subsequence Powers

You are given an integer array `nums` of length `n`, and a **positive**
integer `k`.

The **power** of a subsequence is defined as the **minimum** absolute
difference between **any** two elements in the subsequence.

Return *the **sum** of **powers** of **all** subsequences of* `nums`
*which have length* ***equal to*** `k`.

Since the answer may be large, return it **modulo** `10^9 + 7`.

```
nums = [1,2,3,4], k = 3  ->  4
nums = [2,2],     k = 2  ->  0
nums = [4,3,-1],  k = 2  ->  10
```

**Constraints:** `2 <= n == nums.length <= 50`; `-10^8 <= nums[i] <=
10^8`; `2 <= k <= n`.

## Approaches

Order inside a subsequence does not matter to its power, so every arm
sorts first: then a subsequence's power is the smallest gap between
neighbours, and that smallest gap is one of the at most n(n-1)/2
differences two values make.

| file | mechanism |
|---|---|
| `power.kara` ★ | for each distinct gap d, largest first, the subsequences of length k whose neighbours are all at least d apart are counted by a DP over (length, last value); the values allowed before value i are a prefix of the sorted array, so a running prefix sum fills each length in O(n). Those with power exactly d are that count less the next larger gap's. O(n^2 * n k) |
| `power_memo.kara` | a memoized search left to right over the sorted values, the state the last value taken, how many are still to take and the smallest gap so far, each state's sum of powers in a `Map` keyed by the three. O(n k D * n), D the distinct gaps |
| `power_states.kara` | forward states: for each last value and length, a `SortedMap` from the smallest gap so far to how many subsequences have it; each value extends every shorter subsequence ending before it. O(n^2 k D) |
| `power_count.kara` | the ★ arm's thresholds again, written with iterators and no prefix sums: the gaps collected into a `SortedSet` by a `flat_map`, each threshold's count built a length at a time as a `filter`/`map`/`sum` over the values far enough below. O(n^2 * k n^2) |
| `power_solution.kara` | a Rust solution as LeetCode's Rust users write it: `dp[i][len]` a `HashMap` from the smallest gap so far to a count, each pair extending every length's map through a collected copy of its entries and `entry(..).or_insert(0)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 30 values
from -10^8 to 10^8, for k = 2, 5 and 10; then 2000 random arrays of 2
to 10 values from -50 to 50, each with k from 2 to its length, the sums
of powers summed and a checksum. `power.py` mirrors the ★ arm, and its
output is byte-identical.

```
4 0 10
487957757 390721708 600656204
2000 random arrays: power sum 528287, checksum 990794190
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence of length k taken as a bit mask, its
power the minimum absolute difference over every pair of its values,
unsorted, and the powers summed. It draws 2000 random arrays of 2 to 10
values from -20 to 20 (so equal values are common), each with k from 2
to its length, all before any arm answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | every value moved up by 1000: the same sum |
| P3 | the array reversed: the same sum |
| P4 | every value tripled: three times the sum |
| P5 | k = n: the smallest gap over the whole array |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, power sum 211244: checksum
326664651, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `combinations`
for the subsequences and again for their pairs, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: neighbours required more than d apart | P1 1849, P5 1320, P6 1849 |
| M2 | ★: the largest gap counted against 1, not 0 | P1 1994, P5 1994, P6 1994 |
| M3 | memo: a state with gap 0 standing in for any | P1 264, P6 264 |
| M4 | memo: the last place never taken next | P1 1849, P5 1320, P6 1849 |
| M5 | states: only the newest gap kept, not the smallest | P1 1217, P5 1279, P6 1217 |
| M6 | states: the smallest value never a predecessor | P1 1849, P5 1320, P6 1849 |
| M7 | count: neighbours required more than d apart | P1 1849, P5 1320, P6 1849 |
| M8 | count: the next smaller gap's count taken off | P1 1788, P5 1788, P6 1788 |
| M9 | solution: the full length never built | P1 1849, P5 1320, P6 1849 |
| M10 | solution: a count overwritten, not added | P1 987, P6 987 |

## Benchmarks

The bench runs the ★ arm at the statement's size. It builds 30 arrays
of 50 values from -10^8 to 10^8, all first, then answers array c with k
= 2 + c, in all five languages, every answer folded into the checksum.
Every implementation prints `30 arrays of 50 values: checksum
83863844`.

BENCHTAB

## Verification

All five arms print the same output as `power.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★, memo and states arms and the differential checked clean as
written. The count arm's `flat_map` closure returned a `map` closure
that read the sorted `Vec`, and a returned closure captures by move, so
`karac check` refused it with E0235 (and E0500 at the next use of the
`Vec`); `karac fix` applied the borrow the diagnostic names, `let
sorted_ref = ref sorted;` before the statement, read inside the
closures.

LeetCode's Rust template took 32 `karac fix` edits in one run, the glue
included: `use std::collections::HashMap;` was deleted and `HashMap`
became `Map`; `vec![vec![HashMap::new(); k + 1]; n]` became
`Vec.filled(n, Vec.filled(k + 1, Map.new()))`; `Vec<..>` became
`Vec[..]`; `i64::MAX` became `i64.MAX`; the patterns' `&` were dropped;
`let k = k as usize` became `as i64` and the `0i64` suffix was dropped;
the parameter became `own Vec[i32]`, the body moving it into `let mut
nums = nums`; `struct Solution {}` was added; and in the glue `&Vec<i64>` became
`ref Vec[i64]`, `Solution::` became `Solution.` and the `as i64` on the
`i32` answer was dropped.
