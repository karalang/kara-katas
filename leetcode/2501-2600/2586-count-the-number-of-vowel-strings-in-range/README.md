# 2586. Count the Number of Vowel Strings in Range

You are given a 0-indexed array of strings `words` and two integers
`left` and `right`. A string is called a vowel string if it starts with
a vowel character and ends with a vowel character, the vowels being
`'a'`, `'e'`, `'i'`, `'o'` and `'u'`. Return the number of vowel strings
`words[i]` where `i` belongs to the inclusive range `[left, right]`.

```
words = ["are","amy","u"], left = 0, right = 2                  ->  2
words = ["hey","aeo","mu","ooo","artro"], left = 1, right = 4   ->  3
```

**Constraints:** `1 <= words.length <= 1000`; `1 <= words[i].length <=
10`; `words[i]` holds only lowercase English letters; `0 <= left <=
right < words.length`.

## Approaches

| file | mechanism |
|---|---|
| `vowels.kara` ★ | each word from `left` to `right` read at its first and last character with `chars().next()` and `chars().last()`, a `match` on the five vowels deciding each. O(right - left) |
| `vowels_set.kara` | a `Set[u8]` of the vowels built once, and each word in the range sliced out and looked up in it by the bytes at its two ends |
| `vowels_naive.kara` | every word walked, those outside the range passed over, and each end compared against the five vowels one by one. O(n) |
| `vowels_rec.kara` | recursion: the first word's 0 or 1, from `"aeiou".contains` on each end, plus the count from the next word on. right - left deep |
| `vowels_iter.kara` | iterators: the words `skip`ped and `take`n to the range, `filter`ed on both ends with `is_some_and` handed a vowel-test function, and `count`ed |
| `vowels_solution.kara` | LeetCode's Rust template: `Vec<String>` and `i32` bounds, the range sliced with `..=` over `usize`, each word read through `as_bytes()`, and the vowel test a closure using `matches!` over byte literals; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, then 2000 random lists of 1 to 12 words of 1 to 6 letters and 20
of 1 to 1000 words of 1 to 10 letters, the letters drawn as a vowel
every other draw so both kinds of ends are common, each with a random
range, as a total of the counts and a checksum. `vowels.py` mirrors the
★ arm and its output is byte-identical. The mirror was checked against
a regular expression for a word that starts and ends with a vowel, on
3000 random lists of 1 to 9 words of 1 to 5 letters, and the two agreed
on all of them.

## Check and fix

`check` flagged four of the five Kāra arms as first written, and
`karac fix` carried each in one call; the naive arm was clean.

- The ★ and rec arms bound a word with `let word = words[i];`.
  E_INDEX_MOVE_NON_COPY says a `String` cannot be moved out of an
  index, and since the binding is only read, the fix borrows it: `let
  word = ref words[i];`.
- The rec and iter arms asked `"aeiou".contains(c)` with a `char`. E0200
  says `contains` takes a `Str` pattern, and the fix writes
  `c.to_string()` (two edits in the rec arm, one in the iter arm).
- The set arm wrote `"aeiou".bytes().collect()` and `word.as_bytes()`.
  E0236 says a string's `.bytes()` is a `Slice[u8]` and adaptors need an
  explicit `.iter()`, and that `as_bytes` is spelled `.bytes()`; the fix
  makes both edits.

A second call finds nothing on any of them.

