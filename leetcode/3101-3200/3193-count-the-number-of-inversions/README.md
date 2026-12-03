# 3193. Count the Number of Inversions

You are given an integer `n` and a 2D array `requirements`, where
`requirements[i] = [endi, cnti]` represents the end index and the
inversion count of each requirement. A pair of indices `(i, j)` from an
integer array `nums` is called an inversion if `i < j` and `nums[i] >
nums[j]`. Return the number of permutations `perm` of `[0, 1, 2, ...,
n - 1]` such that for all `requirements[i]`, `perm[0..endi]` has exactly
`cnti` inversions. Since the answer may be very large, return it modulo
`10^9 + 7`.

```
n = 3, requirements = [[2, 2], [0, 0]]  ->  2
n = 3, requirements = [[2, 2], [1, 1], [0, 0]]  ->  1
n = 2, requirements = [[0, 0], [1, 0]]  ->  1
```

**Constraints:** `2 <= n <= 300`, `1 <= requirements.length <= n`,
`requirements[i] = [endi, cnti]`, `0 <= endi <= n - 1`, `0 <= cnti <=
400`; one requirement has `endi == n - 1`, and the `endi` are distinct.

## Approaches

Read as ranks, the first `i + 1` values of a permutation are a
permutation of the first `i` with the last value placed among them,
which adds 0 to `i` inversions, whatever came before. So the ways to
hold each count of inversions grow one prefix at a time, and at a
required end every count but the required one is dropped.

| file | mechanism |
|---|---|
| `inversions.kara` ★ | the ways by count for each prefix, each new count the sum of a window of `i + 1` old ones, taken from a fresh prefix-sum array. O(n * c), c the largest count asked for |
| `inversions_direct.kara` | the same table with no prefix sums: each new count adds the old ones for every number of added inversions in turn. O(n * c * min(n, c)) |
| `inversions_rolling.kara` | one array rewritten in place from the top count down, with a window sum sliding down beside it, so the counts below are still the old ones when read. O(n * c) |
| `inversions_memo.kara` | top down: a `Counter` struct whose `count(i, j)` sums `count(i - 1, j - added)`, each pair worked out once into a table. O(n * c * min(n, c)) |
| `inversions_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `dp` and an `ndp` swapped each step, a running window sum, and `usize` indices; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (n = 2 with its one inversion, and n = 300 asking only for 400
inversions in all); 6 cases of n = 300, the constraints' largest, read
off permutations of 400 random swaps of neighbours, every third with
one count raised by 1; then 3000 random cases of n = 2 to 8 from 0 to 9
swaps, a quarter raised, folded into a checksum. A case's requirements
are a random set of prefix ends of the permutation, always with `n -
1`, so a case not raised has at least one way. `inversions.py` mirrors
the ★ arm, and its output is byte-identical.

```
[2, 1, 1, 1, 615671924]
[997119320, 625411502, 0, 562589087, 913060088, 971757362]
3000 random cases: ways sum 29582, checksum 94641411
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every permutation of `0 .. n - 1` is generated in
lexicographic order, and one is counted when each required prefix holds
exactly the required inversions, counted pair by pair. It draws 2000
random cases of n = 2 to 6, read off permutations of 0 to 11 swaps, a
quarter with one count raised by 1, all before any arm answers.

| | property |
|---|---|
| P1 | the ways are the literal reading's |
| P2 | the requirements listed in reverse: the same ways |
| P3 | a requirement of 0 inversions over the first value added, where none is given: the same ways |
| P4 | every count c at end e replaced by e (e + 1) / 2 - c, the values complemented: the same ways |
| P5 | 0 to n! ways, and at least 1 when no count was raised |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, ways sum 9120: checksum 452504859,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same cases, through `itertools.permutations`,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last value never placed first | P1 1313, P4 1577, P5 510, P6 1313 |
| M2 | ★: counts below a required one kept | P1 579, P4 754, P6 579 |
| M3 | direct: the last value never placed first | P1 1837, P5 1520, P6 1837 |
| M4 | direct: a count of 1 over the first value met | P1 54, P6 54 |
| M5 | rolling: the count 0 never slides into the window | P1 920, P4 745, P5 713, P6 920 |
| M6 | rolling: the first window one count short | P1 1379, P4 1562, P5 634, P6 1379 |
| M7 | memo: any count over the first value met | P1 913, P3 883, P4 1221, P6 913 |
| M8 | memo: a required count of 0 ignored | P1 284, P4 480, P6 284 |
| M9 | solution: the window never sheds its oldest count | P1 593, P4 1081, P6 593 |
| M10 | solution: a count of 1 over the first value met | P1 54, P6 54 |

## Benchmarks

The bench runs the ★ arm on 40 cases of n = 300, the constraints'
largest, read off permutations of 400 swaps, every fourth with one
count raised, all drawn before any is answered, each answered 12 rounds
over, in all five languages. Every implementation prints `40 cases of n
= 300, 12 rounds: ways sum 226346585016, checksum 219402891`.

BENCHTAB

## Verification

All five arms print the same output as `inversions.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 24 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; `vec![-1i32;
n]` became `Vec.filled(n, -1i32)` and `vec![0i64; m + 1]`
`Vec.filled(m + 1, 0)`, the `i64` suffix dropped as the default; `let
mut s = 0i64` lost its suffix too; the `as usize` casts became `as
i64`, and the ones on an index (`r[0]`, `req[n - 1]`, both `i32`) were
dropped, leaving an `i32` index; and in the glue `|&x|` lost its `&`, `Solution::` became
`Solution.`, and the `as i64` on the `i32` answer was dropped, a
widening on its own. The function-local `const MOD: i64 =
1_000_000_007;`, the `n as i32` and `x as i32` casts and the final `as
i32` were kept as written.
