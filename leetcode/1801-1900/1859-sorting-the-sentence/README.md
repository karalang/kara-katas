# 1859. Sorting the Sentence

A sentence is a list of words that are separated by a single space with
no leading or trailing spaces. Each word consists of lowercase and
uppercase English letters. A sentence can be shuffled by appending the
1-indexed word position to each word then rearranging the words in the
sentence. For example, the sentence `"This is a sentence"` can be
shuffled as `"sentence4 a3 is2 This1"` or `"is2 sentence4 This1 a3"`.
Given a shuffled sentence `s` containing no more than 9 words,
reconstruct and return the original sentence.

```
s = "is2 sentence4 This1 a3"    ->  "This is a sentence"
s = "Myself2 Me1 I4 and3"       ->  "Me Myself and I"
```

**Constraints:** `2 <= s.length <= 200`, `s` consists of lowercase and
uppercase English letters, spaces, and digits from `1` to `9`, the
number of words in `s` is between 1 and 9, the words in `s` are
separated by a single space, `s` contains no leading or trailing spaces.

The arms are `fn sort_sentence(s: String) -> String`.

## Approaches

| file | mechanism |
|---|---|
| `sort_sentence.kara` ★ | nine slots, one for each place a word can take; each word, split off at the spaces, goes to the slot its last character names, without that character, and the slots filled are joined. O(n) |
| `sort_sentence_sort.kara` | the words, as `Str` views into `s`, sorted by `sort_by_key` on their last character, the digit, then each cut short by one and joined. O(n + k log k) for `k` words |
| `sort_sentence_scan.kara` | for each place in turn, the word that `ends_with` its digit, found by a scan of every word, its digit taken off with `strip_suffix`. O(n k) |
| `sort_sentence_bytes.kara` | one walk over the bytes, gathering letters until a digit ends the word and names its slot; the slots' bytes are then laid out with a space between and made a `String` again with `String.from_utf8`. O(n) |
| `sort_sentence_solution.kara` | a Rust solution as LeetCode's Rust users write it (the `&str` words sorted by their last byte and cut short), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 9 lines: LeetCode's two examples; five edges,
one word of one letter (`a`), nine words in reverse, nine in order, two
words differing only in case (`z Z`), and one word as long as allowed,
shown by its length and its ends (`199 KataKa ataabc`); the constraints'
most, nine words of 21 letters each, which with eight spaces fills the
200 allowed, shuffled; and 3000 random cases of 1 to 9 words of 1 to 5
letters of either case, shuffled (`3000 random cases: checksum
788467268`). `sort_sentence.py` mirrors the ★ arm, and its output is
byte-identical. With the fix below, every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

## A compiler bug it found

The sort arm checked clean as first written and ran under `karac
__mir-run`, but compiled it stopped with `called unwrap() on None` at
`words.sort_by_key(|w| w.chars().last().unwrap())`. On a `Vec[Str]`, the
compiled `sort_by`, `sort_by_key` and `retain` handed the closure a
one-word slot holding each element's address, where a shared reference
to a `str` is the view's two words themselves; the closure read the
address as the text's start and the next word on the stack as its
length, so every word looked empty. A sort by `w.len()` left the vector
as it was, and `retain(|w| w.len() > 2)` kept nothing. It is
B-2026-12-03-62 in the compiler's bug ledger, fixed at the place that
makes the closure's argument (`elem_ref_arg`), which now hands such an
element its own place.

The Mend loop: the ★ arm was first written with `s.split(' ')`, which
`karac check` refuses, as Kāra's `split` takes a `Str` pattern (E0200),
and `karac fix` made it `s.split(" ")`. The scan arm was first written
with `word.ends_with(digit)` on a `char`, which `karac fix` made
`digit.to_string()`, and with Rust's `trim_end_matches(digit)`, which
Kāra does not have; the diagnostic points to `strip_suffix`, which takes
off one occurrence and returns an `Option`, and that is written by hand,
as the word is known to end in the digit. The sort and bytes arms check
clean as first written; in the harness, `karac fix` dropped an `as i64`
on a byte. The Rust solution takes 9 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `Vec<&str>` to `Vec[Str]`;
`w.as_bytes()` to `w.bytes()`; the `.collect::<Vec<&str>>()` after the
`map` to `Vec[Str].from_iter(..)` around it; `&w[..w.len() - 1]` to
`w[..w.len() - 1]`; and in the harness, `Solution::` to `Solution.`.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a sentence is shuffled by appending each word's place to it
and rearranging the words, so an answer is right when its words, each
numbered from 1, are the shuffled words rearranged. It runs 2000 random
cases shaped as the harness's, each with one more word for P5. Each arm
meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the shuffled words in reverse order give the same sentence |
| P3 | every letter's case swapped gives the sentence with its case swapped |
| P4 | the sentence holds the same letters, one space fewer than its words, and nothing else |
| P5 | one more word, numbered past the rest and put in front, ends the sentence (a pass at nine words) |
| P6 | the ★ arm's answer |

The one fix it needed was `karac fix` dropping a `*` from a `char` in a
`filter`. All 60,000 checks pass on every arm: `2000 cases: checksum
667796557, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each word kept with its digit | P1 2000, P4 2000, P5 1792, P6 8000 |
| M2 | ★: the words joined with no space | P1 1750, P4 1750, P5 1792, P6 7000 |
| M3 | sort: the words sorted by their first character | P1 1575, P2 412, P3 1518, P5 1394, P6 1575 |
| M4 | sort: each word cut at its first letter, not its digit | P1 2000, P4 2000, P5 1792, P6 2000 |
| M5 | scan: the last place never looked for | P1 2000, P4 2000, P5 1791, P6 2000 |
| M6 | scan: no space before the second word | P1 1750, P4 1750, P5 250, P6 1750 |
| M7 | bytes: the spaces gathered into the words | P1 1750, P2 1750, P4 1750, P5 1792, P6 1750 |
| M8 | bytes: the digit 1 taken as a letter | P1 2000, P2 1366, P4 2000, P5 1791, P6 2000 |
| M9 | solution: the words sorted by their first byte | P1 1575, P2 412, P3 1518, P5 1394, P6 1575 |
| M10 | solution: each word cut to its first letter | P1 1937, P4 1937, P5 1437, P6 1937 |

## Benchmarks

The bench builds 1000 shuffled sentences of 9 words of 1 to 20 letters
once and makes 10^6 calls of the ★ arm, each call's sentence drawn from
the checksum so far, the checksum taking each answer's length and its
middle byte. Each call is handed the sentence itself, not a copy. It
checks clean but for an `as i64` on a byte, which `karac fix` dropped.
Every implementation prints `1000000 calls: checksum 907555679`. C keeps
each word as where it starts and its length, and copies the words once
into the answer; Kāra, Rust, Go and Python make each word a string.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a
machine shared with a test run, Kāra takes 0.94 s against Rust's 0.59 s
(0.59 s with overflow checks on), C's 0.32 s and Go's 0.48 s; Python
takes 2.3 s.
