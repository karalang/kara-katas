# 3366. Minimum Array Sum

You are given an integer array `nums` and integers `k`, `op1` and
`op2`. Operation 1 halves a value, rounding up; it may be used at most
`op1` times, at most once on each value. Operation 2 takes `k` off a
value that is at least `k`; it may be used at most `op2` times, at most
once on each value. Both may be used on the same value. Return the
least possible sum of `nums`.

```
nums = [2,8,3,19,3], k = 3, op1 = 1, op2 = 1  ->  23
nums = [2,4,3],      k = 3, op1 = 2, op2 = 1  ->  3
```

**Constraints:** `1 <= nums.length <= 100`, `0 <= nums[i] <= 10^5`,
`0 <= k <= 10^5`, `0 <= op1, op2 <= nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `minsum.kara` ★ | a table of the least sum so far for each count of halvings and of subtractions spent, each value taking one of five ways: left alone, halved, less `k`, halved then less `k`, or less `k` then halved, the last three only where the subtraction finds the value at least `k`; a fresh table per value, `i64.MAX` for counts not reached. O(n op1 op2) |
| `minsum_memo.kara` | by recursion with a memo: the least sum of the values from `i` on with `a` halvings and `b` subtractions left, each value trying its five ways, the memo flat in one `Vec` indexed by all three. O(n op1 op2) |
| `minsum_inplace.kara` | one table of `Option[i64]` updated in place, as in a knapsack, the counts walked from the top down so every entry read still holds the sum before this value; each value's four costs returned by a helper as an `Array[Option[i64], 4]` and destructured, and a mutating closure folding each way in. O(n op1 op2) |
| `minsum_states.kara` | only the counts actually reached, kept in a `Map` from (halvings, subtractions) to the least sum there, each value moving every state on by each of its ways that the budget allows; the answer the least of the last map's sums. O(n op1 op2) |
| `minsum_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(op1 as usize, op2 as usize)`, a `vec![vec![inf; o2 + 1]; o1 + 1]` table from `i32::MAX / 2`, the counts walked with `0..=o1`, and the answer `dp.into_iter().flatten().min()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (no operations, `k` of 0, and a value that must be halved before
it is less `k`), on one line; then 100 values up to `10^5`, the
constraints' most (every operation allowed with `k` of `5 * 10^4`, half
of them each with `k` of 1000, and every value `10^5` with `k` of
`10^5`), on one line; then 2000 random arrays of 1 to 12 values up to a
top of 0 to 40, `k` up to 40, `op1` and `op2` each up to the length,
folded into a sum and a checksum. `minsum.py` mirrors the ★ arm, and
its output is byte-identical.

```
[23, 3, 11, 12, 1]
[1265261, 2897019, 0]
2000 random arrays: sum 71362, checksum 145477270
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to treat each value, chosen by the digits of
a number in base 5 (left alone, halved, less `k`, halved then less `k`,
or less `k` then halved), the operations applied in that order, a
subtraction allowed only on a value at least `k`, kept when it spends
no more than `op1` halvings and `op2` subtractions; the least sum. It
draws 2000 random arrays of 1 to 5 values up to a top of 0 to 20, `k`
up to 20, `op1` and `op2` each up to the length, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to the sum of the values |
| P3 | the array reversed: the same answer |
| P4 | `op1` and `op2` each one more, up to the length: an answer no greater |
| P5 | `k` of 0: the same answer as with no subtractions at all |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 18447: checksum 877861728, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, the same ways for each value, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a halving rounded down | P1 927, P6 927 |
| M2 | ★: less k then halved never tried | P1 70, P6 70 |
| M3 | memo: the memo blind to the subtractions left | P1 175, P6 175 |
| M4 | memo: a subtraction allowed below k | P1 1082, P2 914, P6 1082 |
| M5 | inplace: the halvings walked upward, so a value halved twice | P1 1200, P6 1200 |
| M6 | inplace: a value whose half is below k never less k then halved | P1 70, P6 70 |
| M7 | states: the subtractions never held to op2 | P1 375, P6 375 |
| M8 | states: a state kept at the larger sum | P1 773, P6 773 |
| M9 | solution: a halving rounded down | P1 878, P6 878 |
| M10 | solution: a value equal to k never less k | P1 72, P6 72 |

## Benchmarks

The bench runs the ★ arm on 100 values up to `10^5`, the constraints'
most, drawn once; then 50 rounds, the r-th with `k = 1000 + 2000r`,
`op1 = 100 - r % 30` and `op2 = 70 + r % 30`, in all five languages.
Every implementation prints `50 rounds over 100 values: sum 73645942,
checksum 211066202`. Each value builds a fresh table, as the ★ arm does;
Kāra, Rust and Go keep it as rows of vectors, and C as one flat block it
mallocs and frees.

BENCHTAB

## Verification

All five arms print the same output as `minsum.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `Vec.filled(op1 + 1,
Vec.filled(op2 + 1, i64.MAX))`, `best.iter().map(|row|
row.iter().min().unwrap()).min().unwrap()`, a recursive function
writing a flat memo through `mut ref Vec[i64]` with an `if .. else if
.. else` as a value, a `Map[(i64, i64), i64]` walked with `for ((a, b),
sum) in states.iter()`, `let slot = next.entry(to).or_insert(total);`
read and written through `*slot`, and `states.values().min().unwrap()`.
The in-place arm, written with the return type `[Option[i64]; 4]`, drew
E0001, `[T; N]` being Rust's array type, and its last line,
`best.iter().flat_map(|row| row.iter().flatten())`, drew E0200, `flatten`
needing items that are themselves iterators and Kāra's `Option` not
being one; one `karac fix` run reported 3 fixes, writing `Array[Option[i64],
4]` and `.filter_map(|v| v.as_ref())`. Its `let [half, less, both,
alone] = ways(x, k);`, a `match` on `(half >= k, less)`, a closure
`take` that writes the `here` it captured, and `if let (Some(f),
Some(c)) = (from, cost)` passed as written. In the differential, a list
of plans written `[[].to_vec(), ['h'].to_vec(), ..]` drew
E_EMPTY_PREFIX_LITERAL_NEEDS_ANNOTATION with no fix, though its
siblings give the empty list's type; it is written `Vec.new()`, as the
help says. That is noted for review.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 21 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `(op1 as usize, op2 as usize)`
became `as i64`; `i32::MAX` became `i32.MAX`; both `vec![vec![inf; o2 +
1]; o1 + 1]` became `Vec.filled(o1 + 1, Vec.filled(o2 + 1, inf))`; `for
&x in &nums` became `for x in ref nums`; both `&&` became `and`;
`dp.into_iter().flatten()` became `dp.into_iter().flat_map(|v|
v.into_iter())`, a `Vec` not being an `Iterator`; and in the glue
`&Vec<i64>` became `ref`, `|&x|` lost its `&`, `Solution::` became
`Solution.` and the closing `as i64` was dropped. `0..=o1`,
`nd[i][j].min(cur + x)` and `let (o1, o2) = (..)` passed as written.
