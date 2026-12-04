# 3330. Find the Original Typed String I

Alice meant to type a string, but may have held one key too long, at
most once, so that a letter came out several times. Given the string
`word` that appeared on her screen, return how many strings she might
have meant to type.

```
word = "abbcccc"  ->  5
word = "abcd"     ->  1
word = "aaaa"     ->  4
```

**Constraints:** `1 <= word.length <= 100`, `word` is lowercase English
letters.

## Approaches

| file | mechanism |
|---|---|
| `typed.kara` ★ | the word itself, and one more possible original for each letter equal to the one before it, counted over `word.bytes()`. O(n) |
| `typed_runs.kara` | by runs over a `Vec[char]`: a `while` skips to each run's end, and a run of `m` adds the `m - 1` shorter ways it could have been meant. O(n) |
| `typed_windows.kara` | `windows(2)` over the bytes, the pairs of equal letters counted with `filter(..).count()`, plus one. O(n) |
| `typed_set.kara` | every original spelled out: each run cut to each shorter length with `substring`, the word rebuilt, all gathered with the word itself in a `Set[String]`, and its size read off. O(n^2) |
| `typed_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes().windows(2).filter(..).count() as i32 + 1`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (one letter, and two runs), on one line; then words of 100
letters, the constraints' most (one letter throughout, every letter
different from the last, and drawn from two letters); then 2000 random
words of 1 to 100 letters from the first 1 to 26, folded into a sum and
a checksum. `typed.py` mirrors the ★ arm, and its output is
byte-identical.

```
[5, 1, 4, 1, 3]
[100, 1, 48]
2000 random words: sum 15895, checksum 582082924
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every string left when one stretch of letters is cut
from the word, kept when each letter cut is the letter just before the
stretch, so that one key held too long would type it back; with the
word itself, the distinct ones counted. It draws 2000 random words of 1
to 12 letters from the first 1 to 4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 1 to `n` |
| P3 | the word reversed: the same count |
| P4 | every letter doubled: `n` more |
| P5 | the last letter typed once more: one more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 words, sum 7751: checksum 601014817, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same words, every cut slice checked and the results gathered in
a `set`, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M8 first dropped the rest of the word after a
cut run, which changes no count: each run and each length it is cut to
still give a string of their own, so the set holds as many. It was
replaced by one that rebuilds each cut run one letter longer.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the word as typed not counted | P1 2000, P2 414, P6 2000 |
| M2 | ★: a letter compared with the one two before it | P1 1494, P4 1430, P5 1083, P6 1494 |
| M3 | runs: each run adding all its letters | P1 2000, P2 2000, P6 2000 |
| M4 | runs: the scan moved on one letter, not to the run's end | P1 926, P2 527, P4 1586, P5 917, P6 926 |
| M5 | windows: the pairs that differ counted | P1 1689, P4 2000, P5 2000, P6 1689 |
| M6 | windows: windows of three, all alike | P1 1586, P4 1430, P5 1083, P6 1586 |
| M7 | set: each run also cut away whole | P1 2000, P2 2000, P6 2000 |
| M8 | set: each cut run rebuilt one letter longer | P1 1586, P4 1430, P5 1083, P6 1586 |
| M9 | solution: the word as typed not counted | P1 2000, P2 414, P6 2000 |
| M10 | solution: windows of one, every letter counted | P1 2000, P2 2000, P6 2000 |

## Benchmarks

The bench draws one text of 1000000 letters from the first 3 and runs
the ★ arm on every word of 100 letters in it, the constraints' most,
each copied out into a string of its own as the ★ arm's `substring`
does, in all five languages. Every implementation prints `999901 words
of 100 letters: sum 34036841, checksum 138749434`.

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
in a loop, `word.chars().collect()` into a `Vec[char]`, nested `while`
loops over runs, `substring` and `+` on `String`s, and a `Set[String]`
whose `len()` is the answer. In the windows arm, `bytes.windows(2)`
returns a `Vec`, not an iterator as in Rust, so `.filter(..)` drew
E0236, and `karac fix` added `.into_iter()`. In the differential, `flat_map(|c| [c, c])`, which Rust takes because an
array is `IntoIterator`, drew E0200, and `karac fix` made it `[c,
c].into_iter()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 7 fixes; a second run found nothing left. `struct Solution {}`
was added; `as_bytes()` became `bytes()`; `windows(2)` gained
`.into_iter()`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.`, and `word.clone()` and the closing `as
i64` were dropped. `count() as i32 + 1` passed as written.
