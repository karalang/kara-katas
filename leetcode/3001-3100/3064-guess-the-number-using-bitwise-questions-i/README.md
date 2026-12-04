# 3064. Guess the Number Using Bitwise Questions I

There is a number `n` that you have to find. There is also a pre-defined
API `int commonSetBits(int num)`, which returns the number of bits where
both `n` and `num` are 1 in that position of their binary
representation. In other words, it returns the number of set bits in
`n & num`, where `&` is the bitwise AND operator. Return the number
`n`.

```
n = 31  ->  31
n = 33  ->  33
```

**Constraints:** `1 <= n <= 2^30 - 1`, `0 <= num <= 2^30 - 1`. If you
ask for some `num` out of the given range, the output wouldn't be
reliable.

## Approaches

The API is a `shared struct Problem` with LeetCode's `i32` method
`common_set_bits`, which also counts the questions and notes any `num`
outside `[0, 2^30 - 1]`; every arm's `find_number` takes it as a plain
parameter.

| file | mechanism |
|---|---|
| `number.kara` ★ | one question per bit, `1 << i` for `i` from 0 to 29: the answer is 1 exactly when `n` has bit `i`. 30 questions |
| `number_complement.kara` | one question with every bit, which counts `n`'s bits, then one with all but bit `i` for each `i`: the count drops exactly when `n` has bit `i`. 31 questions |
| `number_fold.kara` | the 30 single-bit questions as one iterator chain, each answer shifted back into its place and the places summed. 30 questions |
| `number_halves.kara` | a run of bits asked at once: a run sharing no bit with `n`, or with every bit in `n`, is settled, and any other is split in two. Fewer than 30 questions for a sparse or dense `n`, about 60 at worst |
| `number_solution.kara` | a Rust solution as LeetCode's Rust users write it, each bit asked once, with the API passed in as `problem: &Problem` instead of LeetCode's global `unsafe fn commonSetBits`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the hidden number itself, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and four more
(1, 2^29, 2^30 - 1 and an alternating pattern), on one line; then 20000
random numbers whose bits are set one time in four up to three times in
four, folded into a sum and a checksum, with how many were found wrong
and whether any question left the range. `number.py` mirrors the ★
arm, and its output is byte-identical.

```
31 33 1 536870912 1073741823 715827882
20000 random numbers: sum 10754846825907, checksum 457499612, wrong 0, any question out of range: false
```

## Differential

`differential.kara` holds copies of the five arms and checks them
against the hidden number itself, through a judge that answers as the
statement says and counts the questions. It draws 2000 numbers from 1 to
2^30 - 1: 1, 2^30 - 1, every single bit, and random ones whose bits are
set one time in eight up to seven times in eight, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the hidden number |
| P2 | at most 61 questions |
| P3 | every question in `[0, 2^30 - 1]` |
| P4 | a fresh judge for the same number: the same answer, the same count |
| P5 | the number's complement below 2^30: the answer's complement |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 numbers, 310386 questions: checksum 247004642, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same numbers, with each arm's question count
worked out on its own, gives the same total and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the top bit never asked | P1 1041, P5 1995, P6 1041 |
| M2 | ★: each bit found set one place too high | P1 2000, P5 1995, P6 2000 |
| M3 | complement: a count that stays the same taken as a set bit | P1 1995, P5 1995, P6 1995 |
| M4 | complement: the full mask one bit short | P1 1041, P5 1995, P6 1041 |
| M5 | fold: each answer shifted one place too far | P1 2000, P5 1995, P6 2000 |
| M6 | fold: bit 0 never asked | P1 986, P5 1995, P6 986 |
| M7 | halves: a run sharing no bit with n taken as all set | P1 1995, P5 1995, P6 1995 |
| M8 | halves: the two halves joined with and, not or | P1 1995, P5 1995, P6 1995 |
| M9 | solution: bit 0 never asked | P1 986, P5 1995, P6 986 |
| M10 | solution: each set bit counted as 1, not placed | P1 1998, P5 1995, P6 1998 |

## Benchmarks

The bench runs the ★ arm on 700000 hidden numbers from 1 to 2^30 - 1,
all drawn before any is found, each with a judge of its own, in all
five languages. Every implementation prints `700000 numbers, 21000000
questions: sum 375565923228350, checksum 57439388`.

BENCHTAB

## Verification

All five arms print the same output as `number.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`9445f6eb0`.

## Writing it

The kata waited on the harness. Its list of fixed numbers, `let fixed:
Vec[i32] = [31, 33, 1, 1 << 29, (1 << 30) - 1, 715827882];`, was refused
E0200 (an implicit `i64` to `i32` narrowing) at the two elements that
are expressions rather than bare literals, with no machine fix, while
`let a: i32 = 1 << 29;` and a list of bare literals passed. That was
filed as kara B-2026-12-03-56 and fixed at `3a6f8afa59`; the harness
keeps the line as first written. The same arithmetic inside a tuple
element, `[(2 + 3, 1 << 4)]` into a `Vec[(u8, i32)]`, is still refused:
that remainder is kara B-2026-12-03-57, open.

The four arms of my own check clean: `problem.common_set_bits(..)` on
the `shared struct` judge taken as a plain parameter, a recursive
`bits_in` that splits a run of bits, `n = n | (1 << i)` on an `i32`, and
`(0..30).map(..).sum()` into an `i32`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 4 fixes; a second run found nothing left. `struct Solution {}`
was added; `problem: &Problem` became `problem: ref Problem`; and in the
glue `Solution::` became `Solution.` and the `&` on `&problem` was
dropped. The `n |= 1 << i` on an `i32` and `for i in 0..30` passed as
written.
