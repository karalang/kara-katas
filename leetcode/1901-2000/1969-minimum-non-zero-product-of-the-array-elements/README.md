# 1969. Minimum Non-Zero Product of the Array Elements

You are given a positive integer `p`. Consider an array `nums`
(1-indexed) that consists of the integers in the inclusive range `[1,
2^p - 1]` in their binary representations. You are allowed to do the
following operation any number of times: choose two elements `x` and `y`
from `nums`, choose a bit in `x` and swap it with its corresponding bit
in `y` (the bit that is in the same position in the other integer). Find
the minimum non-zero product of `nums` after performing the above
operation any number of times. Return this product modulo `10^9 + 7`.
Note: the answer should be the minimum product before the modulo
operation is done.

```
p = 1  ->  1
p = 2  ->  6
p = 3  ->  1512
```

**Constraints:** `1 <= p <= 60`.

The arms are `fn min_non_zero_product(p: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_non_zero_product.kara` ★ | each value below the largest paired with its complement, and the bits swapped within a pair to leave 1 and `2^p - 2`; the least product is the largest value times `2^p - 2` to the power of the number of pairs, `2^(p - 1) - 1`, taken modulo the prime by squaring in a loop. O(p) |
| `min_non_zero_product_recursive.kara` | the ★ arm's product, its power taken by a recursion on half the exponent. O(p) |
| `min_non_zero_product_fermat.kara` | the ★ arm's product, its exponent first cut modulo `MOD - 1` by Fermat's little theorem, then the power taken one bit at a time from the top. O(log MOD) |
| `min_non_zero_product_squares.kara` | the exponent `2^(p - 1) - 1` read as `1 + 2 + 4 + ...`, so the power is the product of the base squared over and over, `p - 1` factors. O(p) |
| `min_non_zero_product_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `const MOD` and a `pow_mod` declared inside the method, `1i64 << p`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 6
1512`); the next two and the middle, `p` of 4, 5, 30 and 31 (`581202553
202795991 945196305 138191773`); the constraints' most, `p = 60` (`the
most: 813987236`); and every `p` from 1 to 60, folded (`every p:
checksum 346203220`). `min_non_zero_product.py` mirrors the ★ arm, and
its output is byte-identical, as is Python's exact arithmetic, its whole
integers and `pow(b, e, m)`. Python's literal reading, every spread of
each bit place's ones over the values tried, agrees for `p` up to 3.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, a `const` per arm and `1 << p` on `i64` among them. The Rust
solution takes 11 fixes by `karac fix`'s count, and its diff is: the
`pow_mod` declared inside the method lifted to the top level, and the
`const MOD` it reads with it, `1_000_000_007` as written; its `mut base`
and `mut exp` parameters made plain, with `let mut base = base;` and
`let mut exp = exp;` in the body; `struct Solution {}` added; `1i64 <<
p` to `1 << p`, whose type comes from `MOD`; and in the adapter,
`Solution::` to `Solution.` and an `as i64` on the `i32` answer, which
widens itself, dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a swap trades the bits of two values in one place, so each
place keeps its count of ones, `2^(p - 1)`, and any spread of each
place's ones over the `2^p - 1` values can be reached; every spread is
tried for `p` up to 3, and the least product that is not zero kept. It
runs every `p` the constraints allow, 1 to 60. Each arm meets six
properties on each:

| property | what it checks |
|---|---|
| P1 | the statement read literally, for `p` up to 3 |
| P2 | Python's exact answers, from its whole integers and `pow(b, e, m)`, held as a table |
| P3 | for `p` up to 22, the power multiplied in one factor at a time |
| P4 | the answer is a residue and not zero, as the prime divides neither factor |
| P5 | the base split as `2 * (2^(p - 1) - 1)`, and the two powers taken apart and multiplied |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 1,800 checks pass on every arm: `60 cases: checksum 346203220, 1800
checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`. Python gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried. One was set aside before any run as equivalent: the
Fermat arm reading only 30 bits of the exponent, which, cut below `10^9
+ 6`, never needs a 31st.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the base multiplied in on the even bits of the exponent, not the odd | P1 2, P2 59, P3 21, P5 59, P6 236 |
| M2 | ★: one pair too many in the exponent | P1 3, P2 60, P3 22, P4 1, P5 60, P6 240 |
| M3 | recursive: the half power doubled, not squared | P1 2, P2 59, P3 21, P5 59, P6 59 |
| M4 | recursive: one pair too few in the exponent | P1 2, P2 59, P3 21, P5 59, P6 59 |
| M5 | fermat: the exponent cut modulo `MOD`, not `MOD - 1` | P2 30, P5 30, P6 30 |
| M6 | fermat: only the low 29 bits of the exponent read | P2 13, P5 13, P6 13 |
| M7 | squares: one square too few | P1 2, P2 59, P3 21, P5 59, P6 59 |
| M8 | squares: the largest value squared, not `2^p - 2` | P1 2, P2 59, P3 21, P5 59, P6 59 |
| M9 | solution: the exponent halved twice a step | P1 1, P2 58, P3 20, P5 58, P6 58 |
| M10 | solution: the largest value taken one too small | P1 3, P2 60, P3 22, P4 1, P5 60, P6 60 |

## Benchmarks

The bench makes 10^6 calls of the ★ arm, each on the `p` from 1 to 60
that the checksum so far picks. Every implementation prints `1000000
calls: checksum 497472879`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.17 s against Rust's 0.20 s (0.17 s with overflow checks
on), C's 0.20 s and Go's 0.22 s; Python takes 6.9 s.
