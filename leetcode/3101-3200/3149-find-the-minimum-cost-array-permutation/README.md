# 3149. Find the Minimum Cost Array Permutation

You are given an array `nums` which is a permutation of
`[0, 1, 2, ..., n - 1]`. The score of any permutation of
`[0, 1, 2, ..., n - 1]` named `perm` is defined as
`score(perm) = |perm[0] - nums[perm[1]]| + |perm[1] - nums[perm[2]]| +
... + |perm[n - 1] - nums[perm[0]]|`. Return the permutation `perm`
which has the minimum possible score. If multiple permutations exist
with this score, return the one that is lexicographically smallest among
them.

```
nums = [1, 0, 2]  ->  [0, 1, 2]
nums = [0, 2, 1]  ->  [0, 2, 1]
```

**Constraints:** `2 <= n == nums.length <= 14`, `nums` is a permutation
of `[0, 1, 2, ..., n - 1]`.

## Approaches

The score runs around a cycle, so every rotation of a permutation has
the same score, and the lexicographically smallest best permutation
starts with 0. The search is then over the states (the set placed, the
last placed) from `{0}` at 0: the least cost of finishing the cycle from
each state, and the answer read off from 0 by taking the smallest next
value whose step plus finish keeps the least.

| file | mechanism |
|---|---|
| `perm.kara` ★ | a flat table over (mask, last), filled from the full set down to `{0}`, each state the least step plus finish over the values not yet placed; the answer read off from 0. O(2^n n^2) |
| `perm_paths.kara` | forward from 0, each state keeps its least cost so far and the smallest prefix reaching it at that cost (two prefixes of one state share every completion, so the smaller is all that matters), the prefixes compared as `Vec`s; the cycle closed at the end. O(2^n n^2) steps, each carrying a prefix |
| `perm_memo.kara` | the least finish by recursion, each state's answer kept in a `Map` keyed by the `(mask, last)` pair, and the same function asked for each candidate next value while reading off. O(2^n n^2) |
| `perm_dijkstra.kara` | the states searched backwards from the full ones, each starting at its cost of closing the cycle, a `PriorityQueue` settling every state's least finish; the answer read off with `filter(...).min()`. O(2^n n^2 log) |
| `perm_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `dfs` nested in the method memoising into a `&mut Vec<Vec<i32>>` of `i32::MAX`, `mask >> cur & 1` tests, and the answer read off by matching each step plus the stored finish; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three
permutations of 14, the constraints' longest, folded into a checksum,
and 14 values in reverse; then 1000 random permutations of 2 to 9,
folded into a checksum. `perm.py` mirrors the ★ arm, and its output is
byte-identical.

```
[0, 1, 2] [0, 2, 1]
14 values: checksum 131287024, reversed [0, 7, 6, 8, 5, 9, 4, 10, 3, 11, 2, 12, 1, 13]
1000 random permutations: checksum 13398035
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every permutation of 0 to `n - 1` is walked in
lexicographic order (a next-permutation step each time), its score
summed around the cycle, and the first with the least score kept. It
draws 2000 random permutations of 2 to 7, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer is a permutation of 0 to `n - 1` that starts at 0 |
| P3 | the answer's score is the least score |
| P4 | `nums` inverted: an answer of the same score |
| P5 | the answer scores no more than `0, 1, ..., n - 1` or `nums` itself |
| P6 | each arm agrees with at least three of the other four |

P4: with `b[i] = nums[perm[i]]`, the cycle `b` read backwards is a
permutation whose terms under the inverse of `nums` are the original
terms in reverse order, so the least score is the same.

The differential prints `2000 permutations, least score sum 4384:
checksum 795386015, 60000 checks over 5 arms: 0 failures` under every
lane in Verification. A Python reading of the same permutations, the
least `(score, permutation)` over `itertools.permutations`, gives the
same sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the step closing the cycle left out | P1 576, P3 155, P4 204, P5 2, P6 576 |
| M2 | ★: the answer read off from the largest next value down | P1 967, P6 967 |
| M3 | paths: of two prefixes at one cost the larger kept | P1 521, P6 521 |
| M4 | paths: the step closing the cycle left out | P1 576, P3 155, P4 204, P5 2, P6 576 |
| M5 | memo: the step closing the cycle left out | P1 576, P3 155, P4 204, P5 2, P6 576 |
| M6 | memo: the answer read off one value short | P1 2000, P2 2000, P3 2000, P4 2000, P5 2000, P6 2000 |
| M7 | dijkstra: the step closing the cycle left out | P1 576, P3 155, P4 204, P5 2, P6 576 |
| M8 | dijkstra: the largest next value on a least path taken | P1 967, P6 967 |
| M9 | solution: the value before pushed, not the one chosen | P1 2000, P2 2000, P3 2000, P4 2000, P5 2000, P6 2000 |
| M10 | solution: any next value at least as costly taken | P1 1263, P3 1263, P4 1066, P5 540, P6 1263 |

## Benchmarks

The bench runs the ★ arm on 40 random permutations of 14, the
constraints' longest, all drawn before any is answered, in all five
languages. Every implementation prints `40 permutations of 14: checksum
635141106`.

BENCHTAB

## Verification

All five arms print the same output as `perm.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 34 fixes; a second run found nothing left. The `dfs`
nested in the method was hoisted to the top level ahead of a new
`struct Solution {}`, its `usize` parameters made `i64`, `&Vec<i32>`
made `ref Vec[i32]` and `&mut Vec<Vec<i32>>` made `mut ref
Vec[Vec[i32]]`, and every call to it passes `nums` and `mut f`;
`vec![vec![i32::MAX; n]; 1 << n]` became `Vec.filled(1 << n,
Vec.filled(n, i32.MAX))` and `vec![0]` became `[0]`; each `i32::MAX`
became `i32.MAX`; and in the glue `Vec<...>` became `Vec[...]`, `|&x|`
became `|x|`, and `Solution::` became `Solution.`. The `mask >> cur & 1
== 0` tests, `mask | 1 << cur` and the `as i32` casts were kept as
written, and read the same as in Rust.
