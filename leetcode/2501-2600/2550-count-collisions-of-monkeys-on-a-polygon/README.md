# 2550. Count Collisions of Monkeys on a Polygon

There is a regular convex polygon with `n` vertices, labelled `0` to
`n - 1` in clockwise order, and each vertex has **exactly one monkey**.

Simultaneously, each monkey moves to a neighbouring vertex. A
**collision** happens if at least two monkeys reside on the same vertex
after the movement or intersect on an edge.

Return the number of ways the monkeys can move so that at least **one
collision** happens. Since the answer may be very large, return it
modulo `10^9 + 7`.

```
n = 3  ->  6     8 ways, 2 without a collision (all clockwise, all anticlockwise)
n = 4  ->  14    16 ways, the same 2 without
```

**Constraints:** `3 <= n <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `monkeys.kara` ★ | each monkey has 2 moves, `2^n` ways; none collide only when all turn the same way, since any other choice has a monkey moving into one moving against it, on a vertex or an edge. So `2^n - 2`, by square-and-multiply modulo 10^9 + 7 from the lowest bit of `n`. O(log n) |
| `monkeys_bits.kara` | the power from the highest bit down: each bit of `n` squares what has been built and a set bit doubles it, reading `n` like a binary number. O(log n) |
| `monkeys_naive.kara` | the ways counted one monkey at a time, each doubling the count, and the two safe moves taken away at the end. O(n) |
| `monkeys_rec.kara` | recursion: `2^n` is the square of `2^(n / 2)`, doubled again for an odd `n`; the 2 taken away with `rem_euclid`. As deep as `n` has bits |
| `monkeys_iter.kara` | iterators: the repeated squares 2, 4, 16, ... as `successors`, `zip`ped with the bit positions, those under a set bit of `n` multiplied in a `fold`. O(log n) |
| `monkeys_solution.kara` | LeetCode's Rust template: an `i32` in and out, and a `pow_mod` helper in `u64` that halves the exponent with `>>=`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and four
more (5, 30, 64 and 10^5); then 2000 random `n` from 3 to 10^4 and 20
from 3 to 10^6, as a total and a checksum. The harness stops at 10^6
because the naive arm counts every monkey: at the constraint's 10^9 it
would loop 10^9 times. `monkeys.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every one of the `2^n`
moves made for each `n` from 3 to 16, and against Python's three-argument
`pow` for every `n` to 5000 and at 10^9 - 1 and 10^9, and agreed with
both on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written.

The template wrote `struct Solution;`, a helper `fn pow_mod(mut base:
u64, mut exp: u64, m: u64)`, `Self::pow_mod` and a
`Solution::monkey_move` call. `check` reports those 5 errors (one for
each `mut` parameter) and `karac fix` carries the arm in one call,
reporting 7 edits: the struct, each `mut` parameter rebound in the body
(`let mut base = base;`), `Self::` and `Solution::` written with a `.`,
and the adapter's `as i64` dropped, since the `i32` widens on its own.
The `1u64` suffix, the `1_000_000_007` separators, the local `const`,
`exp & 1` and `exp >>= 1` stand as written. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every one of the `2^n` moves made, as a destination for each
monkey, and counted when two land on one vertex or two swap across an
edge. It checks 400 random `n` from 3 to 12, each with a random `m` from
3 to 10^4; all are drawn before any arm answers. The properties ask the
arms at `n + 1`, `2n`, `3n` and `n + m`, so they reach past what the
literal answer can.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | `n + 1`: twice the answer and 2 more, modulo 10^9 + 7 |
| P3 | `2n`: the answer plus 2, squared, less 2 |
| P4 | `n + m`: the answer plus 2 times `m`'s answer plus 2, less 2 |
| P5 | `3n`: the answer plus 2, cubed, less 2 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 302208: checksum 485766805,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python enumeration of the moves. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the base never squared | P1 364, P2 109, P3 400, P4 272, P5 400, P6 364 |
| M3 | ★: the bits read by threes | P1 364, P2 236, P3 356, P4 336, P5 269, P6 364 |
| M5 | ★: a modulus one less | P4 391, P5 113 |
| M6 | bits: the low bit not read | P1 400, P2 207, P3 193, P4 102, P5 193, P6 400 |
| M8 | bits: the bits read low first | P1 400, P2 400, P3 400, P4 279, P5 400, P6 400 |
| M9 | bits: the bits below 8 only | P4 10 |
| M12 | naive: three ways a monkey | P1 400, P2 400, P6 400 |
| M13 | naive: the moves added, not multiplied | P1 400, P2 400, P3 400, P4 400, P5 400, P6 400 |
| M14 | naive: the ways never reduced | P4 1, P5 70 |
| M16 | rec: an odd n doubled only below 64 | P4 392 |
| M17 | rec: the base case 2 | P1 400, P2 75, P4 400, P5 400, P6 400 |
| M18 | rec: the half not squared | P1 320, P2 193, P3 400, P4 400, P5 400, P6 320 |
| M21 | iter: the bits below 10 only | P4 2 |
| M22 | iter: the squares by a modulus one less | P4 96, P5 70 |
| M25 | iter: the fold from 2 | P1 400, P3 400, P4 400, P5 400, P6 400 |
| M26 | solution: the exponent halved twice | P1 400, P2 123, P3 328, P4 216, P5 400, P6 400 |
| M30 | solution: the answer cut to 20 bits | P3 70, P4 398, P5 235 |

