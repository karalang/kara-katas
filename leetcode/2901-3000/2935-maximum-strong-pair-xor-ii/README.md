# 2935. Maximum Strong Pair XOR II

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
nums = [1, 2, 3, 4, 5]         ->  7     (3 XOR 4)
nums = [10, 100]               ->  0     (only 10 with 10 and 100 with 100)
nums = [500, 520, 2500, 3000]  ->  1020  (500 XOR 520)
```

**Constraints:** `1 <= nums.length <= 5 * 10^4`; `1 <= nums[i] <=
2^20 - 1`.

For `x <= y` the condition is `y <= 2x`. Kata 2932 is the same problem
at 50 numbers up to 100, where every pair can be tried; here only the
sorted window and a trie over 20 bits fit.

## Approaches

| file | mechanism |
|---|---|
| `xor.kara` ★ | sorted, a binary trie over 20 bits in a `Vec` of `Array[i64, 2]` children with a count at every node holds the window of numbers at least half the current one: each number goes in, the ones now under half of it come out, and the number asks the trie for its best partner bit by bit, taking the opposite bit wherever the window has one. O(n log n + 20n) |
| `xor_latest.kara` | a trie that never takes anything out: every node keeps the largest sorted position that passed through it, and a query walks only into children whose latest position is inside the window. O(n log n + 20n) |
| `xor_greedy.kara` | no trie: the answer built bit by bit, highest first. A candidate holds when some `y` has a partner among the smaller numbers whose top bits are `y`'s XOR the candidate; walking the sorted numbers, a `Map` from top bits to the largest number seen with them answers that, checked against `2x >= y`. O(20n) after the sort |
| `xor_nodes.kara` | the windowed trie as a tree of owned nodes: a `struct Node` with a count and an `Array[Option[Node], 2]` of children, built, counted down and asked by recursive methods through `as_mut` and `as_ref`. O(n log n + 20n) |
| `xor_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `Trie` struct of `Vec<[usize; 2]>` children and `i32` counts with `update` and `query`, over `mut nums` sorted, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; the
numbers 1 to 5 · 10^4 rising and 5 · 10^4 random numbers below 2^20,
LeetCode's most; then a checksum over 2003 random arrays, 2000 of 1 to
300 numbers and 3 of 5 · 10^4, each number at most 15, 1023 or 2^20 - 1.
`xor.py` mirrors the ★ arm and its output is byte-identical; a brute
force over 3000 small arrays agrees with it.

```
7 0 1020
65535 1048575
2003 random arrays: checksum 123689019
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of positions, a position with itself
included, kept when the larger number less the smaller is no more than
the smaller, and the largest XOR kept. It draws 1800 random arrays of 1
to 14 numbers, each at most 50, 1023 or 2^19 - 1, so that doubled they
stay inside the arms' 20 bits, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | every number doubled: the answer doubles |
| P4 | the array written out twice: the same answer |
| P5 | the answer is less than twice the largest number |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 arrays, 205 with 0: checksum 554919012,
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
| M1 | ★: a number never taken out of the trie | P1 921, P6 921 |
| M2 | ★: a number exactly half the current one taken out | P1 36, P6 36 |
| M3 | latest: every node counts as in the window | P1 921, P6 921 |
| M4 | latest: a node keeps its first position, not its latest | P1 1157, P6 1157 |
| M5 | greedy: a partner exactly half refused | P1 36, P6 36 |
| M6 | greedy: the mask holds only the current bit | P1 1583, P6 1583 |
| M7 | nodes: taking a number out adds it again | P1 921, P6 921 |
| M8 | nodes: an emptied branch still taken | P1 921, P6 921 |
| M9 | solution: the matching bit sought | P1 1800, P3 1800, P5 1800, P6 1800 |
| M10 | solution: the newest number taken out instead of the oldest | P1 1144, P6 1144 |

## Benchmarks

The bench draws 40 arrays of 5 · 10^4 numbers below 2^20, LeetCode's
most, all first, then answers each twice by the ★ arm in all five
languages. Every implementation prints `40 arrays of 50000, 2 rounds:
checksum 875754999`.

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

The four own arms checked clean as written. The ★ and latest arms build
their roots as `[[0, 0]]` straight into a `Vec[Array[i64, 2]]`, which
kata 2932 found is the way an expected type reaches the inner literals.
The bench first passed `nums.clone()` to the ★ arm, as a Rust caller
must for a `Vec` parameter; the check flagged it as a redundant clone,
since a bare Kāra parameter borrows, and it went.

LeetCode's Rust template took 28 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]` and `[usize; 2]` became `Array[i64, 2]`, the `as
usize` index casts with it; `vec![..]` became a list literal; `&mut
self` became `mut ref self` and `&self` plain `self`; `&&` became
`and`; the `mut nums` parameter became `nums: own Vec[i32]` with a `let
mut nums = nums;` rebinding; `let mut ans = 0;` took `: i32`;
`Trie::new` and `Solution::` took `.`, `|&x|` lost its `&`, and the `as
i64` on the `i32` result was dropped as a lossless widening.
