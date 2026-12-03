# 3199. Count Triplets with Even XOR Set Bits I

Given three integer arrays `a`, `b`, and `c`, return the number of
triplets `(a[i], b[j], c[k])`, such that the bitwise `XOR` of the
elements of each triplet has an **even** number of set bits.

```
a = [1],     b = [2],     c = [3]      ->  1
a = [1, 1],  b = [2, 3],  c = [1, 5]   ->  4
```

**Constraints:** `1 <= a.length, b.length, c.length <= 100`, `0 <=
a[i], b[i], c[i] <= 100`.

## Approaches

The set bits of `x ^ y ^ z` have the parity of the three values' set
bits summed, so a triplet counts exactly when an even number of its
values have an odd count of set bits.

| file | mechanism |
|---|---|
| `triplets.kara` ★ | each array reduced by `count_ones` to how many of its values have even parity and how many odd, and the triplets counted from those six numbers: all three even, or exactly two odd. O(a + b + c) |
| `triplets_loops.kara` | the statement as written: every triplet by three nested loops, its XOR's bits counted with `count_ones`. O(a * b * c) |
| `triplets_values.kara` | every value is below 128, so each array is tallied into an `Array[i64, 128]`; the pairs of `a` and `b` are tallied by their XOR, and each XOR meets each value of `c`, weighted by both tallies, the empty counts skipped. O(a + b + c + 128 * 128) |
| `triplets_fold.kara` | the parity counts carried over `[a, b, c]` by `fold` as a pair (even so far, odd so far): an even value keeps each side, an odd one swaps them. O(a + b + c) |
| `triplets_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for &x in &a` three deep and `(x ^ y ^ z).count_ones() % 2 == 0`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and two
more (all zeros, and a single odd value in each array); three triples
of arrays of 100 values, the constraints' longest (of 0 to 100, all
100, and of 0 to 1); then 3000 random triples of arrays of 1 to 30
values, half of 0 to 100 and half of 0 to 7, folded into a checksum.
`triplets.py` mirrors the ★ arm, and its output is byte-identical.

```
[1, 4, 6, 0]
[500768, 0, 500120]
3000 random triples: count sum 5535801, checksum 702473060
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every triplet of one value from each array, its XOR's
set bits counted one at a time by shifting, and counted when they are
even. It draws 2000 random triples of arrays of 1 to 12 values, half of
0 to 99 and half of 0 to 7, so that a flipped lowest bit stays inside
the constraints, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the arrays taken in the order `c, a, b`: the same count |
| P3 | each array reversed: the same count |
| P4 | `a` doubled, each of its values twice: the count doubled |
| P5 | with the lowest bit of every value of `a` flipped, the two counts sum to every triplet, `\|a\| * \|b\| * \|c\|` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 triples, count sum 258609: checksum
888663472, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same triples gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a and c even with b odd counted for a even with b and c odd | P1 1417, P2 1861, P5 1554, P6 1417 |
| M2 | ★: the parities taken the wrong way round | P1 1184, P6 1184 |
| M3 | loops: the first value of c never tried | P1 1969, P2 1867, P3 667, P5 2000, P6 1969 |
| M4 | loops: c joined by OR, not XOR | P1 1832, P2 1863, P5 1583, P6 1832 |
| M5 | values: the pairs of a and b joined by OR | P1 1436, P2 1772, P5 1350, P6 1436 |
| M6 | values: the odd XORs counted | P1 1184, P6 1184 |
| M7 | fold: starting from one odd, not one even | P1 1184, P6 1184 |
| M8 | fold: an odd value never turning an odd count even | P1 1507, P2 1724, P5 1652, P6 1507 |
| M9 | solution: a read in place of b | P1 1919, P2 1978, P4 1965, P5 1953, P6 1919 |
| M10 | solution: c left out of the XOR | P1 1284, P2 1565, P6 1284 |

## Benchmarks

The bench runs the ★ arm on 2000 triples of arrays of 100 values of 0
to 100, the constraints' largest, all drawn before any is answered,
each answered 60 rounds over, in all five languages. Every
implementation prints `2000 triples of 100 values, 60 rounds: count sum
59999410800, checksum 231326564`.

BENCHTAB

## Verification

All five arms print the same output as `triplets.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: `count_ones` on an
`i64`, the `Array[i64, 128]` return type with `[0; 128]` indexed by an
`i64` value, and the fold arm's array of three borrowed `Vec`s, `[a, b,
c]`, folded with a tuple pattern in the closure.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 32 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; the three `for
&x in &a` loops became `for x in ref a`; in the glue each `&Vec<i64>`
became `ref Vec[i64]`, and the converting closure's `-> Vec<i32>` was
refused (a closure does not declare its return type) and moved onto the
binding as `let to32: Fn(ref Vec[i64]) -> Vec[i32] = |v: ref Vec[i64]|
{ .. }`; `|&x|` lost its `&`, `Solution::` became `Solution.` and the
`as i64` on the result was dropped. The `as i32` casts were kept as
written.
