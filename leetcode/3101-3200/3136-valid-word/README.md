# 3136. Valid Word

A word is considered valid if it contains a minimum of 3 characters,
contains only digits (0-9) and English letters (uppercase and
lowercase), includes at least one vowel, and includes at least one
consonant. You are given a string `word`. Return `true` if `word` is
valid, otherwise return `false`. The vowels are `a`, `e`, `i`, `o`, `u`
and their uppercases; a consonant is an English letter that is not a
vowel.

```
word = "234Adas"  ->  true
word = "b3"       ->  false   (too short, no vowel)
word = "a3$e"     ->  false   ($, no consonant)
```

**Constraints:** `1 <= word.length <= 20`; `word` consists of English
uppercase and lowercase letters, digits, `@`, `#`, and `$`.

## Approaches

| file | mechanism |
|---|---|
| `valid.kara` ★ | one pass over `chars()` with two flags; a character that is neither an ASCII letter nor a digit ends it at once, and a letter sets the vowel flag when `"aeiouAEIOU"` contains it, else the consonant flag. O(n) |
| `valid_counts.kara` | by counts over `to_lowercase()`: the vowels (a `match` with an or-pattern), the letters and the characters that are neither letter nor digit, each counted with `filter().count()`, the rules read off the counts. O(n) |
| `valid_bytes.kara` | by bytes: a `match` on byte ranges (`b'0'..=b'9'`, `b'a'..=b'z' \| b'A'..=b'Z'`), the case bit `0x20` set before the vowel match. O(n) |
| `valid_fold.kara` | a `fold` of the characters into a bit set of what has been seen (1 a vowel, 2 a consonant, 4 a character that is neither letter nor digit); valid at length 3 or more with exactly 3. O(n) |
| `valid_solution.kara` | a Rust solution as LeetCode's Rust users write it: a length guard, then one pass with `is_alphanumeric`, `is_alphabetic` and a `matches!` on the lowercased vowels; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples; then 5000
random words of 1 to 20 characters, each drawn from one of three pools
(letters only, a few letters and the digits, or vowels, consonants,
digits and `@#$`), the valid ones counted and their places folded into
a checksum. `valid.py` mirrors the ★ arm, and its output is
byte-identical.

```
true false false
5000 random words: 2569 valid, checksum 328836714
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the word is checked rule by rule, its length, every
character in a written-out list of the digits and the English letters,
some character in the list of vowels, and some letter not in it. It
draws 3000 random words of 1 to 6 characters from the three pools, all
before any arm answers.

| | property |
|---|---|
| P1 | the verdict is the literal reading's |
| P2 | the word in capitals: the same verdict |
| P3 | the word reversed: the same verdict |
| P4 | `@` added at the end: never valid |
| P5 | `ba` put in front: valid exactly when every character of the word is a digit or a letter |
| P6 | each arm agrees with at least three of the other four |

The differential prints `3000 words, 937 valid: checksum 186994244,
90000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading of the same words with sets of `string.digits`,
`string.ascii_letters` and the vowels gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: capital vowels taken for consonants | P1 382, P2 713, P6 382 |
| M2 | ★: digits refused and symbols let through | P1 374, P4 862, P5 1437, P6 374 |
| M3 | counts: a word of vowels and digits alone allowed | P1 277, P6 277 |
| M4 | counts: two characters enough | P1 115, P6 115 |
| M5 | bytes: the case bit never set, so capital vowels are consonants | P1 382, P2 713, P6 382 |
| M6 | bytes: the digit 9 refused | P1 76, P5 316, P6 76 |
| M7 | fold: the symbol bit ignored | P1 209, P4 1261, P5 458, P6 209 |
| M8 | fold: a symbol sorted with the digits | P1 209, P4 1261, P5 458, P6 209 |
| M9 | solution: four characters needed | P1 180, P5 448, P6 180 |
| M10 | solution: a vowel or a consonant enough | P1 558, P6 558 |

## Benchmarks

The bench runs the ★ arm on 100000 random words of 1 to 20 characters
from the three pools, all drawn before any is checked, each checked 50
rounds over, in all five languages. Kāra's `String.contains` takes a
`Str` pattern, so the ★ arm (as `karac fix` wrote it) builds a
one-character `String` for every letter it looks up; Rust's `contains`
and Go's `ContainsRune` take the character, and C uses `strchr`. Every
implementation prints `100000 words, 50 rounds: checksum 496591904`.

BENCHTAB

## Verification

All five arms print the same output as `valid.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ and fold arms first asked `"aeiouAEIOU".contains(c)` with a
`char`, as Rust allows; `karac check` refuses it with E0200, since
`contains` takes a `Str` pattern, and `karac fix` wrote
`contains(c.to_string())` (and `c.to_ascii_lowercase().to_string()` in
the fold arm). The counts and bytes arms and the differential checked
clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 7 fixes; a second run found nothing left. `struct
Solution {}` was added; `!` became `not` and `&&` became `and`; the
`matches!(c.to_ascii_lowercase(), 'a' | 'e' | 'i' | 'o' | 'u')` macro
became `match c.to_ascii_lowercase() { 'a' | 'e' | 'i' | 'o' | 'u' =>
true, _ => false }`; and in the glue `Solution::` became `Solution.`.
`is_alphanumeric` and `is_alphabetic` were kept as written.
