# 3337. Total Characters in String After Transformations II

You are given a string `s`, an integer `t`, and an array `nums` of 26
integers. A transformation replaces every letter of the string at once:
the letter `c` by the `nums[c - 'a']` letters that follow it in the
alphabet, going round from `'z'` to `'a'`. Return the length of the
string after exactly `t` transformations, modulo `10^9 + 7`.

```
s = "abcyy", t = 2, nums = [1,1,...,1,2]  ->  7
s = "azbk",  t = 1, nums = [2,2,...,2]    ->  8
```

**Constraints:** `1 <= s.length <= 10^5`, `s` is lowercase English
letters, `1 <= t <= 10^9`, `nums.length == 26`, `1 <= nums[i] <= 25`.

## Approaches

| file | mechanism |
|---|---|
| `length.kara` ★ | by matrix powers: one transformation is a 26 by 26 matrix with a 1 under each letter a letter becomes; its power `t` by squaring, as `Vec[Vec[i64]]`s, has along each row the length that letter grows to; the answer adds those up over `s`. O(n + 26^3 log t) |
| `length_vector.kara` | the lengths carried as a vector, 1 for every letter to start with, and for each set bit of `t` replaced by that power of the matrix applied to it, a `map` of `fold`s; only the squarings are matrix products. O(n + 26^3 log t) |
| `length_recurrence.kara` | by a linear recurrence: the total length after `u` transformations follows one of at most 26 terms; the first 60 totals come from moving letter counts on, Berlekamp-Massey finds the shortest recurrence, and `x^t` reduced modulo its polynomial by squaring gives the answer as a mix of the first totals. O(n + 26^2 log t) |
| `length_halves.kara` | the matrix power by halves, recursively, the power `t` the power `t / 2` squared and times the matrix once more when `t` is odd; the matrices fixed `Array[Array[i64, 26], 26]`s passed and returned by value. O(n + 26^3 log t) |
| `length_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `[[i64; 26]; 26]` matrix, a nested `fn mul` taking two by reference, binary powering with `p & 1` and `p >>= 1`, and each row summed with `iter().sum::<i64>()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (an `a` a billion times when each letter becomes the next, which
keeps it one letter; a `z` once that becomes 25 letters; and `nums` all
25 for 30 transformations), on one line; then 100000 letters, the
constraints' most, a billion transformations, the most, once with
`nums` all 25 and once random from 1 to 25; then 100 random words of 1
to 20 letters, `nums` from 1 to a top of 1 to 25, with 1 to a billion
transformations, folded into a sum and a checksum. There are 100
rather than 2000 because every answer costs some 60 products of 26 by
26 matrices, slow under the interpreter. `length.py` mirrors the ★ arm,
and its output is byte-identical.

```
[7, 8, 1, 25, 449874206]
[714227205, 851551644]
100 random words: sum 48539374155, checksum 972275851
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the string rebuilt `t` times, each letter replaced by
the `nums` letters after it, round past `z`, and its length counted. It
draws 200 random words of 1 to 8 letters, `nums` from 1 to a top of 1
to 3, with 1 to 6 transformations; and 40 deep ones, `nums` from 1 to
25 with 30 to 60 transformations, far past any string that could be
built, read instead as the count of each letter moved on one
transformation at a time, modulo `10^9 + 7`, so that the recurrence arm
meets recurrences of every length. All are drawn before any arm
answers. The arms' 26 by 26 matrices make each answer slow under the
interpreter, so there are fewer cases than in other differentials, and
the run still takes about two minutes under `karac __mir-run`.

| | property |
|---|---|
| P1 | the answer is the literal reading's, or for a deep word the counts' |
| P2 | no less than the word's length, and no more than it times the largest of `nums` to the power `t`; for a deep word, from 0 to below the modulus |
| P3 | the word reversed: the same length |
| P4 | the word transformed once by hand, then `t` times: the length after `t + 1` |
| P5 | the word written twice over: twice the length, modulo `10^9 + 7` |
| P6 | each arm agrees with at least three of the other four |

It prints `240 words, sum 18918770563: checksum 973265982, 7200 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same words, rebuilding each shallow string `t` times and
moving each deep word's letter counts on in exact integers, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 and M6 survived the 200 shallow words alone,
whose recurrences are short enough for any number of first values, so
the differential gained its 40 deep words, which kill both.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each letter becoming the letters one further on | P1 150, P4 173, P6 150 |
| M2 | ★: the exponent taken down by 2, not halved | P1 134, P2 4, P4 181, P6 134 |
| M3 | vector: the matrix applied transposed | P1 170, P4 172, P6 170 |
| M4 | vector: the last squaring skipped | P1 157, P4 48, P6 157 |
| M5 | recurrence: 20 first values, too few for the recurrence | P1 40, P4 40, P6 40 |
| M6 | recurrence: the recurrence kept short one step too long | P1 40, P4 40, P5 40, P6 40 |
| M7 | halves: the extra factor for the even powers | P1 179, P4 156, P6 179 |
| M8 | halves: an identity with its 1s down the first column | P1 179, P4 165, P6 179 |
| M9 | solution: the letters wrapped at 25 | P1 98, P4 74, P6 98 |
| M10 | solution: two bits of t used at each step | P1 158, P4 56, P6 158 |

## Benchmarks

The bench runs the ★ arm on 56 words of 100000 letters, the
constraints' most, each with `nums` from 1 to 25 and 1 to a billion
transformations, all drawn before any is answered, in all five
languages. Every implementation prints `56 words of 100000 letters: sum
27209112033, checksum 398513327`. C passes its matrices in a `struct`.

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

All four arms of my own checked clean as written: an identity built
from two nested `map`s with an `if`, `power.iter().map(|row|
row.iter().fold(..))`, `grown[b - b'a']` on a byte, a `map` of `fold`s
whose closure reads the `Vec` it is about to replace, a Berlekamp-Massey
with `fix.clone()` kept as the last polynomial, `product.truncate(l)`,
`(l..2 * l).rev()`, an `Array[Array[i64, 26], 26]` written `[[0; 26];
26]`, assigned per element and returned from a recursive function, and
an `if` expression choosing between two such arrays.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 40 fixes; a second run found nothing left. The nested `fn mul`
was lifted to the top level, and with it the nested `const MOD` it
reads; its `&[[i64; 26]; 26]` parameters became `ref Array[Array[i64,
26], 26]`, so `mul(&res, &m)` lost its `&`s; `struct Solution {}` was
added; `Vec<i32>` became `Vec[i32]`; every `[[0i64; 26]; 26]`, `[0i64;
26]` and `0i64` lost its suffix; `1..=nums[i] as usize` became `as
i64`; `(b - b'a') as usize` lost its cast; `sum::<i64>()` lost its
turbofish; and in the glue `&String` and `&Vec<i64>` became `ref`,
`|&x|` lost its `&`, `Solution::` became `Solution.`, `s.clone()` was
dropped and the closing `as i64` was dropped. `p & 1 == 1`, `p >>= 1`
and `continue` passed as written.
