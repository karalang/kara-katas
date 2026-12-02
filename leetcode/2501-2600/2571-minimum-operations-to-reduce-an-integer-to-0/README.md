# 2571. Minimum Operations to Reduce an Integer to 0

You are given a positive integer `n`. In one operation you can add or
subtract a power of 2 from `n`. Return the minimum number of operations
to make `n` equal to 0.

```
n = 39  ->  3    39 + 1 = 40, 40 - 8 = 32, 32 - 32 = 0
n = 54  ->  3    54 + 2 = 56, 56 + 8 = 64, 64 - 64 = 0
```

**Constraints:** `1 <= n <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `ops.kara` ★ | greedy from the lowest bit: a zero bit costs nothing and is shifted away; a lone one bit (`n & 3 == 1`) is subtracted; the end of a run of ones (`n & 3 == 3`) is added to, which carries the whole run into one bit above it. O(log n) |
| `ops_bits.kara` | bits: the fewest signed powers of two summing to `n` is the weight of its non-adjacent form, and that weight is the number of bits where `n` and `3 n` differ, `((3 * n) ^ n).count_ones()`. O(1) |
| `ops_naive.kara` | the statement as written: a breadth-first search from `n`, each step adding or subtracting a power of two, until it reaches 0. With `n` below `2^b`, no shortest path needs a power above `2^b` or a value at or above `2^(b + 1)`, which bounds the search. O(2^b b) |
| `ops_rec.kara` | recursion on halves: an even number costs what its half does, and an odd `2k + 1` one more than the cheaper of `k` and `k + 1`; so the pair of answers for `m` and `m + 1` follows from the pair for `m / 2`, down to (0, 1) for 0. One call per bit |
| `ops_iter.kara` | iterators: the bits from the lowest `fold`ed with a carry; a bit plus the carry of 1 costs one operation, and one that lands where the next bit is also 1 is a subtraction that carries 1 upward |
| `ops_solution.kara` | LeetCode's Rust template: a `mut n: i32` parameter read with `n & 1` and `n >>= 1`, counting runs of ones: a run of one costs one operation, a longer run two, and a lone zero between runs joins them at the cost of one; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 12 lines: LeetCode's two examples and eight
more; then every `n` from 1 to 2000, and 20 random `n` to 10^5, as a
total and a checksum. `ops.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against one breadth-first search
from 0 over the values from `-2^19` to `2^19` for every `n` from 1 to
10^5, and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written. The
bits arm wrote Rust's `as i64` after `count_ones()`, which already
gives an `i64` in Kāra; `check` warns of the redundant cast (W0309) and
`karac fix` drops it.

The template wrote `struct Solution;`, a `mut n: i32` parameter and a
`Solution::` call. `check` reports 3 errors and `karac fix` carries the
arm in one call, reporting 5 edits: the parameter becomes `n: i32` with
`let mut n = n;` at the top of the body (a scalar parameter is already
a copy), and the wrapper's `as i64` widening is dropped. A second call
finds nothing on either arm.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: one breadth-first search from 0 over the values from `-2^12`
to `2^12`, each step adding or subtracting a power of two up to `2^12`,
its distances then looked up. It checks 400 random `n` from 1 to 255;
all are drawn before any arm answers. The numbers stay small for the
naive arm, which searches every value below `2^(b + 1)`.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | `2 n`: the same answer |
| P3 | `n + 2^10`: the answer plus 1 |
| P4 | `n - 1` and `n + 1`: answers within 1 of the answer |
| P5 | the answer at most the ones of `n`, and at most one more than the ones of `2^b - n`, with `n` below `2^b` |
| P6 | each arm agrees with at least three of the other five |

P3 holds because `n` is below `2^8`: the non-adjacent form of `n` ends
at bit 8 at most, so the bit at 10 adds a digit without touching any
other. P4 holds because one operation reaches `n` from `n - 1` or
`n + 1`. P5 holds because subtracting each bit of `n`, or adding
`2^b - n` bit by bit and then subtracting `2^b`, are both ways to 0.

