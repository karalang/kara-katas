# 3120. Count the Number of Special Characters I

You are given a string `word`. A letter is called **special** if it
appears both in lowercase and uppercase in `word`. Return the number
of special letters in `word`.

```
word = "aaAbcBC"  ->  3
word = "abc"      ->  0
word = "abBCab"   ->  1
```

**Constraints:** `1 <= word.length <= 50`; `word` consists of only
lowercase and uppercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `special.kara` ★ | two `[false; 26]` tables of flags, one per case, raised as the word is read; the letters with both flags up are counted. O(n) |
| `special_mask.kara` | two bit masks over the word's bytes, a bit per letter for each case; the count of ones in their AND. O(n) |
| `special_set.kara` | the word's letters in a `Set[char]`; a lower-case letter is special when its upper-case form is in the `Set` too. O(n) |
| `special_scan.kara` | no tables: each of the 26 letters looked for in the word with `contains`, in both cases. O(26 n) |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashSet<char>` of the word, then `'a'..='z'` walked and each letter checked in both cases; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a word of
100000 letters over the whole alphabet, a fifth upper case; then 20000
random words of 1 to 50 letters over the first 1 to 26 letters, upper
case with a chance of 0 to 10 in 10, the special letters summed and a
checksum. The long word goes past the constraints' 50 letters. `special.py` mirrors the ★ arm, and
its output is byte-identical.

```
3 0 1
26
20000 random words: special sum 52077, checksum 326943723
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of places is looked at, and a letter is
special when one place holds it in lower case and the other in upper
case; the letters so found, each once, are counted. It draws 2000
random words of 1 to 20 letters over the first 1 to 8 letters of the
alphabet, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | every letter's case swapped: the same count |
| P3 | no fewer than none, nor more than half the letters, nor more than 26 |
| P4 | the word read backwards: the same count |
| P5 | the word followed by its upper- and lower-case copies: every letter it uses is special |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, special sum 2231: checksum
52354845, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same words, a set of every
lower-case letter with an upper-case partner anywhere, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a letter seen in either case counted | P1 1674, P3 602, P6 1674 |
| M2 | ★: a lower-case flag flipped at each sight, not raised | P1 581, P2 646, P5 1681, P6 581 |
| M3 | mask: the letters in one case only counted | P1 1808, P3 450, P5 2000, P6 1808 |
| M4 | mask: an upper-case letter marked one letter on | P1 865, P2 611, P5 2000, P6 865 |
| M5 | set: upper-case letters counted as their own pair | P1 1670, P2 1551, P3 513, P5 2000, P6 1670 |
| M6 | set: the pair looked for in lower case | P1 1021, P2 1551, P3 209, P6 1021 |
| M7 | scan: only the upper-case form looked for | P1 1038, P2 1551, P3 238, P6 1038 |
| M8 | scan: the letter a left out of the alphabet | P1 629, P5 1689, P6 629 |
| M9 | solution: either case enough | P1 1674, P3 602, P6 1674 |
| M10 | solution: the walk started at b | P1 629, P5 1689, P6 629 |

## Benchmarks

The bench runs the ★ arm on 20 words of 200000 letters, built first,
over the first 26 down to 7 letters and upper case with a chance of 0
to 10 in 10, counted 5 rounds over, in all five languages, every
answer folded into the checksum. Every implementation prints `20
words of 200000 letters, 5 rounds: checksum 977645688`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The harness first built each letter with `Char.from_u32(..)`; `karac
check` names the unknown `Char` with E0100 and asks whether `char` was
meant. Written `char.from_u32(..).unwrap()`, it is refused with E0236,
which says to write `char.try_from(n)` and add `.ok()` for Rust's
`Option`; `karac fix` made that change. The scan arm first passed a
`char` to `String.contains`; `karac check` refuses it with E0200, which
says to write `c.to_string()`, and `karac fix` made that change on both
calls. The ★, mask and set arms checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 12 fixes; a second run found nothing left. `struct
Solution {}` was added; the `use std::collections::HashSet` line was
dropped and `HashSet<char>` became `Set[char]`; `s.contains(&c)`
became `s.contains(c)` (and the same for the upper-case form); `&&`
became `and`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.`, and the `.clone()` of the word and
the `as i64` on the result were dropped.
