# 3180. Maximum Total Reward Using Operations I

You are given an integer array `rewardValues` of length `n`,
representing the values of rewards. Initially, your total reward `x` is
0, and all indices are unmarked. You are allowed to perform the
following operation any number of times: choose an unmarked index `i`
from the range `[0, n - 1]`; if `rewardValues[i]` is greater than your
current total reward `x`, then add `rewardValues[i]` to `x` and mark
the index `i`. Return an integer denoting the maximum total reward you
can collect by performing the operations optimally.

```
rewardValues = [1, 1, 3, 3]     ->  4
rewardValues = [1, 6, 4, 3, 2]  ->  11
```

**Constraints:** `1 <= rewardValues.length <= 2000`,
`1 <= rewardValues[i] <= 2000`.

## Approaches

A value can be taken only while the total is below it, so the taken
values rise, no value is taken twice, and every total stays below twice
the largest value: the question is which totals are reachable.

| file | mechanism |
|---|---|
| `reward.kara` ★ | the values sorted, a `Vec[bool]` of reachable totals below twice the largest, each value `v` added to every reachable total below `v`; the best reachable total wins. O(n log n + n max) |
| `reward_bits.kara` | the ★'s table packed 64 to a `u64` word, the totals below `v` copied up by `v` a word at a time, each source word split across the two words it lands in. O(n log n + n max / 64) |
| `reward_sums.kara` | the reachable totals in a `SortedSet`; for each distinct value in order, the totals below it are read off the front and added back raised by it; the answer is the last element. O(n log n + n max log max) |
| `reward_upward.kara` | from a total `x`, the best final total is `x` or the best from `x + v` for any value `v` above `x`, computed for every `x` from the top down. O(n log n + max * distinct) |
| `reward_solution.kara` | a Rust solution as LeetCode's Rust users write it: the ★'s table as `f`, each `j` from `2 v - 1` down to `v` set from `f[j - v]`, then `rev().find`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[5]`; `[7, 7, 7, 7]`, equal values, only one of which can be
taken; powers of two from 1 to 32, all of which can); three arrays of
2000 values, the constraints' longest, of 1 to 2000, 1 to 100 and 1900
to 2000; then 3000 random arrays of 1 to 12 values of 1 to 30, folded
into a checksum. `reward.py` mirrors the ★ arm, and its output is
byte-identical.

```
[4, 11, 5, 7, 63]
[3997, 199, 3999]
3000 random arrays: reward sum 138417, checksum 987715531
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every order of operations is searched depth first, each
step marking any unmarked index whose value is greater than the total
so far, and the best total met anywhere wins. It draws 2000 random
arrays of 1 to 8 values of 1 to 80, all before any arm answers; values
up to 80 put totals past 64, so the bits arm carries across words.

| | property |
|---|---|
| P1 | the total is the literal reading's |
| P2 | the array reversed: the same total |
| P3 | every value written twice: the same total |
| P4 | every value doubled: twice the total |
| P5 | at least the largest value, and below twice it |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, reward sum 223890: checksum
92526792, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same depth-first
search, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

The first draw used values of 1 to 20, whose totals stay below 40, all
in the bits arm's first word, so its carry into the next word went
untested; the values were widened to 1 to 80 before the mutants ran.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the total just below v never extended | P1 477, P4 477, P5 2, P6 477 |
| M2 | ★: the smallest reachable total returned | P1 2000, P5 2000, P6 2000 |
| M3 | bits: the top total below v masked off | P1 470, P4 470, P5 2, P6 470 |
| M4 | bits: no carry into the next word | P1 1010, P4 472, P6 1010 |
| M5 | sums: a total equal to the value extended | P1 260, P5 252, P6 260 |
| M6 | sums: the smallest total returned | P1 2000, P5 2000, P6 2000 |
| M7 | upward: a value equal to the total taken | P1 646, P6 646 |
| M8 | upward: the total 0 never searched | P1 2000, P5 2000, P6 2000 |
| M9 | solution: a value never added to the total 0 | P1 2000, P5 2000, P6 2000 |
| M10 | solution: the smallest reachable total returned | P1 2000, P5 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 64 arrays of 2000 values of 1 to 2000, the
constraints' largest, all drawn before any is answered, in all five
languages. Every implementation prints `64 arrays of 2000 values: reward
sum 255842, checksum 772807023`.

BENCHTAB

## Verification

All five arms print the same output as `reward.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 17 fixes; a second run found nothing left. `struct
Solution {}` was added; the parameter `mut reward_values: Vec<i32>`
became `reward_values: own Vec[i32]` with a `let mut reward_values =
reward_values;` rebinding it; the two `as usize` casts became `as i64`;
`vec![false; m * 2]` became `Vec.filled(m * 2, false)`; `for &v` and
`|&j|` lost their `&`; and in the glue `Vec<..>` became `Vec[..]`,
`|&x|` lost its `&`, `Solution::` became `Solution.` and the `as i64`
on the result was dropped. The `as i32` casts were kept as written.

The glue was first written with a plain `values: Vec<i64>` parameter.
`karac fix` made it `Vec[i64]`, a borrow in Kāra, and then dropped the
harness's `values.clone()` at the call as a redundant clone, which would
have made this arm's harness differ from the others'; the glue was
rewritten as `values: own Vec[i64]`, as in the other arms.