The differential prints `400 numbers, total 1245: checksum 81997354,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python count of the bits where `n` and `3 n` differ. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a run always subtracted | P1 185, P4 103, P5 149, P6 185 |
| M3 | ★: a carry not counted | P1 312, P4 45, P6 312 |
| M6 | ★: a zero bit counted | P1 400, P2 189, P3 400, P5 395, P6 400 |
| M7 | bits: n and 2 n compared | P1 328, P3 400, P4 301, P5 296, P6 328 |
| M8 | bits: n and 3 n ORed | P1 400, P3 400, P4 270, P5 400, P6 400 |
| M11 | bits: the top bit of 3 n dropped | P1 137, P2 131, P3 263, P6 137 |
| M13 | naive: the search one power short | P1 127, P3 127, P4 18, P5 106, P6 127 |
| M15 | naive: each step counting two | P1 400, P3 400, P4 363, P5 400, P6 400 |
| M16 | naive: the powers from 2 | P1 189, P2 189, P3 189, P4 400, P6 189 |
| M17 | rec: an even number one more | P1 307, P2 400, P3 400, P4 103, P5 284, P6 307 |
| M20 | rec: an odd number by the dearer neighbour | P1 400, P3 400, P4 294, P5 400, P6 400 |
| M21 | rec: the pair read one ahead | P1 260, P2 263, P5 126, P6 260 |
| M22 | iter: a carried 2 counted | P1 312, P4 262, P5 312, P6 312 |
| M23 | iter: only the low 8 bits | P2 63, P3 400, P4 3 |
| M25 | iter: a carry from a 2 dropped | P1 192, P4 53, P5 29, P6 192 |
| M28 | solution: a run joined at no cost | P1 342, P3 400, P6 342 |
| M29 | solution: the last run not counted | P1 134, P3 266, P4 34, P6 134 |

P1 and P6 kill sixteen, P4 thirteen, P3 twelve, P5 eleven and P2 six.
M23 escapes P1 and P6: every `n` the differential draws fits in the 8
bits the mutant still reads, and only `n + 2^10`, `2 n` and `n + 1`
reach past them.

One first edit was replaced: the iter arm's final carry left uncounted
(the first M22) survived, because every `n` here is below `2^17` and no
carry reaches the twentieth bit. A carried 2 counted took its place.
None of the thirty-one crashed or failed differently under the two
backends.

Fourteen are not kept, and none survives. Five fail exactly as a kept
edit: the ones of `n` in the bits arm, only additions in the naive arm
and an odd number by its lower neighbour in the rec arm (M10, M12, M19,
as M1); and the naive arm's window capped at `2^b` and the rec arm's
base pair (0, 2) (M14, M18, as M13). Two fail alike: `n` and `5 n`
compared in the bits arm and the iter arm's next bit read two ahead
(M9, M26). The other seven (M2, M4, M5, M24, M27, M30, M31) fail in
ways of their own and are left out only because each arm keeps three
and the template two.

## Verification

Every arm prints the same output as `ops.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler build held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.3 s, except the naive arm at 86 s
(its 20 random `n` to 10^5 each search 2^18 values), and the
differential 19 s; under `karac __mir-llvm-asan` the arms take 0.3 to
0.5 s, the naive arm 9.5 s, and the differential 2.6 s.

## Benchmarks

The bench builds 300000 numbers from 1 to 10^5 once from its own
generator, then makes 20 passes. Each pass sets 1000 numbers (picked by
the generator) to new ones, then asks every number, starting at an
offset the checksum so far picks, and folds each answer plus the pass
into the checksum. The bench uses the ★ arm in all five languages.
Every implementation prints `20 passes over 300000 numbers to 10^5:
checksum 571659750`.

BENCHTAB
