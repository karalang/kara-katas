# 3306. Count of Substrings Containing Every Vowel and K Consonants II

You are given a string `word` and a non-negative integer `k`. Return
the number of substrings of `word` that contain every vowel (`'a'`,
`'e'`, `'i'`, `'o'` and `'u'`) at least once and exactly `k`
consonants. This is 3305 with words up to 2 * 10^5 letters, so the
answer needs 64 bits.

```
word = "aeioqq",         k = 1  ->  0
word = "aeiou",          k = 0  ->  1
word = "ieaouqqieaouqq", k = 1  ->  3
```

**Constraints:** `5 <= word.length <= 2 * 10^5`, `word` is lowercase
English letters, `0 <= k <= word.length - 5`.

## Approaches

| file | mechanism |
|---|---|
| `substrings.kara` ★ | exactly `k` as at least `k` minus at least `k + 1`; for a bound, a sliding window over `word.bytes()` moves its left edge on while it holds every vowel and enough consonants, and the edge is then the count for that right end. O(n) |
| `substrings_reach.kara` | per start, scanned from the right: the ends that hold exactly `k` consonants run from the `k`-th consonant after it to just before the `(k + 1)`-th, the next place of each vowel gives the earliest end that holds all five, and the overlap is counted at once. O(5 n) |
| `substrings_extend.kara` | one window of at most `k` consonants; while it holds every vowel and exactly `k`, its left edge pairs with every end up to the letter before the next consonant, read from a `next_consonant` table, and moves on. The vowels in a `Map[u8, i64]`. O(n) |
| `substrings_search.kara` | prefix counts per vowel and of consonants, and per start a `partition_point` for each vowel's first place and two for the range of ends with exactly `k` consonants. O(n log n) |
| `substrings_solution.kara` | a Rust solution as LeetCode's Rust users write it: at least `k` minus at least `k + 1`, with a `HashMap<u8, i32>`, `get_mut(..).unwrap()` and a nested `fn at_least`, counting `w.len() - r` ends at each step; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (the vowels with three consonants among them, `k = 3`, and a word
with no `'u'`), on one line; then words of 200000 letters, the
constraints' most, one over the vowels and two consonants with `k` = 0,
5 and 1000, and one over the vowels alone with `k = 0`, where almost
every substring counts; then 2000 random words of 5 to 30 letters over
the vowels and three consonants, `k` from 0 to `n - 5`, folded into a
sum and a checksum. `substrings.py` mirrors the ★ arm, and its output
is byte-identical.

```
[0, 1, 3, 1, 0]
[36641, 475755, 689448, 19998010968]
2000 random words: count sum 3346, checksum 722755612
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

It prints `2000 words, count sum 2830: checksum 461015106, 60000 checks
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
| M1 | ★: the edge moved on only while over the bound | P1 326, P6 326 |
| M2 | ★: at least k minus at least k + 2 | P1 324, P6 324 |
| M3 | reach: the earliest end read from the nearest vowel, not the farthest | P1 1175, P4 1237, P6 1175 |
| M4 | reach: with no (k + 1)-th consonant, the last letter left out | P1 193, P3 232, P6 193 |
| M5 | extend: the run read from the right edge itself | P1 232, P3 188, P6 232 |
| M6 | extend: the window allowed k + 1 consonants | P1 145, P3 161, P6 145 |
| M7 | search: a vowel's first place found one too early | P1 1175, P4 1237, P6 1175 |
| M8 | search: the range of ends stopping at the k-th consonant | P1 332, P6 332 |
| M9 | solution: the right edge's own end not counted | P1 193, P3 232, P6 193 |
| M10 | solution: four kinds of vowel taken for five | P1 641, P4 481, P6 641 |

## Benchmarks

The bench runs the ★ arm on 30 words of 200000 letters, the
constraints' most, over the vowels and two consonants, each with `k`
from 0 to 99, all drawn before any is answered, in all five languages.
Every implementation prints `30 words of 200000 letters: count sum
20341774, checksum 443429983`.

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

All four arms of my own checked clean as written: `word.bytes()` handed
to a `Slice[u8]` parameter, a `match` on byte literals, a `Map[u8, i64]`
updated with `seen[c] = seen.get(c).unwrap_or(0) + 1` and emptied with
`remove`, `Vec.filled(5, Vec.filled(n + 1, 0))`, `let row = ref
prefix[v];` read inside a `partition_point` closure, and a `match` on
`"aeiou".find(c.to_string())` whose arms add into two different tables.
The reach arm is 3305's, which handles the larger words unchanged.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 21 fixes; a second run found nothing left. The nested `fn
at_least` was lifted to the top level, with `w: &[u8]` as `w:
Slice[u8]`; `use std::collections::HashMap;` gave way to `struct
Solution {}`; `HashMap<u8, i32>` and `HashMap::new()` became `Map[u8,
i32]` and `Map.new()`; `contains(&c)`, `get_mut(&d)` and `remove(&d)`
lost their `&`; `&&` became `and`; `(w.len() - r) as i64` lost its
cast; `as_bytes()` became `bytes()`; and in the glue `&String` became
`ref String`, `Solution::` became `Solution.` and `word.clone()` was
dropped. `*cnt.entry(c).or_insert(0) += 1` and `let e =
cnt.get_mut(d).unwrap(); *e -= 1;` passed as written.
