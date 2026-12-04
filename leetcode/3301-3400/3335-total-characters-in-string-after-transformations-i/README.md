# 3335. Total Characters in String After Transformations I

You are given a string `s` and an integer `t`. A transformation
replaces every letter of the string at once: a `'z'` by the string
`"ab"`, and every other letter by the one after it in the alphabet.
Return the length of the string after exactly `t` transformations,
modulo `10^9 + 7`.

```
s = "abcyy", t = 2  ->  7    ("bcdzz", then "cdeabab")
s = "azbk",  t = 1  ->  5    ("babcl")
```

**Constraints:** `1 <= s.length <= 10^5`, `s` is lowercase English
letters, `1 <= t <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `length.kara` ★ | a count for each letter in an `Array[i64, 26]`, moved on one transformation at a time into a fresh one: every count goes to the next letter, and the `z`s become as many `a`s and as many `b`s besides; the length the sum of the counts. O(n + 26 t) |
| `length_lengths.kara` | one table for one letter: an `a` stays one letter for 25 transformations and after that is the `a` and the `b` its `z` made, so its length after `u` is the lengths after `u - 26` and `u - 25` added; a letter `c` places past `a` reads the table `c` further on. O(n + t) |
| `length_ring.kara` | the counts in a ring that never moves: after `step` transformations a letter `c` is counted at `(c - step) mod 26`, so each transformation only adds the `z`s onto the slot about to be the `b`s. O(n + t) |
| `length_matrix.kara` | by matrix powers: one transformation is a 26 by 26 matrix sending each count to the next letter and a `z`'s to both `a` and `b`, raised to the power `t` by squaring and applied to the counts. O(n + 26^3 log t) |
| `length_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `[i64; 26]` of counts filled from `s.bytes()`, a fresh one per transformation, and `cnt.iter().sum::<i64>() % MOD`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one `z` once, and one `a` 25 and 26 times, the last of which
first splits a `z`), on one line; then 100000 letters with 100000
transformations, the constraints' most, all `z` and random letters;
then 2000 random words of 1 to 20 letters from a low letter to `z`,
with 1 to 200 transformations, folded into a sum and a checksum.
`length.py` mirrors the ★ arm, and its output is byte-identical.

```
[7, 5, 2, 1, 2]
[323225804, 120619818]
2000 random words: sum 1136529, checksum 545521633
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the string rebuilt `t` times, each `z` replaced by
`"ab"` and every other letter by the one after it, and its length
counted. It draws 2000 random words of 1 to 6 letters from a low letter
to `z`, with 1 to 60 transformations, all before any arm answers. The
matrix arm's powers make it the slowest differential in the range so
far, about 50 s under `karac __mir-run`.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no less than the word's length, and no more than it times 2^(t / 25 + 2) |
| P3 | the word reversed: the same length |
| P4 | the word transformed once by hand, then `t` times: the length after `t + 1` |
| P5 | the word written twice over: twice the length |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 words, sum 21751: checksum 716248702, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same words, rebuilding each string `t` times, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a z's b left out | P1 1891, P4 664, P6 1891 |
| M2 | ★: the ys lost on the way to z | P1 1851, P2 1786, P4 242, P6 1851 |
| M3 | lengths: the b read a letter too far on | P1 278, P4 37, P6 278 |
| M4 | lengths: each letter given one transformation fewer | P1 428, P6 428 |
| M5 | ring: the zs added to the slot of the cs | P1 278, P4 37, P6 278 |
| M6 | ring: the ring turned the wrong way | P1 1866, P2 1418, P4 1755, P6 1866 |
| M7 | matrix: a z made into an a and a c | P1 278, P4 37, P6 278 |
| M8 | matrix: the squares taken for the 0 bits | P1 1470, P4 627, P6 1470 |
| M9 | solution: a z's a left out | P1 1891, P4 664, P6 1891 |
| M10 | solution: each letter counted twice | P1 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 54 words of 100000 letters with 100000
transformations, the constraints' most, all drawn before any is
answered, each from a low letter of `a` to `y` to `z`, in all five
languages. Every implementation prints `54 words of 100000 letters: sum
26560842362, checksum 29107042`.

BENCHTAB

## Verification

All five arms print the same output as `length.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `c as i64 - 'a' as i64`
as an index, `Vec.filled(t + 26, 1)`, `ring.iter().sum() % MOD`, `(25 -
step % 26 + 26) % 26`, a `fn multiply` over `ref Vec[Vec[i64]]`
returning a new matrix, an identity built from two nested `map`s with
an `if`, and `power = multiply(power, step)`. The ★ arm took one machine
fix: `count[(b - b'a') as i64]` drew the `lossless_cast` warning, since
a `u8` widens to `i64` by itself, and `karac fix` dropped the cast. An
`Array[i64, 26]` written `[0; 26]`, assigned whole with `count = next`
and folded with `count.iter().fold(..)`, passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 9 fixes; a second run found nothing left. `struct Solution {}`
was added; `[0i64; 26]` became `[0; 26]`; `(b - b'a') as usize` lost its cast;
`sum::<i64>()` lost its turbofish; and in the glue `&String` became
`ref String`, `Solution::` became `Solution.`, `s.clone()` was dropped
and the closing `as i64` was dropped. The nested `const MOD` and the
closing `as i32` passed as written.
