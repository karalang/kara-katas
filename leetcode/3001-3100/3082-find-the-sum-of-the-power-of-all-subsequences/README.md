# 3082. Find the Sum of the Power of All Subsequences

You are given an integer array `nums` of length `n` and a **positive**
integer `k`.

The **power** of an array of integers is defined as the number of
subsequences with their sum **equal** to `k`.

Return *the **sum** of **power** of all subsequences of* `nums`*.*

Since the answer may be very large, return it **modulo** `10^9 + 7`.

```
nums = [1, 2, 3], k = 3  ->  6
nums = [2, 3, 3], k = 5  ->  4
nums = [1, 2, 3], k = 7  ->  0
```

**Constraints:** `1 <= n <= 100`; `1 <= nums[i] <= 10^4`; `1 <= k <=
100`.

## Approaches

The answer counts pairs (an outer subsequence, an inner subsequence of
it summing to k). Each value is out of both, in the outer one only, or
in both; the first two leave the inner sum alone, so a value not in the
inner subsequence counts twice.

| file | mechanism |
|---|---|
| `power.kara` ★ | `ways[s]` over the inner sums, one pass per value with s walked downward: `ways[s] = 2 ways[s] + ways[s - x]`. O(nk) time, O(k) space |
| `power_table.kara` | the same recurrence as a full table `ways[i][s]`, every row kept. O(nk) time and space |
| `power_memo.kara` | top down: `count(i, left)` over the values from i on, memoized in a `Map[(i64, i64), i64]`, a value skipped counting twice and taken once |
| `power_sizes.kara` | by size: `sets[c][s]` the subsequences of c values summing to s, each of c values summing to k lying inside 2^(n - c) outer ones. O(n^2 k) |
| `power_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `const MOD` in the function, `vec![0i64; k + 1]` and `for &x in &nums`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

All arms work modulo 10^9 + 7.

Every arm prints the same 3 lines: LeetCode's three examples; 100 ones
with k = 50, and 100 random values up to 60 with k = 100; then 3000
random cases of 1 to 20 values from 1 up to 3, 10 or 100, and k from 1
to 100. `power.py` mirrors the ★ arm, and its output is byte-identical.

```
6 4 0
981958233 755260174
3000 random cases: power sum 6119242587, checksum 928550275
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence as a bit mask, its power counted
over every submask whose values sum to k, and the powers added. It
draws 2000 random cases of 1 to 7 values from 1 up to 3, 6 or 20, and k
from 1 to 20, all before any arm answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | the values in reverse order: the same sum |
| P3 | every value and k doubled: the same sum |
| P4 | a value of k + 1 appended: the sum doubled |
| P5 | a value of k appended: twice the sum plus 2^n |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, power sum 31588: checksum
160391635, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same cases, by
`itertools.combinations` of combinations, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the sums walked upward, so a value counts twice in one inner subsequence | P1 1478, P5 2000, P6 1478 |
| M2 | ★: the outer subsequences not counted | P1 702, P4 778, P5 2000, P6 702 |
| M3 | table: a value left out counted once | P1 702, P4 778, P5 2000, P6 702 |
| M4 | table: a value equal to the sum never taken | P1 778, P5 2000, P6 778 |
| M5 | memo: a value left out counted once and one taken twice | P1 685, P4 778, P5 1714, P6 685 |
| M6 | memo: a result stored under the next sum | P1 358, P2 367, P3 358, P4 205, P5 205, P6 358 |
| M7 | sizes: every set counted in twice as many outer ones | P1 778, P5 2000, P6 778 |
| M8 | sizes: the sizes walked upward, so a value counts twice in one set | P1 850, P4 593, P5 593, P6 850 |
| M9 | solution: the outer subsequences not counted | P1 702, P4 778, P5 2000, P6 702 |
| M10 | solution: a value equal to the sum never taken | P1 778, P5 2000, P6 778 |

## Benchmarks

The bench builds 500 arrays of 100 values up to 60, all first, then
answers each ten times with k = 100 by the ★ arm in all five languages,
every answer folded into the checksum. Every implementation prints
`500 arrays of 100 values up to 60 with k = 100, 10 rounds: checksum
61703998`.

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

The four arms of my own checked clean as written: `(0..=k).rev()` and
`(*x..=k).rev()` (empty when x > k), nested `Vec.filled` tables, and a
`Map` keyed by a tuple with `if let Some(known) = memo.get((i, left))`.

LeetCode's Rust template took 15 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `let k = k as usize` and `let
x = x as usize` became `as i64`; `vec![0i64; k + 1]` became
`Vec.filled(k + 1, 0)`, the suffix dropped as `i64` is the default;
`for &x in &nums` became `for x in ref nums`; `Vec<i32>` became
`Vec[i32]`, `&Vec<i64>` became `ref Vec[i64]`, `|&x|` became `|x|`,
`Solution::` became `Solution.` and the glue's `as i64` was dropped.
`const MOD: i64 = 1_000_000_007;` inside the function and `f[k] as i32`
were kept as written.
