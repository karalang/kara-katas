# 3099. Harshad Number

An integer divisible by the **sum** of its digits is said to be a
**Harshad** number. You are given an integer `x`. Return *the sum of
the digits of* `x` *if* `x` *is a **Harshad** number, otherwise,
return* `-1`*.*

```
x = 18  ->  9
x = 23  ->  -1
```

**Constraints:** `1 <= x <= 100`.

## Approaches

Every arm finds the digit sum some way and then tests x against it; a
positive x has a positive digit sum, so the test never divides by zero.

| file | mechanism |
|---|---|
| `harshad.kara` ★ | the digits peeled off with `% 10` and `/ 10` in a `while` loop and summed. O(log x) |
| `harshad_text.kara` | x written out with `to_string()`, each character's `to_digit(10)` summed. O(log x) |
| `harshad_recursive.kara` | a recursive digit sum, the last digit plus the digit sum of the rest, and a `match` on the remainder. O(log x) |
| `harshad_powers.kara` | by place value: the powers of ten up to x from `pow` and `take_while`, each place's digit `x / place % 10` folded into the sum, the answer through `Some(..).filter(..).unwrap_or(-1)`. O(log x) |
| `harshad_solution.kara` | a Rust solution as LeetCode's Rust users write it: the digits read off `x.to_string().bytes()` as `b - b'0'` and summed into an `i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; how many of
1 to 100 are Harshad numbers, and their digit sums added; then every x
from 1 to 300000, the answers summed and a checksum. `harshad.py`
mirrors the ★ arm, and its output is byte-identical.

```
9 -1
33 Harshad numbers up to 100, digit sums adding to 205
1 to 300000: answer sum 425874, checksum 564841059
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the digit sum taken over x's decimal characters, and x
a Harshad number when some whole m from 1 to x makes m times that sum
equal to x. It draws 2000 random x from 1 to 2000, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1, or a sum between 1 and 9 per digit that divides x |
| P3 | a zero written after x: the same answer, unless x's was -1 |
| P4 | a power of ten, 1 to 10^5: 1 |
| P5 | x's digits reversed: -1 or x's own digit sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 numbers, answer sum 2757: checksum
534167548, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same numbers, `int` over the
characters of `str(x)`, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M1, M3 and M5 first left some x, 10 among them,
a digit sum of 0 (the leading digit dropped, the first character
skipped, a digit skipped) and stopped on the division by zero; they were
replaced by the three listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each digit counted one high | P1 458, P3 126, P4 2000, P5 80, P6 458 |
| M2 | ★: the quotient given, not the digit sum | P1 386, P2 324, P3 387, P4 1703, P5 237, P6 386 |
| M3 | text: the largest digit, not the sum | P1 628, P5 285, P6 628 |
| M4 | text: the division the wrong way round | P1 379, P3 8, P4 1703, P6 379 |
| M5 | recursive: the leading digit counted one high | P1 439, P4 2000, P5 58, P6 439 |
| M6 | recursive: x tested against the sum plus one | P1 400, P2 52, P4 297, P6 400 |
| M7 | powers: each place read mod 11 | P1 460, P3 113, P4 1703, P5 95, P6 460 |
| M8 | powers: no answer given as 0 | P1 1613, P2 1613, P3 452, P5 1753, P6 1613 |
| M9 | solution: the test turned round | P1 2000, P2 1613, P3 452, P4 2000, P6 2000 |
| M10 | solution: x + 1 asked about | P1 740, P2 406, P3 331, P4 2000, P5 470, P6 740 |

## Benchmarks

The statement stops at 100; the bench runs the ★ arm over every x from
1 to 8000000 in all five languages, every answer summed and folded into
the checksum. Every implementation prints `1 to 8000000: answer sum
11019856, checksum 586292570`.

BENCHTAB

## Verification

All five arms print the same output as `harshad.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The powers arm first called `10.pow(p)` with `p` an `i64` from the
range; `karac check` refused it with E0200 (a `pow` exponent is a
`u32`, as `docs/library/core-types.md` says), and `karac fix` wrote
`p as u32`. The other three arms of my own checked clean as written.
The differential first reversed x's digits with Rust's
`.collect::<String>().parse()`, written with brackets; `karac check`
refused the turbofish with E0001, and `karac fix` rewrote the line to
`i64.parse(String.from_iter(x.to_string().chars().rev()))`.

LeetCode's Rust template took 4 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `.bytes()` took `.iter()`
before `.map(..)`; in the glue `Solution::` became `Solution.` and the
`as i64` on the `i32` answer was dropped.
