# 2939. Maximum Xor Product

Given three integers `a`, `b`, and `n`, return *the **maximum value** of*
`(a XOR x) * (b XOR x)` *where* `0 <= x < 2^n`.

Since the answer may be too large, return it **modulo** `10^9 + 7`.

Note that `XOR` is the bitwise XOR operation.

```
a = 12, b = 5, n = 4  ->  98   (x = 2: 14 * 7)
a = 6,  b = 7, n = 5  ->  930  (x = 25: 31 * 30)
a = 1,  b = 6, n = 3  ->  12   (x = 5: 4 * 3)
```

**Constraints:** `0 <= a, b < 2^50`; `0 <= n <= 50`.

`x` reaches only the low `n` bits. Where `a` and `b` agree on one of
them, setting it in both adds to both factors. Where they differ,
exactly one factor gets the 1 whatever `x` is, so the factors' sum is
fixed, and their product is largest when they are closest. The factors
stay below 2^50, but their product does not fit an `i64`: each is
reduced first.

## Approaches

| file | mechanism |
|---|---|
| `xor.kara` ★ | `x` built highest bit first: a shared bit set to 1 in both factors, a differing bit given to the factor that is smaller on the bits above it. O(n) |
| `xor_masks.kara` | in closed form with masks and `~`: the shared low bits set in both; if the bits above `n` already differ, every differing low bit goes to the smaller factor, and if not, the highest, found by `leading_zeros`, goes to one and the rest to the other. O(1) words |
| `xor_wide.kara` | the candidates compared exactly: the differing low bits all to `a`, all to `b`, or the highest to one and the rest to the other, the four products compared as `i128`, wide enough for 2^100, and the largest reduced. O(n) |
| `xor_gap.kara` | by the sum and the gap: `A * B = (s^2 - (A - B)^2) / 4` with the sum `s` fixed, so the gap is driven towards 0, each differing bit, highest first, added to a negative gap and taken off any other; then `A = (s + gap) / 2`. O(n) |
| `xor_solution.kara` | a Rust solution as LeetCode's Rust users write it: the factors' bits above `n` kept by `(a >> n) << n`, then each low bit set in both or in the smaller factor so far, with a `const MOD: i64` inside the function and an `i32` `n`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; LeetCode's
largest, both numbers 0 with `n = 50`, one all ones below 2^50 and the
other 0 with `n = 50`, and both all ones with `n = 0`; then a checksum
over 30000 random triples, `a` and `b` below 2^3, 2^20 or 2^50 and `n`
from 0 to 50. `xor.py` mirrors the ★ arm and its output is
byte-identical; it agrees with every `x` tried over 3000 small triples.

```
98 930 12
178448631 544612161 178448631
30000 random triples: checksum 13393840
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every `x` from 0 to 2^n - 1 tried and the largest
product kept, then taken modulo 10^9 + 7. It draws 1500 random triples,
`a` and `b` below 2^3 or 2^10 and `n` from 0 to 8, all before any arm
answers. Every product stays below the modulus, so the properties
compare answers as numbers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `a` and `b` swapped: the same answer |
| P3 | both XORed with the same `y` below 2^n: the same answer |
| P4 | `n` one larger: an answer no smaller |
| P5 | the answer is at least `a * b` and at most the square of the largest number as wide as `a`, `b` and 2^n - 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 triples: checksum 753206081, 45000 checks
over 5 arms: 0 failures` under every lane in Verification, and a Python
search over the same triples gives the same checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a differing bit given to the larger factor | P1 862, P4 216, P5 253, P6 862 |
| M2 | ★: a shared bit cleared in both | P1 1177, P4 236, P5 699, P6 1177 |
| M3 | masks: the differing bits all to the larger factor | P1 570, P4 216, P5 229, P6 570 |
| M4 | masks: the factors' order read backwards | P1 570, P4 216, P5 229, P6 570 |
| M5 | wide: the split candidates dropped | P1 292, P4 75, P5 24, P6 292 |
| M6 | wide: the lowest differing bit taken for the top | P1 99, P4 47, P5 12, P6 99 |
| M7 | gap: the gap pushed away from 0 | P1 862, P4 216, P5 253, P6 862 |
| M8 | gap: the differing bits left out of the sum | P1 1102, P4 430, P5 389, P6 1102 |
| M9 | solution: a shared bit set in one factor only | P1 1177, P2 598, P4 279, P5 371, P6 1177 |
| M10 | solution: the first factor keeps its low bits | P1 470, P2 952, P3 504, P6 470 |

Four first ideas were equivalent and never queued: in the masks arm,
swapping which factor takes the highest differing bit when the two are
equal above `n`; in the wide arm, dropping one of the two split
candidates, which mirror each other in that same case; in the gap arm,
`gap <= 0` for `gap < 0`, since from a gap of 0 either direction
leaves a gap of the same size; and in the solution, `ax >= bx` for `ax > bx`, the same tie.

## Benchmarks

The bench draws 10^5 triples, `a` and `b` below 2^50 and `n` from 40 to
50, all first, then answers each 5 times by the ★ arm in all five
languages. Every implementation prints `100000 triples, 5 rounds:
checksum 281142765`.

BENCHTAB

## Verification

All five arms print the same output as `xor.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The masks, wide and gap arms were first written with Rust's `!` for the
bitwise complement, `!(a ^ b) & low` and `a & !low`. The check refused
each (E0001): Kāra writes `not` for a `bool` and `~` for an integer's
complement. Its fix wrote `~(a ^ b)` and `~low`, three edits an arm. The
★ arm checked clean as written, and the wide arm's `as i128` widenings
and `i128` `max` went through as written.

LeetCode's Rust template took 3 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`, `Solution::`
took `.`, and the `as i64` on the `i32` result was dropped as a
lossless widening. The `const MOD` inside the function body and the
`i64 >> i32` shifts were kept as written.
