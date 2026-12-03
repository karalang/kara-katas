# 3196. Maximize Total Cost of Alternating Subarrays

You are given an integer array `nums` with length `n`. The **cost** of
a subarray `nums[l..r]`, where `0 <= l <= r < n`, is defined as:

`cost(l, r) = nums[l] - nums[l + 1] + ... + nums[r] * (-1)^(r - l)`

Your task is to **split** `nums` into subarrays such that the **total**
cost of the subarrays is **maximized**, ensuring each element belongs
to **exactly one** subarray. Formally, if `nums` is split into `k`
subarrays, where `k > 1`, at indices `i1, i2, ..., ik - 1`, where
`0 <= i1 < i2 < ... < ik - 1 < n - 1`, then the total cost will be:

`cost(0, i1) + cost(i1 + 1, i2) + ... + cost(ik - 1 + 1, n - 1)`

Return an integer denoting the *maximum total cost* of the subarrays
after splitting the array optimally. **Note:** if `nums` is not split
into subarrays, i.e. `k = 1`, the total cost is simply `cost(0, n - 1)`.

```
nums = [1, -2, 3, 4]   ->  10
nums = [1, -1, 1, -1]  ->  4
nums = [0]             ->  0
nums = [1, -1]         ->  2
```

**Constraints:** `1 <= nums.length <= 10^5`, `-10^9 <= nums[i] <=
10^9`.

## Approaches

Every subarray starts with a +, so in any split the first value is
added, and a value can be subtracted only when the value before it is
added. The arms differ in how they search those sign patterns.

| file | mechanism |
|---|---|
| `cost.kara` ★ | two running bests, the last value added and the last value subtracted, carried across the array once; a value is added after either, and subtracted only after one added. O(n) |
| `cost_pairs.kara` | a subarray of three or more cuts into pieces of one and two at no change in cost, so `best[i]` over the first `i` values takes the last value alone or the last two as `a - b`, in a `Vec.filled` table. O(n) |
| `cost_flips.kara` | the plain sum plus the best gain from flipping values, never the first and never two side by side, each negative value gaining twice its size: a house-robber walk over the gains. O(n) |
| `cost_fold.kara` | the ★ arm's two states as a tuple carried by `fold`, the subtracted state an `Option` with `None` for "nothing subtracted yet", read with `match`. O(n) |
| `cost_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let (mut f, mut g) = (nums[0] as i64, i64::MIN)` and the tuple assignment `(f, g) = (f.max(g) + x, f - x)` per value; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's four examples and two
more (a lone negative, and three equal negatives); three arrays of
100000 values, the constraints' longest (all 10^9, all -10^9, and drawn
from the constraints' whole range); then 3000 random arrays of 1 to 40
values, half of -10^9 to 10^9 and half of -9 to 9, folded into a
checksum. `cost.py` mirrors the ★ arm, and its output is
byte-identical.

```
[10, 4, 0, 2, -5, -1]
[100000000000000, 0, 10072531158937]
3000 random arrays: cost sum 2470561956244, checksum 722313916
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to split the array, a cut or none between
each two neighbours, each subarray's cost summed with its signs
alternating from +, and the greatest total is the answer. It draws 2000
random arrays of 1 to 10 values, half of -9 to 9 and half of -3 * 10^8
to 3 * 10^8, so that tripled they stay inside the constraints, all
before any arm answers.

| | property |
|---|---|
| P1 | the cost is the literal reading's |
| P2 | a 0 appended: the same cost |
| P3 | every value tripled: the cost tripled |
| P4 | cut in two at a random point: at least the two halves' costs summed |
| P5 | at least the plain sum, at most the first value plus the sum of the others' sizes, and the plain sum exactly when no value past the first is negative |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, cost sum 427745485281: checksum
57441248, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, every split tried,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a value subtracted after one subtracted | P1 976, P6 976 |
| M2 | ★: the first value subtracted | P1 825, P4 358, P5 588, P6 825 |
| M3 | pairs: a pair costed as the second less the first | P1 1175, P2 885, P5 367, P6 1175 |
| M4 | pairs: the last value left out | P1 1946, P2 1946, P4 329, P5 416, P6 1946 |
| M5 | flips: the first value flipped too | P1 825, P4 358, P5 588, P6 825 |
| M6 | flips: neighbours flipped together | P1 976, P6 976 |
| M7 | fold: the last value subtracted never counted | P1 776, P2 776, P6 776 |
| M8 | fold: a value subtracted after one subtracted | P1 976, P6 976 |
| M9 | solution: the subtracted value added | P1 1618, P6 1618 |
| M10 | solution: the last value subtracted never counted | P1 776, P2 776, P6 776 |

## Benchmarks

The bench runs the ★ arm on 20 arrays of 100000 values of -10^9 to
10^9, the constraints' longest, all drawn before any is answered, each
answered 25 rounds over, in all five languages. Every implementation
prints `20 arrays of 100000 values, 25 rounds: cost sum
5026517236726600, checksum 656155752`.

BENCHTAB

## Verification

All five arms print the same output as `cost.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written, the fold arm's tuple
pattern `|(added, subtracted), x|` in the closure included.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 16 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; `let (mut f,
mut g)` became `let mut (f, g)`; `i64::MIN` became `i64.MIN`; `for &x`
lost its `&`; and the tuple assignment `(f, g) = (f.max(g) + x, f - x)`
was refused (`E_ASSIGN_TARGET_NOT_PLACE`: a parenthesized tuple is a
value, not a place) and rewritten to Kāra's parallel assignment `f, g =
f.max(g) + x, f - x`. In the glue `&Vec<i64>` became `ref Vec[i64]`,
`|&x|` lost its `&` and `Solution::` became `Solution.`. The `as i64`
and `as i32` casts were kept as written.
