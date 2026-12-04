# 3345. Smallest Divisible Digit Product I

You are given two integers `n` and `t`. Return the smallest number
greater than or equal to `n` whose digits' product is divisible by `t`.

```
n = 10, t = 2  ->  10   (product 0)
n = 15, t = 3  ->  16   (product 6)
```

**Constraints:** `1 <= n <= 100`, `1 <= t <= 10`.

A number with a 0 among its digits has product 0, which every `t`
divides, so the search never passes the next multiple of 10.

## Approaches

| file | mechanism |
|---|---|
| `divisible.kara` ★ | counting up from `n`, each number's digits peeled off with `% 10` and `/ 10` in a `while` loop and multiplied; the first whose product `t` divides is the answer. O(log n) per number tried |
| `divisible_text.kara` | as text: each number written out with `to_string`, its product a `fold` over its `chars` read back with `to_digit`, in a `loop` that ends with `break x`. O(log n) per number tried |
| `divisible_find.kara` | an iterator: `(n..).find(..)` over the unbounded range, the digits drawn by `successors` dividing by 10 and multiplied with `product()`. O(log n) per number tried |
| `divisible_climb.kara` | recursion twice over: the product is the last digit times the product of the rest, and the answer from `n` is `n` or the answer from `n + 1`, each an `if` expression. O(log n) per number tried |
| `divisible_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(n..).find(\|&x\| ..)` over `i32`s, the closure's body a block that multiplies the digits in a `while` loop, and `.unwrap()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (a number already divisible, `t` of 1, the constraints' most, 100
and 10, and a 9 that has to wait for 10), on one line; then every `n`
from 1 to 100 with every `t` from 1 to 10, the constraints whole,
folded into a sum and a checksum; then the answers for `n` from 1 to
100 with `t` of 7. `divisible.py` mirrors the ★ arm, and its output is
byte-identical.

```
[10, 16, 24, 37, 100, 10]
every n to 100, every t to 10: sum 51983, checksum 519438847
7 7 7 7 7 7 7 10 10 10 17 17 17 17 17 17 17 20 20 20 27 27 27 27 27 27 27 30 30 30 37 37 37 37 37 37 37 40 40 40 47 47 47 47 47 47 47 50 50 50 57 57 57 57 57 57 57 60 60 60 67 67 67 67 67 67 67 70 70 70 71 72 73 74 75 76 77 78 79 80 87 87 87 87 87 87 87 90 90 90 97 97 97 97 97 97 97 100 100 100
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every number from `n` to `n + 100` written out, its
digits' product taken from the text, those whose product `t` divides
kept in a `Vec`, and the smallest of them. It draws 2000 random pairs,
`n` from 1 to 100 and `t` from 1 to 10, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least `n`, at most `n` rounded up to a multiple of 10, and its digits' product divisible by `t` |
| P3 | `t` made 1: `n` |
| P4 | `n` made the answer: the same answer |
| P5 | `n` one higher: no smaller, and the same unless `n` was the answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 pairs, sum 102908: checksum 301089206, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same pairs, `min` over the range with `math.prod` of the
digits of `str(x)`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the top digit left out of the product | P1 477, P6 477 |
| M2 | ★: the search starting one past `n` | P1 906, P2 229, P3 2000, P4 2000, P5 923, P6 906 |
| M3 | text: the product started at 0 | P1 1094, P2 1094, P6 1094 |
| M4 | text: a product that `t` divides passed over when it is 0 | P1 543, P2 543, P3 229, P6 543 |
| M5 | find: the last digit dropped from the product | P1 1441, P2 1123, P6 1441 |
| M6 | find: the search starting at `n - 1` | P1 924, P2 924, P3 2000, P4 503, P5 924, P6 924 |
| M7 | climb: a one-digit number's product taken as 1 | P1 477, P6 477 |
| M8 | climb: the climb taking two steps at a time | P1 673, P2 451, P5 1094, P6 673 |
| M9 | solution: the product's digits read with `% 9` | P1 1204, P2 1109, P6 1204 |
| M10 | solution: divisibility by `t + 1` | P1 1349, P2 886, P3 612, P6 1349 |

## Benchmarks

The bench runs the ★ arm on every `n` from 1 to 1000000 with every `t`
from 1 to 10, ten million searches, past the constraints' `n` of 100 so
the work is measurable, in all five languages. Every implementation
prints `every n to 1000000, every t to 10: sum 5000008467941, checksum
651372433`.

BENCHTAB

## Verification

All five arms print the same output as `divisible.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★, find and climb arms checked clean as written: a helper with two
`while`-loop locals, the unbounded range `(n..)` with `find` and
`unwrap`, `successors(Some(x), |rest| if rest >= 10 { Some(rest / 10) }
else { None })` with `.map(..).product()` into an `i64` return, and a
function whose whole body is `if product(n) % t == 0 { n } else {
smallest_number(n + 1, t) }`. The text arm took one machine fix: `acc *
ch.to_digit(10).unwrap() as i64` in the `fold` drew the `lossless_cast`
warning, the `u32` widening to the `i64` accumulator on its own, and
`karac fix` dropped the cast; `break x` out of a `loop` as the
function's value passed. In the differential, `product *=
ch.to_digit(10).unwrap()` into an `i64` and `.product()` of `u32`
digits returned as `i64` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 4 fixes; a second run found nothing left. `struct Solution {}`
was added; `|&x|` lost its `&`; and in the glue `Solution::` became
`Solution.` and the closing `as i64` was dropped. `(n..).find(..)` over
`i32`, a closure whose body is a block with two `let mut` and a `while`,
and `n as i32` in the glue passed as written.
