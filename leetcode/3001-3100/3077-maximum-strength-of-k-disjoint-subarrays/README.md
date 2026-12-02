# 3077. Maximum Strength of K Disjoint Subarrays

You are given an array of integers `nums` with length `n`, and a
positive **odd** integer `k`.

Select exactly `k` disjoint subarrays `sub1, sub2, ..., subk` from
`nums` such that the last element of `subi` appears before the first
element of `sub{i+1}` for all `1 <= i <= k-1`. The goal is to maximize
their combined strength.

The strength of the selected subarrays is defined as:

`strength = k * sum(sub1) - (k - 1) * sum(sub2) + (k - 2) * sum(sub3) -
... - 2 * sum(sub{k-1}) + sum(subk)`

where `sum(subi)` is the sum of the elements in the `i`th subarray.

Return the **maximum** possible strength that can be obtained from
selecting exactly `k` disjoint subarrays from `nums`.

**Note** that the chosen subarrays **don't** need to cover the entire
array.

```
nums = [1, 2, 3, -1, 2], k = 3        ->  22
nums = [12, -2, -2, -2, -2], k = 5    ->  64
nums = [-1, -2, -3], k = 1            ->  -1
```

**Constraints:** `1 <= n <= 10^4`; `-10^9 <= nums[i] <= 10^9`; `1 <= k
<= n`; `1 <= n * k <= 10^6`; `k` is odd.

## Approaches

The jth subarray's values count (k - j + 1) times, added for odd j and
taken off for even j, so every arm is a dynamic program over (values
so far, subarrays chosen), tracking whether the last chosen subarray
ends at the current value and can still be extended.

| file | mechanism |
|---|---|
| `strength.kara` ★ | one pass over the values, keeping for every j the best with the jth subarray ending at the current value (`open`) and ending anywhere so far (`best`), j walked downward so a new subarray starts after the one before. O(nk) time, O(k) space |
| `strength_table.kara` | the same two quantities as full tables `ends[i][j]` and `upto[i][j]` over every prefix, every row kept. O(nk) time and space |
| `strength_memo.kara` | top down: `from(i, j, open)` the best the values from i on can add with j subarrays still to start, memoized in one flat `Vec[Option[i64]]`. O(nk) time and space |
| `strength_layers.kara` | the subarrays added one layer at a time, each layer a Kadane-style pass that turns the best with j - 1 subarrays ending by each place into the best with j. O(nk) time, O(n) space |
| `strength_solution.kara` | a Rust solution as LeetCode's Rust users write it: `dp[i][j][0 \| 1]` over `vec![vec![[neg; 2]; k + 1]; n + 1]`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm marks a state that cannot be reached with `i64.MIN / 2`, so
that adding a weighted value to it cannot overflow.

Every arm prints the same 3 lines: LeetCode's three examples; 10000
values within 10^9 either way with k = 1, 1000 such with k = 999, and
1000 values of -10^9 with k = 999; then 3000 random cases of 1 to 12
values within 3, 20 or 10^9 either way, and an odd k from 1 to n.
`strength.py` mirrors the ★ arm, and its output is byte-identical.

```
22 64 -1
58843013219 25500313910695 498000000000
3000 random cases: strength sum 4976914074360, checksum 695653963
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to pick k disjoint subarrays in order, each
sum weighted by (k - i + 1) with the statement's alternating signs, and
the largest. It draws 2000 random cases of 1 to 8 values within 3, 20
or 10^9 either way, and an odd k from 1 to n, all before any arm
answers.

| | property |
|---|---|
| P1 | the strength is the literal reading's |
| P2 | every value doubled: the strength doubled |
| P3 | a 0 appended: no smaller strength |
| P4 | k = 1: the largest sum of a subarray |
| P5 | the values given twice over: no smaller strength |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, strength sum 1322461694269:
checksum 775352159, 60000 checks over 5 arms: 0 failures` under every
lane in Verification, and a Python reading over every choice of
subarrays in the same cases gives the same total and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the counts walked upward, so a subarray may start where the one before ends | P1 753, P6 753 |
| M2 | ★: the even subarrays added, not taken off | P1 910, P6 910 |
| M3 | table: a subarray never extended | P1 823, P4 877, P6 823 |
| M4 | table: the first subarray made to start at the first value | P1 614, P4 951, P6 614 |
| M5 | memo: the last subarray ended as soon as it opens | P1 445, P4 877, P6 445 |
| M6 | memo: an open subarray never closed before the end | P1 524, P4 961, P6 524 |
| M7 | layers: each layer's best only where its subarray ends | P1 524, P4 961, P6 524 |
| M8 | layers: a subarray started on the value the one before ends on | P1 753, P6 753 |
| M9 | solution: a subarray never closed | P1 524, P4 961, P6 524 |
| M10 | solution: a subarray never started right after the one before | P1 945, P2 662, P6 945 |

## Benchmarks

The bench builds 10 cases of 10000 values within 10^9 either way, all
first, then answers each twice with k = 99 by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `10 cases of 10000 values with k = 99, 2 rounds: checksum
463980257`.

BENCHTAB

## Verification

All five arms print the same output as `strength.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `(1..=k).rev()`,
`Vec.filled(n + 1, Vec.filled(k + 1, none))` for a table, `open as i64`
for a memo slot, `if let Some(known) = memo[slot]` over a
`Vec[Option[i64]]`, and a recursion more than 10000 calls deep in the memo arm on
the harness's 10000 values, under every lane.

LeetCode's Rust template took 13 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `let k = k as usize` became
`let k = k as i64`, and `(k - j + 1) as i64` lost its cast;
`i64::MIN` became `i64.MIN`; `vec![vec![[neg; 2]; k + 1]; n + 1]`
became `Vec.filled(n + 1, Vec.filled(k + 1, [neg; 2]))`, the inner pair
staying a fixed array; `Vec<i32>` became `Vec[i32]`, `&Vec<i64>` became
`ref Vec[i64]`, `|&x|` became `|x|` and `Solution::` became
`Solution.`.
