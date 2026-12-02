# 3034. Number of Subarrays That Match a Pattern I

You are given a **0-indexed** integer array `nums` of size `n`, and a
**0-indexed** integer array `pattern` of size `m` consisting of
integers `-1`, `0`, and `1`.

A subarray `nums[i..j]` of size `m + 1` is said to match the `pattern`
if the following conditions hold for each element `pattern[k]`:

- `nums[i + k + 1] > nums[i + k]` if `pattern[k] == 1`.
- `nums[i + k + 1] == nums[i + k]` if `pattern[k] == 0`.
- `nums[i + k + 1] < nums[i + k]` if `pattern[k] == -1`.

Return *the **count** of subarrays in* `nums` *that match the*
`pattern`.

```
nums = [1, 2, 3, 4, 5, 6],        pattern = [1, 1]      ->  4
nums = [1, 4, 4, 1, 3, 5, 5, 3],  pattern = [1, 0, -1]  ->  2
```

**Constraints:** `2 <= n <= 100`; `1 <= nums[i] <= 10^9`;
`1 <= m < n`; `-1 <= pattern[i] <= 1`.

## Approaches

| file | mechanism |
|---|---|
| `pattern.kara` ★ | every start tried, and each step of the pattern checked against the step between the two heights it covers, stopping at the first mismatch. O(n m) |
| `pattern_signs.kara` | the steps first: each step between neighbours turned into its sign with `signum` over `windows(2)`, then `windows(m)` over the signs, counting the windows equal to the pattern. O(n m) |
| `pattern_kmp.kara` | Knuth-Morris-Pratt: the pattern's failure table built once, then the signs of the steps read left to right, the matched length falling back through the table on a mismatch. O(n + m) |
| `pattern_z.kara` | the Z-function over the pattern, a separator 2 no sign can equal, then the signs of the steps; a match is each place in the signs whose common prefix with the whole is the pattern's length. O(n + m) |
| `pattern_solution.kara` | a Rust solution as LeetCode's Rust users write it: each start checked with `(0..m).all(..)`, the step read as `nums[i + k + 1].cmp(&nums[i + k]) as i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100 equal
heights, LeetCode's most, with a pattern of 99 zeros and with one of a
single zero, and 100 zigzagging heights with the pattern `[1, -1]`;
then the matches and a checksum over 20000 random cases of 2 to 100
heights up to 2, 3 or 10^9, each with a pattern of 1 to 2, 4 or 8
steps. `pattern.py` mirrors the ★ arm and its output is
byte-identical.

```
4 2
1 99 49
20000 random cases: 137151 matches, checksum 249237352
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray of m + 1 heights cut out as a slice of
its own, and counted when every k has `pattern[k] == 1` with the next
height greater, or 0 with it equal, or -1 with it less. It draws 2000
random cases of 2 to 12 heights up to 2, 3 or 50, each with a pattern
of 1 to 4 steps, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the heights and the pattern reversed, the pattern's signs flipped: the same answer |
| P3 | every height h made 1000000001 - h, the pattern's signs flipped: the same answer |
| P4 | every height doubled plus 5: the same answer |
| P5 | 0 <= the answer <= n - m, and with the last height and the last step dropped the answer is no smaller |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 1586 matches: checksum 613894982,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a level step taken for a rise | P1 318, P2 568, P3 568, P6 318 |
| M2 | ★: the last start never tried | P1 323, P2 356, P6 323 |
| M3 | signs: each step measured backwards | P1 567, P6 567 |
| M4 | signs: only the first step compared | P1 854, P2 803, P6 854 |
| M5 | kmp: a mismatch while reading starting over | P1 21, P2 7, P6 21 |
| M6 | kmp: the failure table all zeros | P1 21, P2 7, P6 21 |
| M7 | z: the separator 0, a value a step can take | P1 497, P2 390, P5 27, P6 497 |
| M8 | z: a match at the first start not counted | P1 331, P2 356, P6 331 |
| M9 | solution: a level step read as a rise | P1 518, P2 403, P3 403, P6 518 |
| M10 | solution: one matching step enough | P1 1139, P5 636, P6 1139 |

## Benchmarks

The bench draws 100000 cases of 100 heights from 1 to 3, LeetCode's
longest, each with a pattern of 1 to 6 steps, all first, then answers
each 5 times by the ★ arm in all five languages, every answer folded
into the checksum. Every implementation prints `100000 cases of 100
heights, 5 rounds: checksum 590271554`.

BENCHTAB

## Verification

All five arms print the same output as `pattern.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms of my own checked clean as written: the ★ arm's
`if .. { b > a } else if ..` as a value, `windows(2).into_iter().map(..)`
into `signum`, comparing a window with `w == pattern`, and the KMP
fallback loop. The Z-function arm first wrote its box as
`let (mut l, mut r) = (0, 0);`, as Rust does; the check refused both
`mut`s (E0001), and `karac fix` rewrote it to Kāra's
`let mut (l, r) = (0, 0);`. The differential counted agreeing arms with
`filter(|o| *o != arm and got[*o] == g)`, as Rust's `filter` over a
range needs; the check refused the `*`s (E0209), and `karac fix` took
them off.

LeetCode's Rust template took 21 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the `&Vec<i64>` parameters became `ref Vec[i64]`;
`Solution::` took `.`, the `|&x|`s lost their `&` and the final
`as i64` went. The step's `cmp(&nums[i + k]) as i32`, Rust's
`Ordering` read as -1, 0 or 1, became `cmp(nums[i + k])` and a `match`
on `Ordering.Less`, `Ordering.Equal` and `Ordering.Greater` giving
`-1i32`, `0i32` and `1i32`.