The template wrote `Vec<String>`, `matches!(c, b'a' | ... | b'u')`,
`w.as_bytes()`, `&&`, `struct Solution;` and a `Solution::` call.
`check` reports 5 errors and `karac fix` carries the arm in one call,
reporting 10 edits: `matches!` becomes `match c { b'a' | ... | b'u' =>
true, _ => false }`; `as_bytes()` becomes `bytes()`; `&&` becomes
`and`; the generic brackets and `::` path take Kāra's spelling; the
struct gets its braces; and the adapter's `as i64` widening goes. The
`words[left as usize..=right as usize]` slice and the closing `as i32`
stand. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each word from `left` to `right` counted when it
`starts_with` one of the five one-letter strings "a", "e", "i", "o",
"u" and `ends_with` one of them. It checks 400 random lists of 1 to 8
words of 1 to 4 letters, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the list reversed and the range turned with it: the same answer |
| P3 | every word spelled backwards: the same answer |
| P4 | the range cut in two at its middle: the two counts add up to the answer |
| P5 | every word wrapped in an "e" at each end: every word in the range counted |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 lists, total 389: checksum 832229034,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: u not a vowel | P1 103, P6 103 |
| M3 | ★: the second letter read for the first | P1 126, P3 185, P5 253, P6 126 |
| M6 | ★: each word counted twice | P1 252, P5 400, P6 252 |
| M8 | set: the right end left out | P1 163, P2 119, P4 98, P5 400, P6 163 |
| M9 | set: the middle letter read for the end | P1 96, P3 128, P5 245, P6 96 |
| M10 | set: a left out of the set | P1 112, P6 112 |
| M13 | naive: the left end passed over | P1 164, P2 119, P4 109, P5 400, P6 164 |
| M14 | naive: an end that is not each vowel counted | P1 146, P3 205, P6 146 |
| M15 | naive: y taken for u | P1 110, P6 110 |
| M18 | rec: the last letter read for the first | P1 132, P3 205, P6 132 |
| M19 | rec: every word counted | P1 313, P6 313 |
| M20 | rec: every other word skipped | P1 123, P2 88, P4 69, P5 265, P6 123 |
| M22 | iter: the left end skipped | P1 182, P2 172, P5 199, P6 182 |
| M24 | iter: o not a vowel | P1 87, P6 87 |
| M26 | iter: the words before the range never skipped | P1 108, P2 175, P4 138, P6 108 |
| M30 | solution: either end enough | P1 234, P6 234 |
| M31 | solution: one fewer counted | P1 400, P4 265, P5 400, P6 400 |

P1 and P6 kill all seventeen, P5 eight, P2 five, P4 five and P3 four.
An edit to which letters count as vowels is seen only by P1 and P6:
the properties keep each word's letters, so they agree with any vowel
set.

All thirty-one first edits were killed, but they failed in only 16
distinct ways, since the same slip in the range or the ends fails
alike in every arm. Two duplicates were replaced to reach seventeen
distinct: the ★ arm's right end left out (as M8) gave way to M3, the
second letter read for the first; and the set arm's either end enough
(as M30) to M10, a left out of the set. A first replacement for the
set arm, each word read in capitals with `word.to_uppercase().bytes()`,
does not compile: the borrowed temporary is dropped at the end of the
`let`, which `karac check` reports as E0516. None of the edits that
ran crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Thirteen fail exactly as a
kept edit: either end enough in the ★ and iter arms (M2, M25, as M30);
the first letter read for the last in the ★ arm and an end that is not
each vowel counted or never checked in the naive arm and the template
(M4, M16, M29, as M14); the left end left out or passed over in the ★
and set arms (M5, M11, as M13); u left out of the set arm (M7, as M1);
the right end left out in the naive, rec, iter and template arms (M12,
M17, M23, M27, as M8); and the template's o not a vowel (M28, as M24).
One fails alone: the rec arm taking y as a vowel at the end (M21),
which only 6 of the 400 lists show.

## Verification

Every arm prints the same output as `vowels.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 1.1 to 1.4 s and the differential 0.7 s; under
`karac __mir-llvm-asan` (compile included) the arms take 0.5 to 0.7 s
and the differential 0.7 s.

## Benchmarks

The bench builds 4 lists of 100000 words of 1 to 10 letters once from
its own generator, then makes 50 passes. Each pass sets one word of
every list (picked by the generator) to a new one, then asks every list
about a range drawn from the generator, starting at an offset the
checksum so far picks, and folds each count plus the pass into the
checksum. The lists run to 100 times the constraint's 1000 words so
that the counting outweighs the timer. The bench uses the ★ arm in all
five languages, each reading a word's first and last character (Go by
converting to `[]rune`, C with `strlen`). Every implementation prints
`50 passes over 4 lists of 100000 words: checksum 29305620`.

BENCHTAB
