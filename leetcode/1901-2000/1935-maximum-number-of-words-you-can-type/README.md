# 1935. Maximum Number of Words You Can Type

There is a malfunctioning keyboard where some letter keys do not work.
All other keys on the keyboard work properly. Given a string `text` of
words separated by a single space (no leading or trailing spaces) and a
string `brokenLetters` of all distinct letter keys that are broken,
return the number of words in `text` you can fully type using this
keyboard.

```
text = "hello world", brokenLetters = "ad"  ->  1
text = "leet code", brokenLetters = "lt"    ->  1
text = "leet code", brokenLetters = "e"     ->  0
```

**Constraints:** `1 <= text.length <= 10^4`, `0 <= brokenLetters.length
<= 26`; `text` is words of lowercase English letters separated by single
spaces, with no leading or trailing space; `brokenLetters` is distinct
lowercase English letters.

The arms are `fn can_be_typed_words(text: String, broken_letters:
String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `can_be_typed_words.kara` ★ | the broken letters gathered in a `Set[char]`, and the words of `split(" ")` that have none of them counted with `filter` and `count`. O(n + k) |
| `can_be_typed_words_bits.kara` | the broken letters as bits of a mask and each word's letters as another, a word typed when the two share no bit. O(n + k) |
| `can_be_typed_words_scan.kara` | one pass over the bytes, a word spoiled at its first broken letter and counted at the space or the end that closes it unspoiled. O(n + k) |
| `can_be_typed_words_words.kara` | the words gathered in a list, less those that `contains` some broken letter. O(n · k) |
| `can_be_typed_words_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `vec![false; 26]` of broken letters, and `split_whitespace` filtered by `bytes().all`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 1 0`);
five edges, one letter with nothing broken, one letter broken, every
letter broken, the middle of three words broken, and one word of five
spoiled (`1 0 0 2 4`); the constraints' most, a text of 10^4 letters and
spaces in words of up to 5 letters, with 1, 5 and 13 letters broken
(`10000 letters and spaces: 2208 1326 500`); and 3000 random cases, up
to 40 letters and spaces in words of 1 to 6 letters from the first 2 to
8, with 0 to 8 broken (`3000 random cases: checksum 952007911`).
`can_be_typed_words.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, the words found by a regular
expression and each kept when none of the broken letters is in it,
agrees with it on every case. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, mask and scan arms and the harness check clean as
first written. The words arm asked `w.contains(c)` with a `char`; check
refuses it with E0200, as `contains` takes a `Str` pattern, and `karac
fix` makes it `w.contains(c.to_string())`, 1 fix. The Rust solution
takes 7 fixes by `karac fix`'s count, and its diff is: `struct Solution
{}` added; `Vec<bool>` to `Vec[bool]` and `vec![false; 26]` to
`Vec.filled(26, false)`; `w.bytes().all(..)` to
`w.bytes().iter().all(..)` and `!` to `not`; and in the harness, the
answer's `as i64` dropped. Its `for c in broken_letters.bytes()`, the
`as usize` indexes and the `count() as i32` stay as written. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the text walked a character at a time, each word built up
until a space or the end, and kept when no letter of it equals any
broken letter. It runs 2000 random cases drawn as the harness's random
ones are. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the words in another order |
| P3 | every letter renamed by one shuffle of the alphabet, in the text and the broken letters alike |
| P4 | the text twice over, joined by a space, gives twice the answer |
| P5 | no more than the words, all of them with nothing broken, and never more with one more letter broken |
| P6 | the ★ arm's answer |

As first written, check refused its renaming closure, `|s: String| ->
String { .. }`, with E0001, as a closure does not declare its return
type; `karac fix` moves the type to the binding, `let rename: Fn(ref
String) -> String = |s: String| { .. }`, 2 fixes by its count. All
60,000 checks pass on every arm: `2000 cases: checksum 944227677, 60000
checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`. Python, over the same cases,
gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a word refused only when every letter of it is broken | P1 692, P6 2768 |
| M2 | ★: the first broken letter left out of the set | P1 291, P6 1164 |
| M3 | mask: a word's letters gathered by exclusive or, so a letter twice cancels | P1 294, P6 294 |
| M4 | mask: a word counted unless it holds every broken letter | P1 871, P5 38, P6 871 |
| M5 | scan: a word's spoiling carried on past its space | P1 709, P2 499, P4 407, P6 709 |
| M6 | scan: the last word never counted | P1 1536, P2 326, P4 1536, P5 2000, P6 1536 |
| M7 | words: a word refused only when it holds every broken letter | P1 1088, P5 2000, P6 1088 |
| M8 | words: the count of spoiled words stopped at the first | P1 703, P4 908, P6 703 |
| M9 | solution: the first word never counted | P1 1499, P2 330, P4 1499, P5 2000, P6 1499 |
| M10 | solution: the broken letters never marked | P1 908, P6 908 |

## Benchmarks

The bench draws ten texts of 10^4 letters and spaces, in words of up to
7 letters, once, and makes 5000 calls of the ★ arm, each with the text
the checksum so far picks and 0 to 8 broken letters drawn from a shuffle
of the alphabet. Rust gathers the broken letters in a `HashSet<char>`
and Go in a `map[rune]bool`; C marks them in a 256-entry table. Every
implementation prints `5000 calls: checksum 972547234`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.67 s against Rust's 0.52 s (0.54 s with overflow checks
on), C's 0.10 s and Go's 0.60 s; Python takes 4.1 s.
