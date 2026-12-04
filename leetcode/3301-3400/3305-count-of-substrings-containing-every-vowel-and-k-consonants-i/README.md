# 3305. Count of Substrings Containing Every Vowel and K Consonants I

You are given a string `word` and a non-negative integer `k`. Return
the number of substrings of `word` that contain every vowel (`'a'`,
`'e'`, `'i'`, `'o'` and `'u'`) at least once and exactly `k`
consonants.

```
word = "aeioqq",         k = 1  ->  0
word = "aeiou",          k = 0  ->  1
word = "ieaouqqieaouqq", k = 1  ->  3
```

**Constraints:** `5 <= word.length <= 250`, `word` is lowercase English
letters, `0 <= k <= word.length - 5`.

## Approaches

| file | mechanism |
|---|---|
| `substrings.kara` ★ | every start extended one letter at a time, with a count per vowel and of consonants; a substring counted when all five vowels are in and the consonants are exactly `k`, and the start given up once they pass `k`. O(n^2) |
| `substrings_window.kara` | exactly `k` as at least `k` minus at least `k + 1`; for a bound, a sliding window moves its left edge on while it still holds every vowel and enough consonants, and the edge is then the count for that right end. The vowels in a `Map[char, i64]`. O(n) |
| `substrings_prefix.kara` | prefix counts per vowel and of consonants in a `Vec[Array[i64, 6]]`, every pair of ends judged from a difference of two rows. O(n^2) |
| `substrings_reach.kara` | per start, scanned from the right: the ends that hold exactly `k` consonants run from the `k`-th consonant after it to just before the `(k + 1)`-th, the next place of each vowel gives the earliest end that holds all five, and the overlap is counted at once. O(5 n) |
| `substrings_solution.kara` | a Rust solution as LeetCode's Rust users write it: every start with a `HashMap<u8, i32>` of the vowels seen, `*cnt.entry(..).or_insert(0) += 1`, and an `is_vowel` closure with `matches!`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (the vowels with three consonants among them, `k = 3`, and a word
with no `'u'`), on one line; then words of 250 letters, the
constraints' most, one over the vowels and two consonants with `k` = 0,
3 and 40, and one with the five vowels 62 apart among `'b'`s with `k` =
244 and 245, the most `k` can be; then 2000 random words of 5 to 30
letters over the vowels and three consonants, `k` from 0 to `n - 5`,
folded into a sum and a checksum. `substrings.py` mirrors the ★ arm,
and its output is byte-identical.

```
[0, 1, 3, 1, 0]
[35, 433, 321, 1, 1]
2000 random words: count sum 3212, checksum 787974396
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring, cut out with `substring`, kept when
each of the five vowels occurs in it and exactly `k` of its letters are
not vowels. It draws 2000 random words of 5 to 30 letters over the
vowels and three consonants, with `k` from 0 to `n - 5`, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to `n(n + 1)/2`, the number of substrings |
| P3 | the word reversed: the same count |
| P4 | every `'a'` made an `'e'`: none |
| P5 | one more consonant appended: no fewer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 words, count sum 3197: checksum 79898213, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same words, every slice tested with `in`, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: four vowels taken for five | P1 648, P4 507, P6 648 |
| M2 | ★: a vowel's second sighting counted as a new kind | P1 730, P4 642, P6 730 |
| M3 | window: the edge moved on only while over the bound | P1 358, P6 358 |
| M4 | window: at least k minus at least k + 2 | P1 337, P6 337 |
| M5 | prefix: no substring ending at the last letter | P1 212, P3 254, P6 212 |
| M6 | prefix: 'u' never required | P1 178, P6 178 |
| M7 | reach: with no (k + 1)-th consonant, the last letter left out | P1 212, P3 254, P6 212 |
| M8 | reach: the vowels never required | P1 1199, P4 1252, P6 1199 |
| M9 | solution: four kinds of vowel taken for five | P1 648, P4 507, P6 648 |
| M10 | solution: every vowel counted as an 'a' | P1 338, P6 338 |

## Benchmarks

The bench runs the ★ arm on 4000 words of 250 letters, the
constraints' most, over the vowels and two consonants, each with `k`
from 0 to 19, all drawn before any is answered, in all five languages.
Every implementation prints `4000 words of 250 letters: count sum
2266062, checksum 37341637`.

BENCHTAB

## Verification

All five arms print the same output as `substrings.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and reach arms checked clean as written: a `match` from `char` to
a vowel's index, a five-slot array literal of counts, `b"aeiou"` as a
byte-string view with `.contains(..)` and `.iter().position(..)`, a
`match` whose arms assign into an array or decrement a counter, and
`max(low, need)` with `need` the `.max()` of an array's items.

Two arms took fixes from `karac fix`. In the window arm,
`"aeiou".contains(c)` with a `char` was refused E0200, since `contains`
takes a `Str` pattern, and the fix wrote `c.to_string()` at both uses.
In the prefix arm, `Vec[[i64; 6]]` was refused E0001 as Rust's array
type, and the fix wrote `Vec[Array[i64, 6]]`; the fill value `[0; 6]`
passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 16 fixes; a second run found nothing left. `use
std::collections::HashMap;` gave way to `struct Solution {}`;
`as_bytes()` became `bytes()`; `matches!(c, b'a' | ..)` became a `match`
with `=> true` and `_ => false`; `HashMap<u8, i32>` and `HashMap::new()`
became `Map[u8, i32]` and `Map.new()`; `&&` became `and`; and in the
glue `&String` became `ref String`, `Solution::` became `Solution.`,
and `word.clone()` and the closing `as i64` were dropped.
`*cnt.entry(w[j]).or_insert(0) += 1` and the `|c: u8|` closure passed
as written.
