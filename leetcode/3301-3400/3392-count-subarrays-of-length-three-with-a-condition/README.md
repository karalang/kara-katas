# 3392. Count Subarrays of Length Three With a Condition

Given an integer array `nums`, return the number of subarrays of length
3 in which the sum of the first and third values equals exactly half
the second.

```
nums = [1,2,1,4,1]  ->  1
nums = [1,1,1]      ->  0
```

**Constraints:** `3 <= nums.length <= 100`, `-100 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `three.kara` ★ | every run of three values from `windows(3)`, kept by `filter` when the first and third add up to exactly half the middle one, read without division as twice their sum equal to it, and counted. O(n) |
| `three_index.kara` | an indexed loop over every middle place from 1 to `n - 2`, counting the places whose two neighbours, added and doubled, come to the value there. O(n) |
| `three_zip.kara` | three iterators over the values, each started one place later than the last with `skip`, walked together by two `zip`s, the closure taking its triple as the nested pattern `((a, b), c)`. O(n) |
| `three_fold.kara` | one pass with `fold`, carrying the last two values seen as a pair of `Option`s and the count so far; each new value closes a triple once two came before it, matched with a guarded arm. O(n) |
| `three_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.windows(3).filter(..).count() as i32` on a `Vec<i32>`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (all zeros, an odd middle value with no half, negative values, and
ends whose sum is twice the middle, the condition the wrong way round),
on one line; then 100 values, the constraints' most (every value 0, 1
and 4 alternating, and random values from -2 to 2), on one line; then
2000 random arrays of 3 to 12 values from `-top` to `top`, a top of 0
to 4, folded into a sum and a checksum. `three.py` mirrors the ★ arm,
and its output is byte-identical.

```
[1, 0, 1, 0, 1, 0]
[98, 49, 7]
2000 random arrays: sum 2972, checksum 981538424
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray of length three, kept when the sum of
its first and third values equals exactly half the second, the half
taken as an `f64`. It draws 2000 random arrays of 3 to 8 values from
`-top` to `top`, a top of 0 to 4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to `n - 2` |
| P3 | the array reversed: the same answer |
| P4 | every value negated: the same answer |
| P5 | 1, 4 and 1 added at the end: an answer at least one more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 1805: checksum 695400422, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, the half taken as a float, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the ends read as twice the middle, the condition the wrong way round | P1 420, P5 1616, P6 420 |
| M2 | ★: the middle halved with integer division | P1 501, P6 501 |
| M3 | index: the last middle place left out | P1 504, P3 168, P5 1365, P6 504 |
| M4 | index: the left neighbour read for both ends | P1 481, P3 165, P6 481 |
| M5 | zip: the third iterator started one place too early | P1 1042, P2 389, P3 371, P5 2000, P6 1042 |
| M6 | zip: only the first end doubled | P1 583, P3 575, P5 1827, P6 583 |
| M7 | fold: the ends kept when doubled they reach the middle or more | P1 1363, P4 1204, P6 1363 |
| M8 | fold: a value with no triple never moved along | P1 765, P5 2000, P6 765 |
| M9 | solution: the ends' difference read for their sum | P1 489, P3 280, P5 1891, P6 489 |
| M10 | solution: the first run of three skipped | P1 500, P3 168, P6 500 |

## Benchmarks

The bench runs the ★ arm on 100 values, the constraints' most, from -4
to 4 so that triples count often, drawn once; then 800000 rounds, the
r-th setting one value afresh and answering again, in all five
languages. Every implementation prints `800000 rounds over 100 values:
sum 4193162, checksum 146277397`. Kāra and Rust take the windows of
three as the ★ arm does; Go and C walk the array by index.

BENCHTAB

## Verification

All five arms print the same output as `three.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written:
`nums.windows(3).into_iter().filter(|w| 2 * (w[0] + w[2]) == w[1]).count()`,
`for i in 1..nums.len() - 1` with three indexes, two `zip`s over
`nums.iter().skip(1)` and `skip(2)` read through `|((a, b), c)|`, and a
`fold` from `(None, None, 0)` destructured by `let (_, _, count) = ..`,
its closure a `match (first, middle)` with the arm `(Some(a), Some(b))
if 2 * (a + x) == b`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 10 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `nums.windows(3)` gained
`.into_iter()`, Kāra's `windows` returning a `Vec`; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`, `Solution::`
became `Solution.` and the closing `as i64` was dropped. `.count() as
i32` passed as written.
