# 3333. Find the Original Typed String II

Alice meant to type a string on her computer, but she may have held a
key down too long, so that a letter came out several times, any number
of times over. You are given `word`, what came out, and a positive
integer `k`; the string she meant had at least `k` letters. Return the
number of strings she could have meant, modulo `10^9 + 7`.

```
word = "aabbccdd", k = 7  ->  5
word = "aabbccdd", k = 8  ->  1
word = "aaabbb",   k = 3  ->  8
```

**Constraints:** `1 <= word.length <= 5 * 10^5`, `word` is lowercase
English letters, `1 <= k <= 2000`.

## Approaches

| file | mechanism |
|---|---|
| `typed.kara` ★ | the word cut into runs of one letter; a run of `r` letters could have been typed as any of 1 to `r`, so the originals number the product of the run lengths. With `k` runs or more, all are long enough; otherwise the ones shorter than `k` are taken off, counted by a table by how many letters past one per run have been chosen, below `k` less the runs, each run's new table read from prefix sums of the old. O(n + k^2) |
| `typed_window.kara` | the runs from `chunk_by` on the bytes, their product a `fold`, and the same table rolled with a sliding window over the last `r` entries instead of prefix sums. O(n + k^2) |
| `typed_poly.kara` | as polynomials: a run of `r` is 1 + x + .. + x^(r - 1), which is (1 - x^r) / (1 - x), so each run multiplies the table in place by 1 - x^r from the top down and divides by 1 - x with a running sum from the bottom up. O(n + k^2) |
| `typed_capped.kara` | the long enough originals counted straight: a table by how many letters have been chosen, capped at `k`, the last entry holding every count of `k` or more; below the cap a sliding window, and into the cap each entry by the choices that reach it. The runs counted with an `Option[char]` of the letter before. O(n + k^2) |
| `typed_solution.kara` | a Rust solution as LeetCode's Rust users write it: the run lengths in a `Vec<i64>`, their product, and when there are fewer runs than `k`, a `dp` by total length below `k` rebuilt per run from a `pre` of prefix sums; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (one letter, and `k` longer than the word), on one line; then
words of 500000 letters, the constraints' most, with `k` 2000, the
most (one letter throughout; every letter different from the last; and
1999 runs and 1000 runs of 1 to 500 letters, which fall short of
500000); then 2000 random words of 1 to 12 runs, each of 1 to a
longest of 1 to 8 letters, with `k` from 1 to 5 past the word's length,
folded into a sum and a checksum. `typed.py` mirrors the ★ arm, and its
output is byte-identical.

```
[5, 1, 8, 1, 0]
[498001, 1, 710896737, 161600711]
2000 random words: sum 2120515717, checksum 951304317
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of typing fewer of each run's letters, 1 to
all of them, counted through like an odometer; each original built as
a `String`, and the ones of at least `k` letters gathered in a `Set`
and counted. It draws 2000 random words of 1 to 6 runs, each of 1 to a
longest of 1 to 4 letters, with `k` from 1 to 2 past the word's length,
all before any arm answers. The counts there stay below the modulus.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no more than with `k - 1`, and with `k` 1, the product of the run lengths |
| P3 | the word reversed: the same count |
| P4 | every letter moved on one, `z` to `a`: the same count |
| P5 | a letter unlike the last put at the end, and `k` one more: the same count |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 words, sum 26307: checksum 217030811, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same words, every `itertools.product` of the run choices joined
into a `set`, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last run left out | P1 1016, P2 1076, P3 488, P5 569, P6 1016 |
| M2 | ★: a run of r able to add r letters past one | P1 698, P2 297, P5 785, P6 698 |
| M3 | window: each entry one too long in falling out | P1 698, P2 300, P3 311, P5 785, P6 698 |
| M4 | window: the bytes cut where they differ | P1 947, P2 1665, P5 764, P6 947 |
| M5 | poly: 1 - x^r multiplied in from the bottom up | P1 346, P2 100, P5 470, P6 346 |
| M6 | poly: the running sum starting a place late | P1 785, P2 698, P3 311, P5 785, P6 785 |
| M7 | capped: one choice fewer reaching the cap | P1 511, P2 11, P3 183, P5 276, P6 511 |
| M8 | capped: the cap carried once, not r times | P1 140, P2 46, P3 122, P5 140, P6 140 |
| M9 | solution: a run able to add no letters | P1 879, P2 233, P3 459, P5 1105, P6 879 |
| M10 | solution: each repeated letter counted twice | P1 1282, P2 1329, P6 1282 |

## Benchmarks

The bench runs the ★ arm on 36 words of up to 500000 letters, the
constraints' most, with `k` 2000, the most, all drawn before any is
answered: 20 to 1999 runs, each of 1 to 500000 / runs letters, in all
five languages. Every implementation prints `36 words of up to 500000
letters: sum 20570807849, checksum 327461842`.

BENCHTAB

## Verification

All five arms print the same output as `typed.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `word.bytes()` indexed
and compared, a `const MOD`, `max(0, j - r + 1)` as an index, `ways.iter().fold(0, |sum, w| ..)`,
`(r..room).rev()` writing the table in place, `poly.iter().sum() % MOD`
into an annotated `i64`, `previous == Some(c)` on an `Option[char]`,
and `runs[last] += 1`. The window arm took one machine fix:
`bytes.chunk_by(|a, b| a == b).map(..)` drew E0236, since `chunk_by`
gives a `Vec` of runs, and `karac fix` put `.into_iter()` before the
`map`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 24 fixes; a second run found nothing left. `struct Solution
{}` was added; `as_bytes()` became `bytes()`; `vec![]` and
`Vec<i64>` became `Vec.new()` and `Vec[i64]`; `vec![0i64; k]` became
`Vec.filled(k, 0)`; `for &g in &groups` became `for g in ref groups`;
`let k = k as usize;` became `as i64`; `j as i64 - g` lost its cast and
`(j as i64 - g) as usize` became `(j - g)`, the parentheses kept;
`|a, &b|` lost its `&`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.`, `word.clone()` was dropped and the
closing `as i64` was dropped. The nested `const MOD: i64 =
1_000_000_007;` and `return total as i32;` passed as written.
