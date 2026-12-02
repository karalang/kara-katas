# 3125. Maximum Number That Makes Result of Bitwise AND Zero

Given an integer `n`, return the **maximum** integer `x` such that
`x <= n`, and the bitwise AND of all the numbers in the range `[x, n]`
is 0.

```
n = 7   ->  3
n = 9   ->  7
n = 17  ->  15
```

**Constraints:** `1 <= n <= 10^15`.

## Approaches

Every number from the highest power of two in `n` up to `n` has that
bit set, so the AND is not zero until the range takes in the power
less one, whose AND with the power is zero. The answer is that power
less one.

| file | mechanism |
|---|---|
| `bits.kara` ★ | the power read off `n.leading_zeros()` as `1 << (63 - zeros)`, less one. O(1) |
| `bits_double.kara` | the power found by doubling from 1 while the next one still fits. O(log n) |
| `bits_strip.kara` | `n`'s set bits cleared from the lowest up with `x & (x - 1)` until one is left. O(log n) |
| `bits_smear.kara` | the highest bit smeared into every lower one with six shifts and ORs; the smear shifted right once is the answer. O(1) |
| `bits_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(1i64 << (63 - n.leading_zeros())) - 1`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; every
`n` from 1 to 100000, folded into a checksum; then 200000 random `n`,
each four 15-bit draws cut below 10^15 shifted right by 0 to 49, folded
into a checksum. `bits.py` mirrors the ★ arm, and its output is
byte-identical.

```
3 7 15
n from 1 to 100000: checksum 590505317
200000 random n: checksum 396859131
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `x` walks down from `n`, the AND of `x..=n` kept as it
goes, and the first `x` at which it is zero is the largest. It draws
2000 random `n` of 1 to 12 bits, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | below `n`, at least 0, and one less than a power of two |
| P3 | for `2n` the answer is twice it plus one |
| P4 | the AND from one above it up to `n` is not zero |
| P5 | for `n + 1` the answer is no smaller |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 numbers, answer sum 462000: checksum
705971525, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same numbers, the largest
`x` whose `reduce` of AND over `range(x, n + 1)` is zero, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the power taken one bit too high | P1 2000, P2 2000, P6 2000 |
| M2 | ★: the power itself returned | P1 2000, P2 2000, P3 2000, P6 2000 |
| M3 | double: doubling while the power is below n | P1 308, P3 174, P4 308, P6 308 |
| M4 | double: half the power returned | P1 1571, P2 1571, P3 1826, P4 1571, P6 1571 |
| M5 | strip: the highest bit cleared instead of the lowest | P1 1518, P2 426, P4 1518, P5 720, P6 1518 |
| M6 | strip: n itself kept when it is a power of two | P1 482, P2 482, P3 482, P5 308, P6 482 |
| M7 | smear: the smear stopped after four places | P1 139, P2 139, P3 55, P4 139, P5 11, P6 139 |
| M8 | smear: the smeared value not shifted down | P1 2000, P2 2000, P6 2000 |
| M9 | solution: an odd n answered one lower | P1 1032, P2 941, P3 1032, P4 858, P5 968, P6 1032 |
| M10 | solution: the answer one larger | P1 2000, P2 2000, P3 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 2000000 numbers of 1 to 60 bits, drawn
first, answered 5 rounds over, in all five languages, every answer
folded into the checksum. C takes the leading zeros from
`__builtin_clzll`, Go from `math/bits.LeadingZeros64`, Python from
`int.bit_length`. Every implementation prints `2000000 numbers, 5
rounds: checksum 257233162`.

BENCHTAB

## Verification

All five arms print the same output as `bits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written. The differential's
literal reading first kept its running AND in a variable named `and`,
a reserved word in Kāra; `karac check` names it with
E_RESERVED_KEYWORD and offers `r#and`, and it was renamed `running`.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 3 fixes; a second run found nothing left. `struct
Solution {}` was added, the `1i64` suffix was dropped from the shifted
one, and `Solution::` became `Solution.`.
