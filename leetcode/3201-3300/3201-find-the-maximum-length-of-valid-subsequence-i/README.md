# 3201. Find the Maximum Length of Valid Subsequence I

You are given an integer array `nums`. A subsequence `sub` of `nums`
with length `x` is called **valid** if it satisfies:

`(sub[0] + sub[1]) % 2 == (sub[1] + sub[2]) % 2 == ... == (sub[x - 2] + sub[x - 1]) % 2`

Return the length of the **longest valid** subsequence of `nums`.

```
nums = [1, 2, 3, 4]           ->  4
nums = [1, 2, 1, 1, 2, 1, 2]  ->  6
nums = [1, 3]                 ->  2
```

**Constraints:** `2 <= nums.length <= 2 * 10^5`, `1 <= nums[i] <=
10^7`.

## Approaches

Neighbouring sums all even means every value has one parity; all odd
means the parities alternate. The arms differ in how they find the
longest of the three kinds.

| file | mechanism |
|---|---|
| `valid.kara` ★ | the evens and odds counted with `filter`, and the longest alternating subsequence taken greedily, one more for every change of parity along the array; the largest of the three. O(n) |
| `valid_table.kara` | `best[s][p]`, a nested array literal, holds the longest valid subsequence so far whose sums have parity `s` and whose last value has parity `p`; a value of parity `p` extends the one ending in `(s - p) mod 2`. O(n) |
| `valid_runs.kara` | the parities collected into a `Vec` and `dedup`ed, each run of one parity becoming one entry, so the alternating length is the deduped length; the largest of it and the two counts by `max` over an array. O(n) |
| `valid_fold.kara` | one `fold` carrying a `Tally` struct, the evens, the odds, the alternating length and the parity it last took, rebuilt at each value. O(n) |
| `valid_solution.kara` | a Rust solution as LeetCode's Rust users write it: `f = [[0; 2]; 2]` indexed by `usize` parities, `f[x][y] = f[y][x] + 1` for both sum parities; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (all even, and odd and even in pairs); three arrays of 200000
values, the constraints' longest (of 1 to 10^7, strictly alternating,
and nine odd values to each even one); then 3000 random arrays of 2 to
40 values, half of 1 to 10^7 and half of 1 to 4, folded into a
checksum. `valid.py` mirrors the ★ arm, and its output is
byte-identical.

```
[4, 6, 2, 5, 4]
[100041, 200000, 180000]
3000 random arrays: length sum 38314, checksum 982511789
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence of two or more values, one choice to
keep or drop each value, is kept when all its neighbouring sums share
one parity, and the longest kept is the answer. It draws 2000 random
arrays of 2 to 12 values, half of 1 to 10^7 and half of 1 to 4, all
before any arm answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the array reversed: the same length |
| P3 | every value raised by one, so every parity flips: the same length |
| P4 | the array followed by itself: at least the length and at most twice it |
| P5 | between 2 and n, and at least the count of evens and of odds |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 9803: checksum
445680300, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, every `combinations`
of the values tried from the longest down, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the alternating run counted from 0 | P1 588, P4 333, P5 86, P6 588 |
| M2 | ★: each parity compared with the first, not the one before | P1 799, P2 750, P6 799 |
| M3 | table: only even neighbouring sums tracked | P1 588, P5 86, P6 588 |
| M4 | table: only odd neighbouring sums read | P1 972, P5 972, P6 972 |
| M5 | runs: the runs never merged | P1 1617, P6 1617 |
| M6 | runs: the evens taken as many as the odds | P1 494, P3 945, P5 494, P6 494 |
| M7 | fold: a repeated parity restarting the alternating run | P1 387, P2 88, P6 387 |
| M8 | fold: the last parity never moved on | P1 1617, P6 1617 |
| M9 | solution: a value extending its own state | P1 588, P5 86, P6 588 |
| M10 | solution: only odd neighbouring sums tried | P1 972, P5 972, P6 972 |

## Benchmarks

The bench runs the ★ arm on 20 arrays of 200000 values of 1 to 10^7,
the constraints' longest, all drawn before any is answered, each
answered 5 rounds over, in all five languages. Every implementation
prints `20 arrays of 200000 values, 5 rounds: length sum 10002755,
checksum 65271788`.

BENCHTAB

## Verification

All five arms print the same output as `valid.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: the nested array
`[[0, 0], [0, 0]]` written through `best[s][p] =`, `dedup` on a `Vec`
of parities, `max` over the array literal `[evens, odds,
parities.len()]`, and the `fold` that rebuilds a struct at each step.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 11 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`, `Solution::`
became `Solution.` and the `as i64` on the result was dropped. Then the
check refused returning `ans` (E0200): `let mut ans = 0` keeps the
literal's default `i64`, since a method such as `ans.max(..)` does not
fix a literal's type (design.md §8 Literals), and the function returns
`i32`; `karac fix` declared it `let mut ans: i32 = 0` and wrote the
table's literal as `[[0i32; 2]; 2]`. The `(x % 2) as usize` index and
the `as i32` cast in the glue passed as written.
