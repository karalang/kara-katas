# 3281. Maximize Score of Numbers in Ranges

You are given an array of integers `start` and an integer `d`,
representing `n` intervals `[start[i], start[i] + d]`. You are asked to
choose `n` integers where the `i`-th integer must belong to the `i`-th
interval. The score of the chosen integers is defined as the minimum
absolute difference between any two integers that have been chosen.
Return the maximum possible score of the chosen integers.

```
start = [6,0,3], d = 2       ->  4
start = [2,6,13,13], d = 5   ->  5
```

**Constraints:** `2 <= start.length <= 10^5`, `0 <= start[i] <=
10^9`, `0 <= d <= 10^9`.

## Approaches

With the starts sorted, a gap `g` can be kept between neighbours
exactly when the greedy that puts each number as low as it may, at the
larger of its start and the last number plus `g`, never passes its
start plus `d`; and if `g` fits, so does every smaller gap.

| file | mechanism |
|---|---|
| `score.kara` ★ | binary search on the gap between 0 and `(last start + d - first start) / (n - 1)`, each tried by the greedy. O(n log n + n log(max)) |
| `score_gallop.kara` | galloping: the gap doubled from 1 while it fits, then the stretch between the last that fit and the first that did not halved down. O(n log n + n log(max)) |
| `score_bits.kara` | the gap built a bit at a time from `2^32` down, each bit kept when the gap with it still fits. O(n log n + 33 n) |
| `score_hull.kara` | in closed form: the greedy puts the `k`-th number at the largest `s[i] + (k - i) g`, so the answer is the floor of the least slope from a point `(i, s[i])` to a point `(k, s[k] + d)`, `i < k`; for each `k`, the tangent from `(k, s[k] + d)` to the upper hull of the points before it, found by binary search on the hull with cross products. O(n log n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: binary search on the gap with a `check` closure over the sorted starts, starting from `i64::MIN`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (equal starts with `d = 0`, equal starts with room to spread, and
two starts `10^9` apart with `d = 10^9`), on one line; 100000 starts
below `2^30`, the constraints' most, with `d = 0`, `10^9` and 12345, on
one line; then 2000 random arrays of 2 to 10 starts from 0 to 20 with
`d` from 0 to 10, folded into a sum and a checksum. `score.py` mirrors
the ★ arm, and its output is byte-identical.

```
[4, 5, 0, 5, 2000000000]
0 20737 2414
2000 random arrays: score sum 8014, checksum 684914030
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of choosing one number from each `[start[i],
start[i] + d]`, as an odometer over the offsets, each scored by the
least distance between two of them, and the largest score. It draws
2000 random arrays of 2 to 5 starts from 0 to 8 with `d` from 0 to 3, so
that ranges overlap, all before any arm answers.

| | property |
|---|---|
| P1 | the score is the literal reading's |
| P2 | the score lies between 0 and `(largest start + d - smallest start) / (n - 1)` |
| P3 | the starts in reverse order: the same score |
| P4 | every start moved up by 7: the same score |
| P5 | `d` one larger: a score no smaller |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, score sum 4753: checksum 662572664, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, with `itertools.product` over every
choice, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the top of each range never used | P1 1356, P6 1356 |
| M2 | ★: the upper bound divided by n, not n - 1 | P1 1052, P6 1052 |
| M3 | gallop: a gap that fits taken as the first that does not | P1 500, P6 500 |
| M4 | gallop: 0 returned unless a gap of 2 fits | P1 586, P6 586 |
| M5 | bits: the lowest bit never tried | P1 1005, P6 1005 |
| M6 | bits: each range one longer at the top | P1 1343, P2 869, P6 1343 |
| M7 | hull: the slope taken to the hull's last vertex only | P1 123, P6 123 |
| M8 | hull: the first bound over n, not n - 1 | P1 1052, P6 1052 |
| M9 | solution: each number placed at its start | P1 633, P2 529, P6 633 |
| M10 | solution: d left out of the upper bound | P1 406, P6 406 |

## Benchmarks

The bench runs the ★ arm on 20 arrays of 100000 starts below `2^30`,
the constraints' most, each with a `d` below `2^30`, all drawn before
any is answered, in all five languages. Each language sorts a copy of
the starts, as the Kāra arm does; C sorts with `qsort`. Every
implementation prints `20 arrays of 100000 starts: score sum 299719,
checksum 215142148`.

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

All four arms of my own checked clean as written: `for here in
start.iter().skip(1)` with `max(here, last + gap)` on the borrowed
items; `score | 1 << bit` with `|` binding looser than `<<`; points as
`(i64, i64)` tuples read with `.0` and `.1`, a cross product over three
of them, and `let (t, b) = (..)` destructuring; and `hull[hull.len() -
2]` inside a `while` condition joined with `and`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 21 fixes; a second run found nothing left. `struct Solution {}`
was added; the parameter `mut start: Vec<i32>` became `start: own
Vec[i32]` with `let mut start = start;` as the body's first line; the
closure lost its `-> bool`; `i64::MIN` became `i64.MIN`; `for &st` lost
its `&`; `std::cmp::max` became `max`; `let (mut l, mut r)` became `let
mut (l, r)`, with the `0` written `0i32`; the casts `(mi as i64)` and
`mi as i64` went, an `i32` widening to `i64` implicitly; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&v|` lost its `&`, `Solution::`
became `Solution.` and the closing `as i64` went. The closure capturing
the sorted `start` and called inside the `while`, `i64.MIN + mi`, and
`start[start.len() - 1] - start[0] + d` in `i32` passed as written.
