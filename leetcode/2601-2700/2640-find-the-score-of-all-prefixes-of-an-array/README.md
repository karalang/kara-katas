# 2640. Find the Score of All Prefixes of an Array

The conversion array `conver` of an array `arr` is defined by
`conver[i] = arr[i] + max(arr[0..i])`, where `max(arr[0..i])` is the
largest `arr[j]` over `0 <= j <= i`. The score of an array is the sum of
its conversion array. Given a 0-indexed integer array `nums` of length
`n`, return an array `ans` of length `n` where `ans[i]` is the score of
the prefix `nums[0..i]`.

```
nums = [2,3,7,5,10]     ->  [4,10,24,36,56]
nums = [1,1,2,4,8,16]   ->  [2,4,8,16,32,64]
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | one walk keeps the largest number so far and the score so far: each number adds itself and that largest, and the score is recorded. O(n) |
| `score_passes.kara` | two passes over arrays: the conversion array first, from a prefix maximum, and then its prefix sums. O(n) |
| `score_naive.kara` | each prefix scored from scratch: its conversion array built anew and summed. O(n^2) |
| `score_rec.kara` | recursion: a call scores the prefix ending at i from the largest number and the score before it, records it, and recurses on i + 1. Depth: n |
| `score_iter.kara` | iterators: `scan` carries the largest number so far and the score so far through the numbers, yielding each prefix's score, and `collect` gathers them |
| `score_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `Vec<i64>` out, `Vec::with_capacity`, `i32::MIN` to start the maximum, `for &x in &nums`, and `x as i64` widening each number; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one number, a falling run, a rising run, and the largest numbers
allowed), then 2000 random arrays of 1 to 10 numbers up to 100 and 3 of
1000 numbers up to 1000000000, as a total of the scores and a checksum.
`score.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that builds every prefix's
conversion array from `max` over a slice, on 5000 random arrays of 1 to
12 numbers up to 3, 100 or 10^9, and the two agreed on all of them.

## Check and fix

The iter arm was first written with Rust's `scan`, whose closure takes
the state by reference and writes it in place: `let (largest, score) =
*state;` and `*state = (largest, score); Some(score)`. `check` reports it
(E0200: Kāra's `scan` closure takes the state by value and returns
`Some((next_state, item))`) and `karac fix` rewrites the closure in one
call: the `*` leaves the read, the write becomes `let state = (largest,
score);`, and the closure returns `Some((state, score))`. `check`
flagged none of the other four Kāra arms.

The template wrote `Vec<i32>` and `Vec<i64>`, `Vec::with_capacity`,
`i32::MIN`, `for &x in &nums`, `struct Solution;`, a `Solution::` call
and a `|&x|` closure. `check` reports 9 errors and `karac fix` carries
the arm in one call, reporting 11 edits: the generic brackets, the
struct and the `::` paths take Kāra's spelling, `&nums` becomes the
borrow `ref nums`, and the `&` leaves the patterns. The casts stand. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each prefix, its conversion array, each element its
number plus the largest of the numbers up to it, and the sum of that
array. It checks 400 random arrays of 1 to 10 numbers up to 50, all
drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every number doubled: every score doubled |
| P3 | every number raised by 5: the score of the first i + 1 raised by 10 (i + 1) |
| P4 | a 1 placed at the end: the answer with one more score, the last plus 1 plus the largest number |
| P5 | the first half (rounded up) alone: the answer's first half |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 546322: checksum 489666780,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the first number never the largest | P1 400, P3 400, P4 103, P6 400 |
| M4 | ★: the largest kept at the first number | P1 294, P4 294, P6 294 |
| M6 | ★: the largest starting at 50 | P1 393, P2 393, P3 393, P4 356, P6 393 |
| M8 | passes: each score two conversions | P1 334, P3 334, P4 356, P6 334 |
| M10 | passes: the conversion of the next number | P1 356, P4 390, P5 328, P6 356 |
| M11 | passes: the largest of the whole array | P1 294, P5 127, P6 294 |
| M12 | naive: each prefix one shorter | P1 400, P3 400, P4 389, P6 400 |
| M14 | naive: each score started at its index | P1 356, P2 356, P4 400, P6 356 |
| M15 | naive: the largest seeded by the last number | P1 197, P4 197, P5 234, P6 197 |
| M18 | rec: the score not passed on | P1 356, P3 356, P4 400, P6 356 |
| M19 | rec: the largest from the number before | P1 356, P4 389, P5 329, P6 356 |
| M21 | rec: the start at 1 and 1 | P1 400, P2 400, P6 400 |
| M22 | iter: the largest reset each step | P1 329, P4 399, P6 329 |
| M23 | iter: the largest starting at 25 | P1 226, P2 226, P3 226, P4 33, P6 226 |
| M24 | iter: the smallest so far | P1 400, P3 400, P4 400, P6 400 |
| M27 | solution: the largest taken after the sum | P1 400, P3 400, P6 400 |
| M29 | solution: the largest capped at 40 | P1 268, P2 379, P3 313, P4 268, P6 268 |

P1 and P6 kill all seventeen, P4 fourteen, P3 nine, P2 five and P5
four.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Thirteen fail with the same counts as a kept edit, because the same
slip fails alike in every arm: the largest taken after the number, or
the first score left 0 (M1, M7, as M27); each score recorded before it
grows (M3, M26, as M12); each conversion alone, not summed (M5, as
M18); each number's conversion made from it alone, the largest left
out or counted in its place (M13, M16, M17, M20, M25, as M22); the
smallest so far from 0 (M28, as M24); and every score one higher, or one
more at every new largest (M30, M31, as M21). The last, the smallest so far in
the passes arm (M9), fails in a way of its own but would leave that arm
with four.

Three edits were replaced before the final run because they failed
with the same counts as another, which would have left their arm
without its share of distinct ones: the number counted twice in the ★
arm and the latest number as the largest in the template arm (both as
M22), and each score less its number in the template arm (as M12).
Their places went to M2, M29 and M30.

## Verification

Every arm prints the same output as `score.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing
on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 1.0 s under every lane (compile included where there is one),
and the differential 0.50 to 0.67 s.

## Benchmarks

The bench builds 100000 numbers up to 1000000 once from its own
generator, then makes 3000 passes, each giving 100 places the generator
picks a new number and asking for the scores, and folds their total
plus the pass into the checksum. It uses the ★ arm's one walk in all
five languages, each pass returning a new array. Every implementation
prints `3000 passes over 100000 numbers: checksum 374567101`, under
both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
