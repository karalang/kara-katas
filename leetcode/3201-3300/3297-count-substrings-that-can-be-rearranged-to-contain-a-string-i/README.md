# 3297. Count Substrings That Can Be Rearranged to Contain a String I

You are given two strings `word1` and `word2`. A string `x` is called
valid if `x` can be rearranged to have `word2` as a prefix. Return the
total number of valid substrings of `word1`.

```
word1 = "bcca", word2 = "abc"      ->  1
word1 = "abcabc", word2 = "abc"    ->  10
word1 = "abcabc", word2 = "aaabc"  ->  0
```

**Constraints:** `1 <= word1.length <= 10^5`, `1 <= word2.length <=
10^4`, both of lowercase English letters.

## Approaches

A substring is valid exactly when it holds every letter of `word2` at
least as often as `word2` does, and a longer substring with the same
start holds them too. So for each start there is a shortest valid end,
and every end after it counts.

| file | mechanism |
|---|---|
| `rearranged.kara` ★ | a sliding window: for each start the end is pushed until no letter is missing, and the start adds `n - end + 1`; the end never moves back. O(n + m) |
| `rearranged_prefix.kara` | prefix counts of every letter, and for each start the shortest end by binary search over a closure that asks whether a window holds `word2`'s letters. O(26 n log n) |
| `rearranged_right.kara` | counted by the end: the start is pushed while the window would still hold `word2`'s letters without it, and the end adds `start + 1`. O(n + m) |
| `rearranged_spots.kara` | each letter's positions in a list and a pointer per letter; from a start the shortest end is the largest need-th position after it. O(26 n) |
| `rearranged_solution.kara` | a Rust solution as LeetCode's Rust users write it: the window counted by its right end, with a count of the letter kinds still short; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (`word2` longer than `word1`, and a single letter), on one line; a
`word1` of 100000 letters, the constraints' most, over three letters
against a random `word2` of 10 and of 10000 letters, and 100000 a's
against 10000 a's, on one line; then 2000 random cases, `word1` of 1 to
12 letters and `word2` of 1 to 4 over three letters, folded into a sum
and a checksum. `rearranged.py` mirrors the ★ arm, and its output is
byte-identical.

```
[1, 10, 0, 0, 10]
[4998520631, 4038004462, 4050135001]
2000 random cases: substring sum 23104, checksum 295836009
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring of `word1`, and `word2`'s letters taken
out of it one by one, each from wherever it first appears; the
substring counts when every letter is found. It draws 2000 random
cases, `word1` of 1 to 8 letters and `word2` of 1 to 3, over a, b and
c, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to n (n + 1) / 2, and 0 when `word2` is longer than `word1` |
| P3 | `word1` reversed: the same answer |
| P4 | `word2` reversed: the same answer |
| P5 | the letters renamed a to b, b to c, c to a in both: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, substring sum 10454: checksum 595674148, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same cases, over every substring, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one substring too few counted per start | P1 1112, P3 809, P6 1112 |
| M2 | ★: a surplus letter also taken as missing | P1 1580, P2 675, P3 1016, P6 1580 |
| M3 | prefix: the search never reaching the whole word | P1 511, P2 72, P3 635, P6 511 |
| M4 | prefix: a letter needing one more copy than asked | P1 1112, P6 1112 |
| M5 | right: the window's own start not counted | P1 1112, P3 809, P6 1112 |
| M6 | right: letters word2 lacks counted as short | P1 1112, P6 1112 |
| M7 | spots: one copy more of each letter required | P1 1112, P6 1112 |
| M8 | spots: the end taken at the last letter, not after it | P1 1112, P2 194, P3 809, P6 1112 |
| M9 | solution: one letter more counted as needed | P1 1112, P6 1112 |
| M10 | solution: the end counted, not the start | P1 1697, P2 79, P6 1697 |

## Benchmarks

The bench runs the ★ arm on 90 cases of a `word1` of 100000 letters,
the constraints' most, and a `word2` of 1 to 20 letters, both over five
letters, all drawn before any is answered, in all five languages. Every
implementation prints `90 cases of 100000 letters: substring sum
449808680848, checksum 415346268`.

BENCHTAB

## Verification

All five arms print the same output as `rearranged.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

The four arms of my own take each letter's index as `c - b'a'` on a byte
of `word1.bytes()`, into a `[0; 26]` array or a `Vec` of 26; the prefix
arm's `holds` is a closure over the prefix counts, the letter list and
the loop's `start`, called inside the binary search; the spots arm fills
`Vec.filled(26, Vec.new())` from `text.iter().enumerate()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 10 fixes; a second run found nothing left. `struct Solution {}`
was added; `filter(|&&c| c > 0)` lost its `&&`; `word1.as_bytes()`
became `word1.bytes()`; the `0i64` suffix and the `l as i64` were
dropped; and in the glue `&String` became `ref String`, `Solution::`
became `Solution.` and both `.clone()`s were dropped. The `[0i32; 26]`
array and its `(b - b'a') as usize` indexes passed as written.
