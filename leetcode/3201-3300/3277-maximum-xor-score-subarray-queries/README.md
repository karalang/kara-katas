# 3277. Maximum XOR Score Subarray Queries

You are given an array `nums` of `n` integers, and a 2D integer array
`queries` of size `q`, where `queries[i] = [l_i, r_i]`. For each query,
you must find the maximum XOR score of any subarray of `nums[l_i..r_i]`.
The XOR score of an array `a` is found by repeatedly applying the
following operations on `a` so that only one element remains, that is
the score: simultaneously replace `a[i]` with `a[i] XOR a[i + 1]` for all
indices `i` except the last one, then remove the last element of `a`.
Return an array `answer` of size `q` where `answer[i]` is the answer to
query `i`.

```
nums = [2,8,4,32,16,1], queries = [[0,2],[1,4],[0,5]]                ->  [12, 60, 60]
nums = [0,7,3,2,8,5,1], queries = [[0,3],[1,5],[2,4],[2,6],[5,6]]    ->  [7, 14, 11, 14, 5]
```

**Constraints:** `1 <= n == nums.length <= 2000`, `0 <= nums[i] <=
2^31 - 1`, `1 <= q == queries.length <= 10^5`, `0 <= l_i <= r_i <= n -
1`.

## Approaches

The score of `a[i..=j]` is the score of `a[i..j]` xor the score of
`a[i+1..=j]`: one step of the reduction pairs every neighbour, and the
two shorter arrays share every pairing but their ends.

| file | mechanism |
|---|---|
| `xor.kara` ★ | `score[i][j]` from that recurrence, filled from the last start backwards, and `best[i][j]` the largest of `score[i][j]`, `best[i][j-1]` and `best[i+1][j]`; each query one lookup. O(n^2 + q) |
| `xor_rolling.kara` | one row of scores and one of best answers rolled forward a length at a time, each query answered when its length comes up, offline. O(n^2 + q) time, O(n + q) space |
| `xor_lucas.kara` | the reduction is Pascal's triangle mod 2: the score of `m` values from `i` is the xor of `a[i + k]` over the submasks `k` of `m - 1` (Lucas's theorem), each score computed on its own by walking the submasks, then `best` as in ★. O(n 3^log n + q) |
| `xor_memo.kara` | both recurrences top down, each remembered in a `Map` keyed by `(i, j)` the first time it is asked for. O(n^2 + q) expected |
| `xor_solution.kara` | a Rust solution as LeetCode's Rust users write it: tables `f` and `g` of `i32`, `g[i][j] = f[i][j].max(g[i][j - 1]).max(g[i + 1][j])`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and one
more (a single value), one line each; then 500 values below `2^31` with
100000 random queries, folded into a sum and a checksum; then 1000
random arrays of 1 to 12 values below 16, each asked every query,
folded into a checksum. `xor.py` mirrors the ★ arm, and its output is
byte-identical.

```
[12, 60, 60]
[7, 14, 11, 14, 5]
[5]
100000 queries on 500 values: answer sum 213641493580769, checksum 845053677
1000 random arrays, every query: checksum 604961559
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query, every subarray inside `[l, r]` reduced
step by step, each value but the last replaced by itself xor the next
and the last removed, until one value is left, and the largest of
those. It draws 2000 random arrays of 1 to 8 values below 8, so that
scores collide, all before any arm answers, and asks each every query,
the longest first.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | each answer is at least the largest value in `[l, r]`, and below 8 |
| P3 | each answer is at least the answers on `[l + 1, r]` and `[l, r - 1]` |
| P4 | the array reversed, each query mirrored: the same answers |
| P5 | every value shifted left 3 bits: every answer times 8 |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, answer sum 157020: checksum 246392788, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, reducing every subarray with list
comprehensions, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the best on the left, one shorter, never carried | P1 1319, P2 1190, P3 1319, P4 1533, P6 1319 |
| M2 | ★: the two shorter scores or-ed, not xor-ed | P1 603, P6 603 |
| M3 | rolling: each query answered from the next start along | P1 1724, P2 1543, P4 1724, P6 1724 |
| M4 | rolling: the best one start along never carried | P1 1297, P2 1191, P3 1297, P4 1533, P6 1297 |
| M5 | lucas: the lowest bit of m - 1 dropped from the mask | P1 1110, P4 500, P6 1110 |
| M6 | lucas: the best one shorter on the right never carried | P1 1319, P2 1190, P3 1319, P4 1533, P6 1319 |
| M7 | memo: the two shorter scores added, not xor-ed | P1 1621, P2 1572, P6 1621 |
| M8 | memo: the score remembered as the best | P1 1425, P2 1422, P3 1425, P6 1425 |
| M9 | solution: the right score taken one shorter | P1 1115, P4 800, P6 1115 |
| M10 | solution: a single value's best recorded as 0 | P1 1959, P2 1959, P6 1959 |

M10 was first written `g[i][i] = 0;`. That no longer compiled:
`karac` refused `f[i][j].max(g[i][j - 1])` with "`max` expects an
argument of type `i32`, got `i64`: the elements of `g` are 'i64'
because the literal it is filled with took the default", its help
naming `0i32`. A mutant that does not compile is not a kill, so it was
replaced by `g[i][i] = nums[i] - nums[i];`, the same 0 as an `i32`.

## Benchmarks

The bench runs the ★ arm on 4 arrays of 2000 values below `2^31`, the
constraints' most, each with 100000 random queries, all drawn before
any is answered, in all five languages. Every language keeps the two
tables as `n` rows of `n` values, as the Kāra arm's `Vec[Vec[i64]]`
does. Every implementation prints `4 arrays of 2000 values, 100000
queries each: answer sum 857937653638718, checksum 609309543`.

BENCHTAB

## Verification

All five arms print the same output as `xor.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: `Vec.filled(n,
Vec.filled(n, 0))` tables indexed twice; queries bucketed by length into
a `Vec[Vec[i64]]` and answered through `for k in
by_length[length].iter()`; the submask walk as a `loop` with `k = (k -
1) & top` and a `break` at 0; `if let Some(x) = seen.get((i, j))` on a
`Map[(i64, i64), i64]` passed down as `mut ref` through two recursions.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 25 fixes; a second run found nothing left. `struct Solution {}`
was added; `vec![vec![0; n]; n]` became `Vec.filled(n, Vec.filled(n,
0))` for both tables; and in the glue `&Vec<i64>` became `ref Vec[i64]`,
`|&v|` lost its `&` three times, and `Solution::` became `Solution.`.
The chained `f[i][j].max(..).max(..)` on `i32`, the `as usize` indices
and the `.iter().map(..).collect()` on the returned `Vec<i32>` passed as
written.
