# 2932. Maximum Strong Pair XOR I

You are given a **0-indexed** integer array `nums`. A pair of integers
`x` and `y` is called a **strong** pair if it satisfies the condition
`|x - y| <= min(x, y)`.

You need to select two integers from `nums` such that they form a strong
pair and their bitwise XOR is the **maximum** among all strong pairs in
the array.

Return *the **maximum** XOR value out of all possible strong pairs in
the array* `nums`. Note that you can pick the same integer twice to form
a pair.

```
nums = [1, 2, 3, 4, 5]  ->  7   (3 XOR 4)
nums = [10, 100]        ->  0   (only 10 with 10 and 100 with 100)
nums = [5, 6, 25, 30]   ->  7   (25 XOR 30)
```

**Constraints:** `1 <= nums.length <= 50`; `1 <= nums[i] <= 100`.

For `x <= y` the condition is `y <= 2x`. Kata 2935 is the same problem
at `5 * 10^4` numbers below `2^20`, where only the window and the trie
below still fit.

## Approaches

| file | mechanism |
|---|---|
| `xor.kara` ★ | every pair tried, a number with itself included, kept when `|x - y| <= min(x, y)`, the largest XOR kept. O(n^2) |
| `xor_window.kara` | sorted: each `y` pairs with the window of the numbers before it that are at least half of it, and the window's left end only moves right. O(n log n + n w) for windows of `w` |
| `xor_chain.kara` | the pairs as one iterator chain: `flat_map` over index pairs, `filter` for the strong ones, `map` to the XOR and `max`, its `None` read with `??`. O(n^2) |
| `xor_trie.kara` | a binary trie over 7 bits in a `struct` of `Vec[Array[i64, 2]]` children with a count at every node, holding the sorted window; each number asks it for its best partner bit by bit, taking the opposite bit where the window has one. O(n log n + 7n) |
| `xor_solution.kara` | a Rust solution as LeetCode's Rust users write it: two index loops over `i32`s with `(nums[i] - nums[j]).abs() <= nums[i].min(nums[j])`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; the
numbers 1 to 50 and fifty 100s, LeetCode's most; then a count of the
answers of 0 and a checksum over 20000 random arrays of 1 to 50 numbers
up to a bound of 10, 30 or 100. `xor.py` mirrors the ★ arm and its
output is byte-identical.

```
7 0 7
63 0
20000 random arrays: 674 with 0, checksum 706278081
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of positions, a position with itself
included, kept when the larger number less the smaller is no more than
the smaller, and the largest XOR kept. It draws 1800 random arrays of 1
to 12 numbers up to 50, so that doubled they stay within LeetCode's
100, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | every number doubled: the answer doubles |
| P4 | the array written out twice: the same answer |
| P5 | the answer is less than twice the largest number |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 arrays, 259 with 0: checksum 768784156,
54000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python search over the same arrays gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the difference must be under the smaller | P1 77, P6 77 |
| M2 | ★: OR taken for XOR | P1 1333, P6 1333 |
| M3 | window: a number exactly twice another left out | P1 77, P6 77 |
| M4 | window: the window's first number skipped | P1 881, P4 881, P6 881 |
| M5 | chain: every pair strong | P1 740, P6 740 |
| M6 | chain: AND taken for XOR | P1 1789, P6 1789 |
| M7 | trie: the matching bit sought | P1 1800, P3 1800, P5 1800, P6 1800 |
| M8 | trie: a number leaving the window stays counted | P1 740, P6 740 |
| M9 | solution: the difference held to half the smaller | P1 627, P6 627 |
| M10 | solution: the last strong pair's XOR kept | P1 1541, P6 1541 |

## Benchmarks

The bench draws 4000 arrays of 50 numbers up to 100, LeetCode's most,
all first, then answers each 12 times by the ★ arm in all five
languages. Every implementation prints `4000 arrays of 50, 12 rounds:
checksum 14651455`.

BENCHTAB

## Verification

All five arms print the same output as `xor.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The chain arm was first written with Rust's `map(move |j| ..)`. The
check refused it (`E_MOVE_NOT_USED`): a Kāra closure's captures are
inferred from its body, so `move` is deleted, as its message said and
as was done. The trie arm first built its root as `[[0, 0]].to_vec()`
for a `Vec[Array[i64, 2]]` field and was refused (E0200, found
`Vec[Vec[i64]]`). That is the design: a list literal is a `Vec` unless
its expected type says otherwise, and no expected type reaches the
receiver of `.to_vec()`. Written as the field's value, `[[0, 0]]`, the
expected type reaches it and the inner literals are `Array`s. The
window arm checked clean as written.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `let mut ans = 0;` became `let mut ans: i32 = 0;`,
since a method call such as `ans.max(..)` does not fix a literal's type
and the `i64` default would narrow at the `-> i32` return; the `as i64` on the `i32` result was dropped as a
lossless widening; `Solution::` took `.`, and `|&x|` lost its `&`.
