# 3250. Find the Count of Monotonic Pairs I

You are given an array of **positive** integers `nums` of length `n`.
We call a pair of **non-negative** integer arrays `(arr1, arr2)`
**monotonic** if: the lengths of both arrays are `n`; `arr1` is
monotonically **non-decreasing**, in other words, `arr1[0] <= arr1[1]
<= ... <= arr1[n - 1]`; `arr2` is monotonically **non-increasing**, in
other words, `arr2[0] >= arr2[1] >= ... >= arr2[n - 1]`; `arr1[i] +
arr2[i] == nums[i]` for all `0 <= i <= n - 1`. Return the count of
**monotonic** pairs. Since the answer may be very large, return it
**modulo** `10^9 + 7`.

```
nums = [2, 3, 2]     ->  4
nums = [5, 5, 5, 5]  ->  126
```

**Constraints:** `1 <= n == nums.length <= 2000`, `1 <= nums[i] <= 50`.

## Approaches

Fix `arr1` and `arr2` follows, so the count is of `arr1`s. Going from
`i - 1` to `i`, `arr1` may not fall, `arr1[i - 1] <= arr1[i]`, and
`arr2` may not rise, `arr1[i - 1] <= arr1[i] - (nums[i] - nums[i -
1])`; with `rise` the larger of `nums[i] - nums[i - 1]` and 0, both say
`arr1[i - 1] <= arr1[i] - rise`.

| file | mechanism |
|---|---|
| `pairs.kara` ★ | one row of counts by the value of `arr1[i]`, each new entry a prefix sum of the last row up to `j - rise`, read from a running total. O(n m) for `m` the largest value |
| `pairs_naive.kara` | the full `n` by `m + 1` table, each entry summing the allowed entries of the row before it one by one. O(n m^2) |
| `pairs_formula.kara` | a closed form: each rise must be taken by `arr1`, and what is left of the last value after all the rises, `s`, spreads freely over the `n + 1` gaps around `arr1`'s steps, `C(s + n, n)` ways or none when `s < 0`; the binomial mod p by a Fermat inverse. O(n + log p) |
| `pairs_memo.kara` | top down: the ways to finish from index `i` with `arr1[i] = j`, recursing on each allowed next value and memoised in a table; recursion as deep as `nums`. O(n m^2) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: the full table `f` with a running-sum row `g` and the bound `j.min(j + nums[i - 1] - nums[i])` in `i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and two more
(one value, and values that rise too fast for any pair), one line each;
2000 values, the constraints' most (all 50, random from 1 to 50, rising
by one every 41 steps, and falling by one every 41 steps), on one line;
then 3000 random arrays of 1 to 30 values from 1 to 50, each value the
last moved by up to 5 either way, folded into a checksum. `pairs.py`
mirrors the ★ arm, and its output is byte-identical. The all-50 count,
210880704, is `C(2050, 2000)` mod `10^9 + 7`, which Python's
`math.comb` gives too.

```
4
126
51
0
210880704 0 2001 2003001
3000 random arrays: ways sum 991729306, checksum 520527375
```

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every `arr1` with `0 <= arr1[i] <= nums[i]` is tried, element
by element, and kept when `arr1` never falls and `arr2 = nums - arr1`
never rises. It draws 2000 random arrays of 1 to 6 values from 1 to 8,
all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the count lies in `0 .. 10^9 + 6` |
| P3 | `nums` reversed: the same count, `arr1` and `arr2` trading places |
| P4 | the last value raised by one: no fewer pairs |
| P5 | every value written twice in a row: no fewer pairs |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, count sum 25785: checksum
721347861, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, by
`itertools.product` over every `arr1`, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last value the bound allows left out of the sum | P1 1110, P5 542, P6 1110 |
| M2 | ★: a fall taken for a rise | P1 787, P3 679, P6 787 |
| M3 | naive: arr2 allowed to rise | P1 1352, P3 1496, P6 1352 |
| M4 | naive: arr1 not allowed to start at 0 | P1 1465, P6 1465 |
| M5 | formula: the slack counted one too many | P1 1465, P6 1465 |
| M6 | formula: the wrong power for the inverse | P1 1110, P4 148, P5 547, P6 1110 |
| M7 | memo: arr2 allowed to rise | P1 1352, P3 1496, P6 1352 |
| M8 | memo: arr1 made to rise at every step | P1 1110, P5 542, P6 1110 |
| M9 | solution: arr1 = 0 dropped from each running sum | P1 1110, P5 45, P6 1110 |
| M10 | solution: arr2 allowed to rise | P1 1352, P3 1496, P6 1352 |

Some obvious mutants were left out because they change no answer:
dropping the memo arm's store, or reading a memoised 0 as missing,
only repeats work, and letting the formula arm go on when the slack is
exactly -1 multiplies in a factor of 0. They were judged so by that
reasoning and not run.

## Benchmarks

The bench runs the ★ arm on 300 arrays of 2000 values from 1 to 50,
the constraints' most, each starting at 50 and falling by one at random
about every 50 steps, never below 1, so that no count is 0; all drawn
before any is counted, in all five languages. Every language allocates
the prefix row afresh for each index, as the Kāra arm does. Every
implementation prints `300 arrays of 2000 values: ways sum 216089211,
checksum 157083043`.

BENCHTAB

## Verification

All five arms print the same output as `pairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three of the four arms of my own checked clean as written: a module
`const MOD: i64`, `*nums.iter().max().unwrap()`, `(0..=m).map(|j| if ..
{ 1 } else { 0 }).collect()`, `dp.iter().fold(0, ..)`, `Vec.filled(n,
Vec.filled(m + 1, 0))`, `j.max(..)`, and a recursive memo taking `mut
ref Vec[Vec[i64]]`. The formula arm was not: I wrote Rust's
`nums.windows(2).map(..).sum()`, which `karac check` refused with E0236,
since Kāra's `windows` returns a `Vec` of slices and an adaptor needs an
iterator; the message names `.into_iter()`, and `karac fix` inserted it,
`nums.windows(2).into_iter().map(..)`, which the library walks lazily.
In the differential, `nums.iter().flat_map(|v| [v, v].to_vec())` was
refused with E0200, `flat_map` wanting a closure that returns an
`Iterator` where Rust takes any `IntoIterator`; `karac fix` added the
`.into_iter()` there too.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 19 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; the `as usize` casts became `as
i64`, and the two used only as indexes, `f[i][j as usize] = g[k as
usize]`, were dropped; `vec![vec![0i64; m + 1]; n]` and `vec![0i64; m +
1]` became `Vec.filled`s, losing the `i64` suffix that is Kāra's
default; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|` lost
its `&`, `Solution::` became `Solution.` and the `as i64` was dropped.
The `const MOD: i64 = 1_000_000_007;` inside the function body,
`j.min(j + nums[i - 1] - nums[i])` in `i32`, and the final `.fold(..) as
i32` passed as written.
