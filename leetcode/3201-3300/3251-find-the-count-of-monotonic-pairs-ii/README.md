# 3251. Find the Count of Monotonic Pairs II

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

**Constraints:** `1 <= n == nums.length <= 2000`, `1 <= nums[i] <=
1000`.

This is kata 3250 with values up to 1000 in place of 50, which rules
out the O(n m^2) arms there; the arms here are O(n m) or close to the
closed form.

## Approaches

Fix `arr1` and `arr2` follows, so the count is of `arr1`s. Going from
`i - 1` to `i`, `arr1` may not fall and `arr2` may not rise, which
together say `arr1[i - 1] <= arr1[i] - rise`, with `rise` the larger of
`nums[i] - nums[i - 1]` and 0.

| file | mechanism |
|---|---|
| `pairs.kara` ★ | one row of counts by the value of `arr1[i]`, updated in place: turned into its running sums, then each entry takes the sum `rise` places back, walking down so that every sum read is still unwritten. O(n m) for `m` the largest value, no second row |
| `pairs_rows.kara` | two rows, a fresh prefix-sum row built from the last one at each index, as kata 3250's ★ arm. O(n m) |
| `pairs_formula.kara` | the closed form: each rise must be taken by `arr1`, and the slack `s`, the last value less all the rises, spreads over the `n + 1` gaps around `arr1`'s steps, `C(s + n, n)` ways or none when `s < 0`; the binomial from tables of factorials and inverse factorials mod p. O(n + m + log p) |
| `pairs_pascal.kara` | the same closed form with no division: one row of Pascal's triangle, cut at column `n`, built up to row `s + n` by additions mod p, in place from the right. O((s + n) n) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: `dp` and a fresh `ndp` per index filled from a running `acc`, `usize` indexes, and `dp.iter().sum::<i64>()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and two more
(one value, and values that rise too fast for any pair), one line each;
2000 values, the constraints' most (all 1000, random from 1 to 1000,
rising by one every 2 steps, and falling by one every 3), on one line;
then 3000 random arrays of 1 to 30 values from 1 to 1000, each value
the last moved by up to 50 either way, folded into a checksum.
`pairs.py` mirrors the ★ arm, and its output is byte-identical. The
all-1000, stairs and falling counts, 459897557, 2001 and 373298869, are
`C(3000, 2000)`, `C(2001, 2000)` and `C(2334, 2000)` mod `10^9 + 7`,
which Python's `math.comb` gives too.

```
4
126
1001
0
459897557 0 2001 373298869
3000 random arrays: ways sum 782019411, checksum 832283294
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every `arr1` with `0 <= arr1[i] <= nums[i]` is tried,
element by element, and kept when `arr1` never falls and `arr2 = nums
- arr1` never rises. It draws 2000 random arrays of 1 to 6 values from
1 to 8, all before any arm answers; the literal reading cannot reach
the large values, which the harness's big cases and the closed-form
arms cover.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the count lies in `0 .. 10^9 + 6` |
| P3 | `nums` reversed: the same count, `arr1` and `arr2` trading places |
| P4 | the last value raised by one: no fewer pairs |
| P5 | every value written twice in a row: no fewer pairs |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, count sum 24403: checksum
859641248, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, by
`itertools.product` over every `arr1`, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the in-place shift walking up, over sums it has written | P1 871, P3 532, P4 68, P6 871 |
| M2 | ★: the running sums started one place late | P1 1026, P3 422, P6 1026 |
| M3 | rows: the rise ignored | P1 932, P3 1095, P6 932 |
| M4 | rows: arr1 not allowed to take exactly the rise | P1 1163, P6 1163 |
| M5 | formula: the slack's inverse factorial one place high | P1 1369, P4 166, P5 119, P6 1369 |
| M6 | formula: the inverse factorials walked down by the wrong factor | P1 1506, P4 313, P5 781, P6 1506 |
| M7 | pascal: each row built from the left, over entries it has written | P1 1163, P6 1163 |
| M8 | pascal: one row short | P1 1506, P6 1506 |
| M9 | solution: arr1 not allowed to take exactly the rise | P1 1163, P5 49, P6 1163 |
| M10 | solution: no running sum, one entry taken | P1 1026, P6 1026 |

## Benchmarks

The bench runs the ★ arm on 16 arrays of 2000 values from 1 to 1000,
the constraints' most, each starting at 1000 and falling by one at
random about every 3 steps, never below 1, so that no count is 0; all
drawn before any is counted, in all five languages. Every
implementation prints `16 arrays of 2000 values: ways sum 353726863,
checksum 674779696`.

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

All four arms of my own checked clean as written: the in-place shift
`for j in (0..=m).rev()` reading `dp[j - rise]`, the two-row arm carried
over from kata 3250, a factorial table and its inverses walked down with
`for k in (1..=top).rev()`, `let rises: i64 = (1..n).map(..).sum()`, and
`n.min(r)` as a range bound. The differential is kata 3250's with the
arms swapped, including the `flat_map(|v| [v, v].to_vec().into_iter())`
that `karac fix` wrote there.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 19 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; every `as usize` became `as
i64`; `vec![0i64; m + 1]` became `Vec.filled(m + 1, 0)` and `let mut acc
= 0i64` became `let mut acc = 0`, `i64` being Kāra's default;
`dp.iter().sum::<i64>()` lost its turbofish, `dp.iter().sum()`; and in
the glue `&Vec<i64>` became `ref Vec[i64]`, `|&v|` lost its `&`,
`Solution::` became `Solution.` and the `as i64` was dropped. The `const
MOD` inside the function body, `dp = ndp` and `(nums[i] - nums[i -
1]).max(0)` passed as written.
