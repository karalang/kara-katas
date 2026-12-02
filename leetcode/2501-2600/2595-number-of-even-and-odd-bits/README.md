# 2595. Number of Even and Odd Bits

You are given a positive integer `n`. Let `even` denote the number of
even indices in the binary representation of `n` with value 1, and
`odd` the number of odd indices with value 1. Bits are indexed from the
right, starting at 0. Return the array `[even, odd]`.

```
n = 17  ->  [2,0]    (10001: indices 0 and 4)
n = 2   ->  [0,1]    (10: index 1)
```

**Constraints:** `1 <= n <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `bits.kara` ★ | the bits walked from the lowest, `rest & 1` added to one of two counts while an index flips between them with `^= 1`. O(log n) |
| `bits_mask.kara` | no walk: the even bits picked out with the mask `0x555` and the odd ones with `0xAAA`, each counted with `count_ones()`. O(1) |
| `bits_naive.kara` | the binary text `f"{n:b}"` read as characters, each `'1'` counted by its index from the right end |
| `bits_rec.kara` | recursion two bits at a time: the counts of `n >> 2`, plus the low bit to the even count and the next bit to the odd one. log4 n deep |
| `bits_iter.kara` | iterators: the indices 0 to 9 `filter`ed to the set bits, then `partition`ed by parity, and the two lengths returned |
| `bits_solution.kara` | LeetCode's Rust template: `i32` in, `Vec<i32>` out, the same walk as the ★ arm on a `mut n` parameter; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and four
more (the smallest n, 1000, 1023 with every one of its ten bits set, and
682 with every odd bit set), then every n from 1 to 1000 as the total
of each count and a checksum. `bits.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against a count read off
Python's `bin()` for every n from 1 to 1000, and the two agreed on all
of them.

## Check and fix

`check` flagged none of the five Kāra arms as first written, and `karac
fix` finds nothing on them.

The template wrote a `mut n: i32` parameter, `Vec<i32>`, `vec![0; 2]`,
`struct Solution;`, a `Solution::` call and a `|&x|` closure pattern.
`check` reports 5 errors and `karac fix` carries the arm in one call,
reporting 9 edits: `mut` leaves the parameter and a `let mut n = n;`
takes its place, the generic brackets take Kāra's spelling, `vec![0;
2]` becomes `Vec.filled(2, 0i32)`, the struct gets its braces, the `::`
path becomes `.`, and the `&` leaves the closure pattern. The adapter's
`x as i64` stands. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for every index i, the bit at i read as `(n / 2^i) % 2` by
plain arithmetic, and counted as even or odd by `i % 2`. It checks every
n the constraint allows, 1 to 1000.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | n doubled (n up to 500): the two counts change places |
| P3 | n even, one more: one more even bit |
| P4 | the ten low bits turned over (`1023 - n`, n from 23): 5 minus each count |
| P5 | n times 4 (n up to 250): the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `n from 1 to 1000, 4938 set bits: checksum
739713851, 36000 checks over 6 arms: 0 failures` under every lane in
Verification; the set-bit total and checksum of the literal answers
were checked against a Python reading of the statement. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every bit counted, set or not | P1 991, P2 500, P3 500, P4 978, P5 250, P6 991 |
| M2 | ★: after the first bit, all odd | P1 937, P2 499, P4 978, P5 125, P6 937 |
| M5 | ★: two bits stepped at a time | P1 993, P2 442, P4 978, P5 157, P6 993 |
| M7 | mask: bit 8 left out of the even mask | P1 489, P2 373, P4 978, P5 123, P6 489 |
| M8 | mask: bit 9 left out of the odd mask | P1 489, P2 245, P4 978, P5 123, P6 489 |
| M9 | mask: bit 0 left out | P1 500, P2 250, P3 500, P4 978, P5 125, P6 500 |
| M12 | naive: positions read from the front | P1 491, P2 378, P3 330, P4 510, P6 491 |
| M13 | naive: zeros counted | P1 980, P2 500, P3 500, P4 978, P5 250, P6 980 |
| M16 | naive: only every fourth position even | P1 745, P2 469, P4 978, P5 157, P6 745 |
| M17 | rec: one bit stepped per level | P1 999, P2 250, P4 978, P5 125, P6 999 |
| M19 | rec: a lone 1 counted as nothing | P1 341, P2 500, P4 658, P6 341 |
| M20 | rec: the counts swapped every level | P1 629, P2 314, P5 183, P6 629 |
| M24 | iter: parity flipped | P1 756, P3 500, P6 756 |
| M25 | iter: zero bits kept | P1 1000, P3 500, P6 1000 |
| M26 | iter: the even count given twice | P1 756, P2 378, P3 500, P6 756 |
| M30 | solution: the top bit dropped | P1 1000, P4 978, P6 1000 |
| M31 | solution: n halved before the count | P1 878, P2 250, P3 500, P4 978, P5 125, P6 878 |

P1 and P6 kill all seventeen, P2 fourteen, P4 thirteen, P5 eleven and
P3 eight. Two bits stepped at a time (M5) and one bit per level of the
two-bit recursion (M17) are the slips a walk that counts in pairs
invites, and P2 and P5, which move every bit by one place or by two,
catch both.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and none
survives. Eleven fail with the same counts as a kept edit, because the
same slip fails alike in every arm: the parity swapped whole in the ★,
mask, naive and template arms (M3, M11, M14, M29, as M24); the top bit
dropped in the ★ and naive arms (M4, M15, as M30); bit 0 left out or
counted twice in the mask and iter arms (M10, M23, as M9); bit 9 not
looked at in the iter arm (M22, as M8); and the template's copies of
the ★ arm's every bit counted (M27, as M1) and two bits stepped (M28, as
M5). Two fail alike with no kept match: every set bit counted even in
the ★ arm (M6) and the low two bits added as a number in the rec arm
(M21). One fails alone and is left out only for the three-per-arm
limit: the rec arm's odd bit read two up (M18).

## Verification

Every arm prints the same output as `bits.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.2 to 0.45 s under every lane (compile included where there is one);
the differential takes 0.5 s under `karac __mir-run` and 0.7 s under
`karac __mir-llvm-asan`.

## Benchmarks

The bench makes 20000 sweeps over every n the constraint allows, 1 to
1000, folding both counts of each answer plus the sweep into the
checksum. It uses the ★ arm's bit walk in all five languages; Kāra,
Rust, Go and Python return a fresh two-element vector or list per call
as the arm does, and C fills the caller's two-element array. Every
implementation prints `20000 sweeps over 1000 n: checksum 71395622`,
under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
