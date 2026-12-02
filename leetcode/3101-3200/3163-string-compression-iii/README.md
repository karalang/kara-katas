# 3163. String Compression III

Given a string `word`, compress it using the following algorithm. Begin
with an empty string `comp`. While `word` is not empty, remove a
maximum length prefix of `word` made of a single character `c`
repeating at most 9 times, and append the length of the prefix followed
by `c` to `comp`. Return the string `comp`.

```
word = "abcde"             ->  "1a1b1c1d1e"
word = "aaaaaaaaaaaaaabb"  ->  "9a5a2b"
```

**Constraints:** `1 <= word.length <= 2 * 10^5`, `word` consists only
of lowercase English letters.

## Approaches

Each prefix taken is a run of one letter cut at 9, so the text is every
run of the word written as nines and a remainder. The arms differ in
where the cut is made: inside the scan, after a whole run is found, or
in a fold's state.

| file | mechanism |
|---|---|
| `compress.kara` ★ | over the word's bytes: at each start the run is extended while it is under 9 and the next byte matches, and its length digit and letter are pushed. O(n) |
| `compress_runs.kara` | each whole run found first, then written out as `left.min(9)` pieces through `to_string`. O(n) |
| `compress_fold.kara` | a `fold` over the characters whose state is the text so far, the letter being counted and its count, flushed by a helper when the letter changes or the count reaches 9, and once more at the end. O(n) |
| `compress_cursor.kara` | a `peekable` cursor over the characters: the count grows while the peeked character is the same and under 9, and the digit comes from `char.from_digit`. O(n) |
| `compress_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes`, an inner `while` on `j` under 9 ahead of `i`, and `push_str(&(j - i).to_string())`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one letter; a run of 9; a run of 19); then three words of 2 *
10^5 letters, the constraints' longest (one letter throughout; runs over
3 letters, each letter kept from the one before 95 times in 100; 26
letters kept 10 times in 100), each compressed length and checksum;
then 3000 random words of 1 to 30 letters from the first 1 to 4, folded
into a checksum. `compress.py` mirrors the ★ arm, and its output is
byte-identical.

```
1a1b1c1d1e 9a5a2b 1z 9c 9d9d1d
44446 (941864832) 50798 (410736342) 345756 (390366132)
3000 random words: 24802 characters, checksum 717595504
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: while the word is not empty, the longest prefix of at
most 9 copies of one letter is found by trying 9, 8, ... down to 1 and
checking every letter of each, removed, and its length and letter
appended. It draws 2000 random words of 1 to 30 letters from the first 1
to 4, each letter kept from the one before 60 times in 100, all before
any arm answers.

| | property |
|---|---|
| P1 | the text is the literal reading's |
| P2 | the text read back, each count times its letter, is the word |
| P3 | every letter renamed five letters on: the text with its letters renamed the same way |
| P4 | the word written twice: no longer than twice the text |
| P5 | a `z` appended: the text with `1z` appended |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, 16588 characters in all: checksum
464445937, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same words, each run from
`itertools.groupby` cut into pieces of 9, gives the same length and
checksum. On a failure it prints the first ten and then the count by
property. Reading back takes a count that is not a digit as 0, so a
malformed text fails P2 rather than stopping the run.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3 and M8 replace a third edit to the ★ arm and
to the fold arm, so that each arm has two. M4, M6 and M10 first stopped
the differential itself: after a two-digit count its read-back took a
letter for a count and unwrapped `None`. The read-back now takes such a
count as 0, and the ten were run again before the two replacements.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: runs cut at 8 rather than 9 | P1 734, P6 734 |
| M2 | ★: a run extended over letters that differ | P1 1928, P2 1299, P4 246, P5 1952, P6 1928 |
| M3 | cursor: every run written with the letter a | P1 1352, P2 1352, P3 2000, P5 2000, P6 1352 |
| M4 | runs: runs cut at 10 rather than 9 | P1 619, P2 619, P4 254, P6 619 |
| M5 | runs: a run of one written as two | P1 1112, P2 1112, P5 2000, P6 1112 |
| M6 | fold: a count let reach 10 | P1 619, P2 619, P4 254, P6 619 |
| M7 | fold: a new run counted from 0 | P1 2000, P2 2000, P5 2000, P6 2000 |
| M8 | solution: the letter after each run skipped | P1 1654, P2 1654, P5 1672, P6 1654 |
| M9 | cursor: the count stepped by 2 | P1 1910, P2 1910, P6 1910 |
| M10 | solution: runs cut at 10 rather than 9 | P1 619, P2 619, P4 254, P6 619 |

## Benchmarks

The bench runs the ★ arm on 24 words of 200000 letters, the
constraints' longest, from the first 1 to 26 letters with each letter
kept from the one before 0 to 95 times in 100, all drawn before any is
compressed, each compressed 3 rounds over, in all five languages. Every
implementation prints `24 words of 200000 letters, 3 rounds: 12841710
characters, checksum 556763889`.

BENCHTAB

## Verification

All five arms print the same output as `compress.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm was first written with `word.as_bytes()`, Rust's name; `karac
check` stopped it with E0236 (a string's UTF-8 bytes are `.bytes()`, a
`Slice[u8]`), and one `karac fix` run made it `word.bytes()`. The same
run dropped the `as i64` on a byte in the harness's checksum fold (a
`u8` widens on its own). The cursor arm compared `chars.peek()`, an
`Option[ref char]`, with `Some(c)` (E0208); `karac fix` added
`.cloned()`. Its `chars.next();`, which skips the peeked character,
drew a `must_use` warning that `karac fix` does not change, and was
written `let _ = chars.next();` as the warning's help says. The
differential's renaming wrote `c as u8` on a `char`
(E_CHAR_AS_NARROW_INT), and `karac fix` made it `c as u32 as u8`. The
runs and fold arms checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 7 fixes; a second run found nothing left. `struct
Solution {}` was added; `as_bytes()` became `bytes()`;
`String::new()` became `String.new()`; the two `&&` became `and`; the
`&` before `(j - i).to_string()` was dropped; and in the glue
`Solution::` became `Solution.`. The `as char` on the byte was kept as
written.
