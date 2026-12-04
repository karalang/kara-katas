# 3370. Smallest Number With All Set Bits

You are given a positive number `n`. Return the smallest number `x`
no less than `n` whose binary representation has only set bits.

```
n = 5   ->  7    (111)
n = 10  ->  15   (1111)
n = 3   ->  3    (11)
```

**Constraints:** `1 <= n <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `bits.kara` ★ | the numbers whose binary is all 1s are 1, 3, 7, 15, ..., each twice the last and one more; the answer is the first of them no less than `n`. O(log n) |
| `bits_width.kara` | `n`'s width in bits from `64 - n.leading_zeros()`, and the answer that many 1s: one less than the power of two just past it. O(1) |
| `bits_smear.kara` | `n`'s highest 1 smeared into every place below it, by or-ing `n` with itself shifted right by 1, 2, 4, 8 and 16, looped over an array literal. O(1) |
| `bits_search.kara` | counting up from `n` with `(n..).find(..)` until a number's binary is all 1s, which is when adding 1 carries through every bit, so `x & (x + 1)` is 0. O(n) |
| `bits_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(1 << (32 - n.leading_zeros())) - 1` on an `i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (1, 1000, the constraints' most, and 512, just past 511), on one
line; then every `n` from 1 to 1000, folded into a sum and a checksum;
then 2000 random `n` from 1 to 1000, folded the same way. `bits.py`
mirrors the ★ arm, and its output is byte-identical.

```
[7, 15, 3, 1, 1023, 1023]
every n to 1000: sum 674498, checksum 532605346
2000 random n: sum 1366896, checksum 590214363
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every number from `n` up, written out in binary by
dividing by 2, until one whose digits are all 1. It draws 2000 random
`n` from 1 to 1000, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no less than `n`, less than `2n` |
| P3 | the answer plus 1: a power of two |
| P4 | the answer asked for again: itself |
| P5 | `n + 1`: an answer no less |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 n, sum 1366896: checksum 590214363, 60000 checks over 5
arms: 0 failures` under every lane in Verification. A Python reading of
the same `n`, each number's binary read as text, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 and M9 were first "the width read one bit
short" (`64 -` made `63 -` in the width arm, `32 -` made `31 -` in the
solution). Each crashed rather than failing a property: for n of 1 the
answer becomes 0, and P4 asks the arm again with 0, whose width is then
-1, a shift by a negative amount, which both backends stop as out of
range. They were replaced by "the width read one bit long" and "two
taken off the power of two, not one".

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number all 1s passed over when it is n | P1 14, P2 14, P4 2000, P6 14 |
| M2 | ★: each step doubling without the 1 | P1 1996, P3 1996, P6 1996 |
| M3 | width: the width read one bit long | P1 2000, P2 2000, P4 2000, P6 2000 |
| M4 | width: the power of two given without the 1 taken off | P1 2000, P2 25, P3 2000, P4 2000, P6 2000 |
| M5 | smear: the shift by 1 left out | P1 1010, P3 1010, P5 73, P6 1010 |
| M6 | smear: the bits flipped, not set | P1 1975, P2 986, P3 1975, P4 1996, P5 965, P6 1975 |
| M7 | search: the count starting past n | P1 14, P2 14, P4 2000, P6 14 |
| M8 | search: a power of two taken for all 1s | P1 1996, P3 1996, P6 1996 |
| M9 | solution: two taken off the power of two, not one | P1 2000, P2 14, P3 1996, P4 4, P6 2000 |
| M10 | solution: one 1 too many | P1 2000, P2 2000, P4 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on `9 * 10^6` values of `n` from 1 to 1000,
the constraints' range, the i-th `1 + (7919i + s % 10) % 1000`, `s`
the running sum, so no answer can be worked out ahead of the one
before, in all five languages. Every implementation prints `9000000 n:
sum 6052230062, checksum 599325350`.

BENCHTAB

## Verification

All five arms print the same output as `bits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: a `while` doubling `x`,
`for shift in [1, 2, 4, 8, 16]` with `x |= x >> shift`, and `(n..).find(|x|
x & (x + 1) == 0).unwrap()` on an open range. The width arm, written
`64 - n.leading_zeros() as i64` as in Rust, where `leading_zeros`
returns a `u32`, drew the warning `redundant_cast`, Kāra's returning an
`i64` already; `karac fix` dropped the cast.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 3 fixes; a second run found nothing left. `struct Solution {}`
was added, and in the glue `Solution::` became `Solution.` and the
closing `as i64` was dropped. `(1 << (32 - n.leading_zeros())) - 1`,
returned as an `i32`, and `n as i32` passed as written.
