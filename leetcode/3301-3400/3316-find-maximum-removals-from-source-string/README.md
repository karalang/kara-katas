# 3316. Find Maximum Removals From Source String

You are given a string `source` of size `n`, a string `pattern` that is
a subsequence of `source`, and a sorted array `targetIndices` of
distinct numbers from 0 to `n - 1`. An operation removes the character
at an index `idx` of `targetIndices` from `source`, so long as
`pattern` stays a subsequence of it; removing a character does not
change the indices of the others. Return the most operations that can
be performed.

```
source = "abbaa",      pattern = "aba",   targetIndices = [0,1,2]    ->  1
source = "bcda",       pattern = "d",     targetIndices = [0,3]      ->  2
source = "dda",        pattern = "dda",   targetIndices = [0,1,2]    ->  0
source = "yeyeykyded", pattern = "yeyyd", targetIndices = [0,2,3,4]  ->  2
```

**Constraints:** `1 <= n <= 3 * 10^3`, `1 <= pattern.length <= n`,
`1 <= targetIndices.length <= n`, `targetIndices` sorted ascending and
distinct, `source` and `pattern` lowercase English letters, and
`pattern` a subsequence of `source`.

## Approaches

| file | mechanism |
|---|---|
| `removals.kara` ★ | one row over the pattern: `best[j]` the most targets removed from the letters read so far while they hold the first `j` letters of the pattern; a letter skipped, and removed if a target, or used for the next letter of the pattern, `j` running down. O(n m) |
| `removals_table.kara` | the whole `(n + 1)` by `(m + 1)` table over the source's `chars()`, each cell from the one above and, on a match, the one above and to the left, `-1` where the pattern cannot be held. O(n m) time and space |
| `removals_cost.kara` | the fewest targets the pattern must keep: `need[j]` the fewest target places a match of the first `j` letters uses, the targets in a `Set`; every other target can go. O(n m) |
| `removals_rows.kara` | two rows of `Option[i64]`, the one before a letter and the one after, filled left to right and the second moved into the first; the targets read in step with the source as it is sorted. O(n m) |
| `removals_solution.kara` | a Rust solution as LeetCode's Rust users write it: one row `f` started at `i32::MIN`, `f[j] += is_target[i]` then a `max` on a match, `j` over `(0..=m.min(i + 1)).rev()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's four examples and one
more (every place a target and the pattern the whole source), on one
line; then sources of 3000 letters, the constraints' most, every place
a target with a pattern of 1000, of 1 and of 3000, the whole source,
and over two letters with half the places targets and a pattern of
1500; then 2000 random cases of 1 to 30 letters from the first 3, a
pattern of 1 to all of them, and each place a target with chance 1 in
2, folded into a sum and a checksum. `removals.py` mirrors the ★ arm,
and its output is byte-identical.

```
[1, 2, 0, 2, 0]
[2000, 2999, 0, 1191]
2000 random cases: sum 8805, checksum 750993585
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subset of the target places removed in turn,
kept when the pattern is still a subsequence of what is left, and the
largest such subset. It draws 2000 random cases of 1 to 14 letters from
the first 3, a pattern of 1 to all of them, and each place a target
with chance 1 in 2, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to the number of targets, and no more than `n - m` |
| P3 | no targets at all: 0 |
| P4 | source and pattern reversed, each target `i` moved to `n - 1 - i`: the same answer |
| P5 | the last target dropped: the same answer or one less |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, sum 3954: checksum 723146900, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same cases, the largest `k` for which some
`itertools.combinations` of `k` targets can go, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a target letter not counted when skipped | P1 1372, P6 1372 |
| M2 | ★: j running up, so a letter can match twice | P1 1400, P2 992, P6 1400 |
| M3 | table: a matched letter also counted as removed | P1 1400, P2 992, P6 1400 |
| M4 | table: the answer read one row early | P1 1025, P4 672, P6 1025 |
| M5 | cost: a target used by the pattern at no cost | P1 1400, P2 992, P6 1400 |
| M6 | cost: the last letter of the pattern never matched past its first chance | P1 582, P4 691, P6 582 |
| M7 | rows: a skipped letter removed whether a target or not | P1 1176, P2 665, P3 1548, P6 1176 |
| M8 | rows: the larger of skip and take replaced by take | P1 543, P4 691, P6 543 |
| M9 | solution: each letter used for the pattern first, then added as removed | P1 1400, P2 992, P6 1400 |
| M10 | solution: j capped at i, one short of the letters read | P1 1077, P2 951, P3 951, P4 751, P6 1077 |

## Benchmarks

The bench runs the ★ arm on 30 sources of 3000 letters, the
constraints' most, from the first 4, each with a pattern of 400 of its
letters and each place a target with chance 1 in 2, all drawn before
any is answered, in all five languages. Every implementation prints
`30 sources of 3000 letters: sum 45034, checksum 701389224`.

BENCHTAB

## Verification

All five arms print the same output as `removals.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `source.bytes()`
indexed and compared with `==`, `Vec.filled(n + 1, Vec.filled(m + 1,
-1))`, a `Set[i64]` collected from `targets.iter()`, `for (i, c) in
s.iter().enumerate()` over the bytes, `Vec[Option[i64]]` filled with
`None`, `before[j].map(|v| if removable { v + 1 } else { v })`, a
`match` on a pair of `Option`s with a `(None, b) => b` arm, and `before
= after` moving one row into the other.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 24 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `as_bytes()` became
`bytes()`; `vec![0; s.len()]` and `vec![i32::MIN; m + 1]` became
`Vec.filled(..)` with `i32.MIN`; `for &i in &target_indices` became `for
i in ref target_indices` and `is_target[i as usize]` lost its cast;
`&&` became `and`; and in the glue `&String` and `&Vec<i64>` became
`ref String` and `ref Vec[i64]`, `|&x|` lost its `&`, `Solution::`
became `Solution.`, and `source.clone()`, `pattern.clone()` and the
closing `as i64` were dropped. `(0..=m.min(i + 1)).rev()`, `f[j] +=
is_target[i]` on an `i32` that may hold `i32.MIN`, and `f[j].max(f[j -
1])` passed as written.
