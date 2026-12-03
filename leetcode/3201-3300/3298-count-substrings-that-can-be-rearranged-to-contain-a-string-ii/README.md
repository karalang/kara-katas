# 3298. Count Substrings That Can Be Rearranged to Contain a String II

You are given two strings `word1` and `word2`. A string `x` is called
valid if `x` can be rearranged to have `word2` as a prefix. Return the
total number of valid substrings of `word1`. The memory limits in this
problem are smaller than usual, so you must implement a solution with a
linear runtime complexity.

```
word1 = "bcca", word2 = "abc"      ->  1
word1 = "abcabc", word2 = "abc"    ->  10
word1 = "abcabc", word2 = "aaabc"  ->  0
```

**Constraints:** `1 <= word1.length <= 10^6`, `1 <= word2.length <=
10^4`, both of lowercase English letters.

## Approaches

The same question as 3297 with `word1` ten times longer. A substring is
valid exactly when it holds every letter of `word2` at least as often as
`word2` does, and a longer substring with the same start holds them too,
so every arm keeps a window over `word1` and 26 counts, with no memory
that grows with `word1` beyond its bytes, except in the spots arm's
position lists and the solution's `Vec<char>`.

| file | mechanism |
|---|---|
| `contain.kara` ★ | counted by the end: `short` counts the letter kinds the window still lacks; once none is, the start is pushed right until one is, and the end adds `start`. O(n + m) time, O(26) space |
| `contain_missing.kara` | counted by the start, as 3297's ★ arm: the end is pushed until no copy is missing, repeats and all, and the start adds `n - end + 1`. O(n + m) |
| `contain_check.kara` | no count of what is short: after each end, all 26 counts are checked against `word2`'s, and while the window holds them the start moves past letters it has to spare; the end adds `start + 1`. O(26 n) |
| `contain_spots.kara` | each letter's positions in a list and a pointer per letter, as in 3297; from a start the shortest end is the largest need-th position after it. O(26 n) time, O(n) space |
| `contain_solution.kara` | a Rust solution as LeetCode's Rust users write it: `word1` collected into a `Vec<char>`, the window counted by its right end with a count of the letter kinds still short; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (`word2` longer than `word1`, and a single letter), on one line; a
`word1` of 1000000 letters, the constraints' most, over three letters
against a random `word2` of 10 and of 10000 letters, and 1000000 a's
against 10000 a's, on one line; then 2000 random cases, `word1` of 1 to
12 letters and `word2` of 1 to 4 over three letters, folded into a sum
and a checksum. `contain.py` mirrors the ★ arm, and its output is
byte-identical.

```
[1, 10, 0, 0, 10]
[499985896386, 489842435679, 490051485001]
2000 random cases: substring sum 23626, checksum 430714549
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a substring can be rearranged to begin with `word2`
when, for each letter of `word2`, it has at least as many copies of the
letter as `word2` does, and every substring of `word1` is counted that
way, letter by letter. It draws 2000 random cases, `word1` of 1 to 9
letters and `word2` of 1 to 3, over a, b and c, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to n (n + 1) / 2, and 0 when `word2` is longer than `word1` |
| P3 | `word1` reversed: the same answer |
| P4 | `word2`'s letters sorted: the same answer |
| P5 | one more letter at the end of `word1`: at least as many |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, substring sum 14078: checksum 906337948, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same cases, counting each letter in each
substring, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one start too many counted for each end | P1 2000, P2 482, P6 2000 |
| M2 | ★: one letter kind more taken as short | P1 1213, P6 1213 |
| M3 | missing: one substring too few counted per start | P1 1213, P3 904, P6 1213 |
| M4 | missing: a surplus letter also taken as missing | P1 1673, P2 739, P3 1074, P6 1673 |
| M5 | check: a letter needing one more copy than asked | P1 1213, P6 1213 |
| M6 | check: the window's own start not counted | P1 1213, P3 904, P6 1213 |
| M7 | spots: one copy more of each letter required | P1 1213, P6 1213 |
| M8 | spots: the nearest letter setting the end, not the farthest | P1 1213, P2 586, P3 904, P6 1213 |
| M9 | solution: word1 as long as word2 given up on | P1 45, P6 45 |
| M10 | solution: one letter kind more counted as needed | P1 1213, P6 1213 |

## Benchmarks

The bench runs the ★ arm on 10 cases of a `word1` of 1000000 letters,
the constraints' most, and a `word2` of 1 to 20 letters, both over five
letters, all drawn before any is answered, in all five languages. Every
implementation prints `10 cases of 1000000 letters: substring sum
4999783171891, checksum 418583568`.

BENCHTAB

## Verification

All five arms print the same output as `contain.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written: a `[0; 26]` array
indexed by `c - b'a'` on a byte of `word1.bytes()`, `let c = c - b'a';`
shadowing the loop's byte, a `holds` that asks `(0..26).all(..)` over
two borrowed `Vec`s, and `lack.iter().filter(|l| l > 0).count()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution {}`
was added; both `vec![0; 26]` became `Vec.filled(26, 0)`; each of the
three `c as u8` on a `char` became `c as u32 as u8`; `Vec<char>` became
`Vec[char]`; the `l as i64` was dropped; and in the glue `&String`
became `ref String`, `Solution::` became `Solution.` and both
`.clone()`s were dropped. The early `return 0` when `word1` is the
shorter, `word1` shadowed by its `Vec[char]`, and the `*c` on the loop's
reference passed as written.
