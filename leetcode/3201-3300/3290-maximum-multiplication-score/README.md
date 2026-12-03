# 3290. Maximum Multiplication Score

You are given an integer array `a` of size 4 and another integer array
`b` of size at least 4. You need to choose 4 indices `i0`, `i1`, `i2`,
and `i3` from the array `b` such that `i0 < i1 < i2 < i3`. Your score
will be equal to the value `a[0] * b[i0] + a[1] * b[i1] + a[2] * b[i2]
+ a[3] * b[i3]`. Return the maximum score you can achieve.

```
a = [3,2,5,6], b = [2,-6,4,-5,-3,2,-7]  ->  26
a = [-1,4,5,-2], b = [-5,-1,-3,-2,-4]   ->  -1
```

**Constraints:** `a.length == 4`, `4 <= b.length <= 10^5`, `-10^5 <=
a[i], b[i] <= 10^5`.

## Approaches

A dynamic program over how many of `a` are matched and how much of `b`
is used, in four shapes.

| file | mechanism |
|---|---|
| `score.kara` ★ | five running bests, one per stage, each `b[i]` extending them from the last stage down so that it is used once. O(n) |
| `score_table.kara` | the whole `(n + 1) x 5` table, `b[i - 1]` either skipped or matched to `a[j - 1]`. O(n) |
| `score_memo.kara` | top down over (index of `b`, stage), a stage that cannot be finished with what is left of `b` giving `None`, each result remembered as an `Option[i64]`. O(n) |
| `score_split.kara` | the four picks as two pairs: the best first pair ending by each index from the left, the best last pair starting after it from the right, and the best sum over the split. O(n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: `dp[j][i]` filled a stage at a time from `i64::MIN`, each row starting at `i = j`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`b` exactly four long, every value 1, and `a` all negative
against `b` all positive), on one line; one `b` of 100000 values, the
constraints' most, from -10^5 to 10^5, against three random `a` and
the largest `a`, on one line; then 3000 random cases, `b` of 4 to 12
values, everything from -10 to 10, folded into a sum and a checksum.
`score.py` mirrors the ★ arm, and its output is byte-identical.

```
[26, -1, 20, 4, -35]
[20893942483, 20965110663, 5065777922, 39999500000]
3000 random cases: score sum 305470, checksum 186518639
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of four indices `i0 < i1 < i2 < i3` of
`b`, each scored, and the largest score. It draws 2000 random cases,
`b` of 4 to 9 values, everything from -6 to 6 so that zeros and ties
are common, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer is at least the score of `b`'s first four and at most the sum of `abs(a[j])` times the largest `abs(b[i])` |
| P3 | `a` and `b` both negated: the same answer |
| P4 | `a` and `b` both reversed: the same answer |
| P5 | `b` times 3: the answer times 3 |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, score sum 61911: checksum 225013546, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same cases, with `itertools.combinations`, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the stages taken upwards, one b used twice | P1 1738, P6 1738 |
| M2 | ★: the first stage free | P1 778, P4 1104, P6 778 |
| M3 | table: the empty match allowed only before b[0] | P1 737, P4 1192, P6 737 |
| M4 | table: a match reading the stage before from the same row | P1 1738, P6 1738 |
| M5 | memo: a match dropping the rest of the score | P1 1975, P2 677, P4 1871, P6 1975 |
| M6 | memo: the smaller of skip and take kept | P1 1693, P2 1466, P6 1693 |
| M7 | split: the first pick's best only the latest value | P1 421, P4 731, P6 421 |
| M8 | split: the last pick's best only the latest value | P1 420, P4 731, P6 420 |
| M9 | solution: b read j - 1 places early | P1 1916, P2 285, P4 1782, P6 1916 |
| M10 | solution: a skip carrying the stage before | P1 1869, P2 426, P4 1603, P6 1869 |

The split arm's first mutation was at first its left pair kept with no
running best, `left[i] = first + a[1] * b[i]`. No check failed, and
none can: the best over the split points already takes the largest
left pair, since the best right pair can only shrink as the split
moves right. It was replaced by M7.

## Benchmarks

The bench runs the ★ arm on 45 cases of `b` with 100000 values, the
constraints' most, each with its own `a`, everything from -10^5 to
10^5, all drawn before any is answered, in all five languages. Every
implementation prints `45 cases of 100000 values: score sum
891543301956, checksum 122716978`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written: an array `[0, none,
none, none, none]` updated in place under `for j in (0..4).rev()`, a
`Vec[Vec[i64]]` table, a recursive `best_from` taking its memo as `mut
ref Vec[Vec[Option[i64]]]` with `if let Some(known) = memo[i][j]` and a
`match` over the `(skip, take)` pair of `Option`s, and two running
prefix bests from either end.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 17 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `vec![vec![i64::MIN; n + 1];
5]` became `Vec.filled(5, Vec.filled(n + 1, i64.MIN))`; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, both `|&v|` lost their `&` and
`Solution::` became `Solution.`. The inclusive ranges `0..=n` and
`j..=n`, `.max(..)` on an `i64`, and `a[j - 1] as i64 * b[i - 1] as i64`
passed as written.