P4 kills sixteen of the seventeen, P5 thirteen, P1 and P6 ten each, and
P2 and P3 nine each. Seven are killed by the properties alone, since
they change nothing below 2^12 (a modulus wrong only past it, a bit
dropped only from bit 8 up): the arms at `n + m`, up to 10^4 + 12, and
at `3n` see them where the literal answer cannot. Some survive most of
P4 because both of its sides go wrong alike. The bits arm's bits below
8 and the iter arm's bits below 10 (M9, M21) drop the same high bits
from `n + m` and from `m`, and the two agree unless adding `n` carries
into a dropped bit, which 10 and 2 cases do. The naive arm's count kept
modulo 2^32 (M14) reaches 0 at 2^32 and up, so both sides read 0 when
`m` is 32 or more; one case has a smaller `m`, and `3n` of 30 or more
catches the rest.

Four of the thirty-one first edits were replaced, none for crashing or
surviving: all thirty-one were killed, but too many fail on every check
alike (`2^n` read wrong everywhere fails all six on all 400 cases) to
keep three of a kind for each arm. The rec arm's odd `n` not doubled and
even `n` doubled, and the iter arm's squares from 4 and clear bits
taken, became edits that break only large powers (M16, M21, M22) and
the rec arm's recursion ending at 1 with 1 (M19, which still fails as
M17).

Fourteen are not kept, and none survives: every one fails exactly as
another edit. Seven fail every check on every case, as M13: the ★ arm's
1 taken away (M2), the bits arm's nothing taken away (M10), the naive
arm's safe moves counted (M15), the rec arm's 4 taken away (M20) and
two more; the ★ arm's power from 3, the bits arm's set bit trebling and
the template's power of 4 (M4, M7, M31) as M12; the naive arm's monkey
fewer and the template's result from 2 and `n` read as `n - 1` (M11,
M27, M28) as M25; the iter arm's squares doubled (M24) as M1; the iter
arm's bits shifted by one and the template's odd test on bit 2 (M23,
M29) as M6; and M19 as M17.

## Verification

Every arm prints the same output as `monkeys.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.4 s, the naive arm 2.1 s, and the
differential 7.6 s; under `karac __mir-llvm-asan` the arms take 0.3 to
0.4 s and the naive arm 1.1 s.

## Benchmarks

The bench builds 10^5 values of `n` from 3 to 10^9 once from its own
generator, then makes 10 passes. Each pass asks every value, starting at
an offset the checksum so far picks, and folds each answer plus the pass
into the checksum. The bench uses the ★ arm in all five languages, and
the checksum was also checked against Python's three-argument `pow`.
Every implementation prints `10 passes over 100000 values of n:
checksum 844342288`.

BENCHTAB
