# 3040. Maximum Number of Operations With the Same Score II

Given an array of integers called `nums`, you can perform **any** of
the following operation while `nums` contains **at least** `2`
elements:

- Choose the first two elements of `nums` and delete them.
- Choose the last two elements of `nums` and delete them.
- Choose the first and the last elements of `nums` and delete them.

The **score** of the operation is the sum of the deleted elements.

Your task is to find the **maximum** number of operations that can be
performed, such that **all operations have the same score**.

Return *the **maximum** number of operations possible that satisfy the
condition mentioned above*.

```
nums = [3, 2, 1, 2, 3, 4]  ->  3
nums = [3, 2, 6, 1, 4]     ->  2
```

**Constraints:** `2 <= nums.length <= 2000`; `1 <= nums[i] <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | the first operation fixes the score, one of three sums; for each, a table over every remaining stretch `nums[i..j)`, filled from the short stretches up, holds the most operations left with that score, each entry the best of the three deletions that fit. O(n^2) |
| `score_memo.kara` | top down: for each score, a recursion over the stretch left trying the three deletions, every stretch's answer kept in a `Map[(i64, i64), i64]` the first time it is worked out. O(n^2) |
| `score_levels.kara` | breadth first: for each score, the stretches reachable after k operations kept as a level, the next level the stretches one more deletion of that score reaches, each entered once through a table of `bool`s; the answer is the deepest level reached. O(n^2) |
| `score_rolling.kara` | rolling by length: a stretch of length len only looks at stretches of length len - 2, so for each score one row per length, indexed by the start and built by `map` from the row two lengths shorter, and only the last even and odd rows kept. O(n^2) time, O(n) space |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `fn dfs` nested inside the method, over `i32` ends with a `vec![vec![-1; n]; n]` memo indexed `[i as usize][j as usize]`, run once for each score, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 2000 equal
values, LeetCode's most, and 2000 values rising 1 to 2000 but for a 7
at place 600, where only first-and-last deletions go on; then the
operations and a checksum over 2000 random arrays of 2 to 6, 30 or 120
values from 1 to 2, 3 or 1000. `score.py` mirrors the ★ arm and its
output is byte-identical.

```
3 2
1000 600
2000 random arrays: 5761 operations, checksum 547483435
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every sequence of operations tried by recursion, each
step deleting the first two with `remove(0)`, the last two with `pop`
or the first and the last from a copy, the first deletion's score
fixing the rest, and the longest sequence kept. It draws 2000 random
arrays of 2 to 10 values from 1 to 2, 3 or 6, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | every value plus 4: the same answer |
| P4 | every value tripled: the same answer |
| P5 | 1 <= the answer <= n / 2, and no fewer than taking only the first two each time |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 3869 operations: checksum
871591921, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 was first each answer kept under the stretch
one shorter; a stretch's successors are all two shorter, so a key of the
other parity is never asked for and the edit changed nothing: it
survived under both lanes as an equivalent mutant, and was swapped for
the edit in the table.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the first two's score tried | P1 448, P2 544, P6 448 |
| M2 | ★: the first and the last never taken together | P1 511, P6 511 |
| M3 | memo: each answer kept under the stretch two shorter | P1 340, P2 127, P5 164, P6 340 |
| M4 | memo: a stretch of two taken as done | P1 400, P5 308, P6 400 |
| M5 | levels: the empty level counted too | P1 2000, P5 970, P6 2000 |
| M6 | levels: the last two's deletion leaving the wrong stretch | P1 506, P2 731, P6 506 |
| M7 | rolling: the first two's deletion read from the stretch at i | P1 1030, P6 1030 |
| M8 | rolling: an empty stretch worth one operation | P1 400, P5 400, P6 400 |
| M9 | solution: a stretch of two taken as done | P1 400, P5 308, P6 400 |
| M10 | solution: the first and the last's deletion skipping one more | P1 328, P2 287, P6 328 |

## Benchmarks

The bench draws 10 arrays of 2000 values from 1 to 3, LeetCode's
longest, all first, then answers each once by the ★ arm in all five
languages, three tables of 2001 by 2001 entries each, every answer
folded into the checksum. Every implementation prints `10 arrays of
2000 values: checksum 798117953`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: a
`Vec.filled(n + 1, Vec.filled(n + 1, 0))` table, a `Map` keyed by a
pair passed down as `mut ref`, `if let Some(known) = memo.get((i, j))`
with `*known`, an array of three tuples walked with a tuple pattern,
and rows rebuilt by `(0..n - len + 1).map(..).collect()`.

LeetCode's Rust template took 29 `karac fix` edits in one run, the
wrapper included. The nested `fn dfs` was lifted out of the method to
the top level, as Kāra has no function items inside a body, with its
`&Vec<i32>` and `&mut Vec<Vec<i32>>` parameters become `ref Vec[i32]`
and `mut ref Vec[Vec[i32]]` and its recursive calls' `memo` become
`mut memo`; its `let mut res = 0` and the method's `let mut ans = 0`
took an `: i32`; `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![vec![-1; n]; n]` became
`Vec.filled(n, Vec.filled(n, -1))`; `&nums` and `&mut memo` became
`nums` and `mut memo`; `Solution::` took `.`, the `|&x|` lost its `&`
and the final `as i64` went. Every `as usize` in the indices and the
`for s in [..]` over an array passed as written.
