# 3351. Sum of Good Subsequences

You are given an integer array `nums`. A subsequence is good if any two
consecutive elements in it differ by exactly 1; a subsequence of one
element is good. Return the sum of the elements of every good
subsequence, modulo `10^9 + 7`.

```
nums = [1,2,1]  ->  14   (1, 2, 1, [1,2], [2,1], [1,2,1])
nums = [3,4,5]  ->  40   (3, 4, 5, [3,4], [4,5], [3,4,5])
```

**Constraints:** `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | one pass with two tables over the values, a value `v` at index `v + 1` so that `v - 1` has a place even at 0: how many good subsequences end in each value, and the sum of their elements; a value `x` adds `c = count[x - 1] + count[x + 1] + 1` of them, whose elements sum to `total[x - 1] + total[x + 1] + x * c`. O(n + max) |
| `good_map.kara` | the same pass over a `Map` from a value to the pair (count, sum), read with `get(..).cloned().unwrap_or((0, 0))` and written through `entry(x).or_insert(..)`, folded over `values()`. O(n) expected |
| `good_through.kara` | by what passes through each element: a pass to the right counts the good subsequences ending at each index, the same pass over the array reversed those starting there, and `nums[i]` is counted the product of the two. O(n + max) |
| `good_sorted.kara` | a `#[derive(Clone, Copy)] struct Ends { count, total }` per value in a `SortedMap`, its fields changed through the reference `entry(..).or_insert(..)` gives. O(n log n) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![0i64; mx + 2]` tables over `usize` values, the value below tried only `if x > 0`, and the answer `(sum.iter().sum::<i64>() % MOD) as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (one value, a 0 beside a 1, two equal values, and a run up and
down), on one line; then arrays of 10^5 values, the constraints' most
(1 and 2 by turns, a walk up and down by 1, values up to 10^5 at
random, and 10^5 throughout); then 2000 random arrays of 1 to 60 values
from 0 to a top of 0 to 20, folded into a sum and a checksum.
`good.py` mirrors the ★ arm, and its output is byte-identical.

```
[14, 40, 7, 2, 10, 83]
[434771702, 860686616, 437717912, 999999937]
2000 random arrays: sum 49924293097, checksum 933955035
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence, chosen by a mask over the indices,
kept when each two neighbours in it differ by exactly 1, its elements
added in. It draws 2000 random arrays of 1 to 10 values from 0 to a top
of 0 to 15, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the sum of the values, each a good subsequence alone |
| P3 | the array reversed: the same answer |
| P4 | every value raised by 1, and by 2: the three answers step evenly, each step the total length of the good subsequences |
| P5 | a 1000 put at the end: 1000 more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 146333: checksum 141030816, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, the same masks, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a value not starting a subsequence of its own | P1 1840, P2 1840, P4 2000, P5 2000, P6 1840 |
| M2 | ★: the value added once, not once per subsequence | P1 1335, P3 1164, P6 1335 |
| M3 | map: the value above read as the value below | P1 1368, P3 1279, P6 1368 |
| M4 | map: an entry's sum overwritten, not added to | P1 1195, P2 221, P3 797, P6 1195 |
| M5 | through: a subsequence ending here not counted alone | P1 1840, P2 1840, P4 2000, P5 2000, P6 1840 |
| M6 | through: the starting counts left in reverse order | P1 1297, P3 1287, P5 1351, P6 1297 |
| M7 | sorted: the value below not read | P1 1173, P3 1281, P6 1173 |
| M8 | sorted: a count not carried into later ones | P1 719, P3 461, P6 719 |
| M9 | solution: the value below never extended | P1 1173, P3 1281, P6 1173 |
| M10 | solution: the subsequences above not given the new value | P1 945, P3 1106, P6 945 |

## Benchmarks

The bench runs the ★ arm on 60 arrays of 10^5 values, the constraints'
most, all drawn before any is answered: walks that step up or down by 1
and stay in 0 to 10^5, from a start drawn up to 10^5, in all five
languages. Every implementation prints `60 arrays of 100000 values: sum
28919771510, checksum 139036450`. C sizes its two tables with `calloc`
and Go with `make`, as the ★ arm does with `Vec.filled`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `nums.iter().max()
.unwrap()` sizing a `Vec.filled`, a `fold` over `total.iter()`, a `Map`
of tuples read with `get(..).cloned().unwrap_or((0, 0))` and changed
through `*entry = (..)` after `entry(x).or_insert(..)`, a closure
pattern `|sum, (_, s)|` over `values()`, `right.reverse()` on a
collected `iter().rev()`, and a `Copy` struct's fields set through the
reference `or_insert` returns in a `SortedMap`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 22 fixes; a second run found nothing left. `struct Solution {}`
was added; `vec![0i64; mx + 2]` became `Vec.filled(mx + 2, 0)`, the
`1i64` suffix dropped; `as usize` became `as i64` and `x as i64` was
dropped; `for &x in &nums` became `for x in ref nums`; `sum.iter()
.sum::<i64>()` lost its turbofish; and in the glue `&Vec<i64>` became
`ref Vec[i64]`, `|&x|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` was dropped.
