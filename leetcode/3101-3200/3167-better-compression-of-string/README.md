# 3167. Better Compression of String

You are given a string `compressed` representing a compressed version
of a string: a character followed by its frequency, so that `"a3b1a1c2"`
compresses `"aaabacc"`. A better compression has each character only
once, in alphabetical order, with its total frequency. Return the
better compression of `compressed`.

```
compressed = "a3c9b2c1"  ->  "a3b2c10"
compressed = "c2b3a1"    ->  "a1b3c2"
compressed = "a2b4c1"    ->  "a2b4c1"
```

**Constraints:** `1 <= compressed.length <= 6 * 10^4`; `compressed`
consists only of lowercase English letters and digits; it is a valid
compression, each character followed by its frequency, and the
frequencies are in `[1, 10^4]` with no leading zeroes.

## Approaches

Only each letter's total matters, so the text is read once into 26
totals; the arms differ in how a piece's number is read and where the
totals are kept.

| file | mechanism |
|---|---|
| `better.kara` ★ | one pass over the bytes, a letter closing the piece before it into an `Array[i64, 26]` of tallies and the digits after it read into a number; the tallies written out in order, skipping zeros. O(n) |
| `better_sorted.kara` | the text walked as characters, each digit read with `to_digit`, and the totals kept in a `SortedMap[char, i64]`, whose walk is the order the result needs. O(n log 26) |
| `better_pieces.kara` | the text cut into pieces by index, each piece's number read by `i64.parse` from the slice after its letter, the (letter, count) pairs sorted and each run of one letter summed. O(n + p log p), p pieces |
| `better_fold.kara` | a `fold` over the bytes whose state is the tallies, the current letter and the number being read, closed by one more flush; the tallies then filtered, mapped to their pieces and joined. O(n) |
| `better_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes`, a `[0i64; 26]` count, an inner `while` over the digits after each letter, and the counts pushed with `push_str(&v.to_string())`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (`z10000`; every letter once, backwards); then three texts of up
to 6 * 10^4 characters, the constraints' most (26 letters with counts up
to 10^4; 3 letters with counts up to 9; one letter with counts up to
99), each result and its checksum; then 3000 random texts of up to 30
characters from the first 1 to 6 letters with counts up to 30, folded
into a checksum. `better.py` mirrors the ★ arm, and its output is
byte-identical. The first lines, with the long result cut:

```
a3b2c10 a1b3c2 a2b4c1 z10000 a1b1c1d1e1f1g1h1i1j1k1l1m1n1o1p1q1r1s1t1u1v1w1x1y1z1
a2251765b2105879c2327385 ... y2178175z2188412 (27759037) a49892b50475c49988 (454618394) a1030426 (634010508)
3000 random texts: 21468 characters, checksum 18095429
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the text is expanded to the string it compresses, each
letter written its count of times, and then for each letter from `a`
to `z` the expanded string is scanned and the letter written with how
often it appears, if it does. It draws 2000 random texts of up to 20
characters from the first 1 to 6 letters with counts of 1 to 12, all
before any arm answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | the pieces in the opposite order: the same result |
| P3 | every letter renamed five letters on: the result with its letters renamed the same way |
| P4 | the result compressed again: the result itself |
| P5 | the text written twice: every count in the result doubled |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 texts, 11782 characters in all: checksum
904655918, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same texts, expanded through a
regular expression and counted with `str.count`, gives the same length
and checksum. On a failure it prints the first ten and then the count
by property. The doubling in P5 reads the result's digits without
unwrapping, so a malformed result fails P5 rather than stopping the run.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a piece's count overwrites its letter's tally | P1 1245, P2 1313, P5 1702, P6 1245 |
| M2 | ★: the last piece never tallied | P1 2000, P2 1645, P4 1702, P5 2000, P6 2000 |
| M3 | sorted: a count's digits added, not read as a number | P1 1283, P4 1126, P6 1283 |
| M4 | sorted: a piece's count overwrites the total before it | P1 1245, P2 1313, P5 1702, P6 1245 |
| M5 | pieces: the pieces never sorted | P1 1178, P2 1342, P5 1350, P6 1178 |
| M6 | pieces: each piece written on its own | P1 1493, P5 2000, P6 1493 |
| M7 | fold: each piece counted as 1 | P1 1987, P2 1638, P3 2000, P4 1862, P5 2000, P6 1987 |
| M8 | fold: a letter seen once in all left out | P1 214, P5 214, P6 214 |
| M9 | solution: a piece's count overwrites its letter's tally | P1 1493, P2 1432, P5 2000, P6 1493 |
| M10 | solution: each count's first digit skipped | P1 2000, P4 986, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 40 texts of up to 60000 characters, the
constraints' most, of pieces from the first 1 to 26 letters with counts
of 1 to 10^4, all drawn before any is compressed, each compressed 20
rounds over, in all five languages. Every implementation prints `40
texts of 60000 characters, 20 rounds: 85920 characters, checksum
880116493`.

BENCHTAB

## Verification

All five arms print the same output as `better.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The harness first built the backwards example with
`.collect::[Vec[String]]().join("")`, a turbofish; `karac check`
stopped it (E0001: Kāra has no call-site type arguments), and `karac
fix` rewrote it as `Vec[String].from_iter(..).join("")`. The same run
dropped the `as i64` on the two byte differences in the ★ arm (a `u8`
widens on its own). The differential made the same turbofish slip and
was rewritten the way the fix had shown. The fold arm first wrote
`let (mut tally, letter, count) = ..` twice, `mut` inside the pattern
(E0001: in Kāra `mut` goes before the whole pattern), and `karac fix`
made both `let mut (tally, letter, count) = ..`, dropping a widening
`as i64` in the same run. The sorted and pieces arms checked clean as
written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 9 fixes; a second run found nothing left. `struct
Solution {}` was added; `as_bytes()` became `bytes()`; `[0i64; 26]`
became `[0; 26]`; `&&` became `and`; the `as i64` on a digit was
dropped; `String::new()` became `String.new()`; `(k, &v)` lost its
`&`; the `&` before `v.to_string()` was dropped; and in the glue
`Solution::` became `Solution.`. The `as usize` on the letter's index
and the `as u8` / `as char` casts were kept as written.
