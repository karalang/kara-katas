# 3174. Clear Digits

You are given a string `s`. Your task is to remove all digits by doing
this operation repeatedly: delete the first digit and the closest
non-digit character to its left. Return the resulting string after
removing all digits. The input is generated such that it is possible to
delete all digits.

```
s = "abc"   ->  "abc"
s = "cb34"  ->  ""
```

**Constraints:** `1 <= s.length <= 100`, `s` consists only of lowercase
English letters and digits, and it is possible to delete all digits.

## Approaches

Deleting the first digit with the letter nearest its left is the same
as matching every digit with the nearest letter on its left that no
earlier digit took: a stack of letters.

| file | mechanism |
|---|---|
| `digits.kara` ★ | the result kept as a `String` used as a stack: a letter pushed, a digit popping the letter nearest it. O(n) |
| `digits_count.kara` | walked from the right with a count of digits owed: a letter met while any is owed pays one off, the others are kept and put back in order. O(n) |
| `digits_marks.kara` | each digit marked gone together with the nearest letter on its left not already gone, found by walking back over the bytes; the bytes left unmarked are the result. O(n^2) at worst |
| `digits_fold.kara` | a `fold` over the characters whose state is a `Vec[char]` used as the stack, joined at the end. O(n) |
| `digits_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `String` stack, `c.is_digit(10)` deciding; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and three
more (`"ab12"`, two digits clearing two letters nested; `"ab1c2d"`,
digits between letters; `"a1b2c3xyz"`, each letter cleared by the digit
after it); then 20000 random strings of 1 to 100 characters, the
constraints' longest, from the first 1 to 26 letters with digits drawn
0 to 59 times in 100 only while letters outnumber the digits so far,
every result folded into a checksum. `digits.py` mirrors the ★ arm, and
its output is byte-identical.

```
"abc" "" "" "ad" "xyz"
20000 random strings: 463858 characters, checksum 212157713
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: while a digit is left, the first digit is found, then
the closest letter to its left, and both are taken out of the string,
which is rebuilt each time. It draws 2000 random strings of 1 to 16
characters from the first 1 to 4 letters, a digit 45 times in 100 while
letters outnumber the digits so far, all before any arm answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | every letter renamed five letters on: the result renamed the same way |
| P3 | `"xyz"` written in front: `"xyz"` in front of the result |
| P4 | the result cleared again: the result itself, with no digit left |
| P5 | every digit changed to another (three on, mod 10): the same result |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 5359 characters in all: checksum
835241457, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, the same rebuild
after each deletion, gives the same count and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 first took the stack's first letter with
`remove_first()`, which on a `Vec` in Kāra takes one argument, so it
did not typecheck; it was swapped for a lone kept letter never
cleared.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a digit kept in the result | P1 1704, P4 1704, P5 1704, P6 1704 |
| M2 | ★: a digit clears nothing | P1 1704, P6 1704 |
| M3 | count: a digit owing two letters | P1 1051, P3 1362, P6 1051 |
| M4 | count: the letters kept left in reverse | P1 735, P3 2000, P4 735, P6 735 |
| M5 | marks: a gone letter not skipped on the walk back | P1 858, P6 858 |
| M6 | marks: a letter at the very start never cleared | P1 1147, P3 1147, P6 1147 |
| M7 | fold: a lone kept letter never cleared | P1 1147, P3 1147, P6 1147 |
| M8 | fold: a digit pushed as well | P1 1704, P4 1704, P5 1704, P6 1704 |
| M9 | solution: a digit clears nothing | P1 1704, P6 1704 |
| M10 | solution: every character counted as a digit | P1 1761, P3 2000, P6 1761 |

## Benchmarks

The bench runs the ★ arm on 30000 strings of 100 characters, the
constraints' longest, from the first 1 to 26 letters with a digit 0 to
49 times in 100 while letters outnumber the digits so far, all drawn
before any is answered, each answered 12 rounds over, in all five
languages. Every implementation prints `30000 strings of 100
characters, 12 rounds: 18840144 characters, checksum 351560806`.

BENCHTAB

## Verification

All five arms print the same output as `digits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 3 fixes; a second run found nothing left. `struct
Solution {}` was added; `String::new()` became `String.new()`; and in
the glue `Solution::` became `Solution.`. `c.is_digit(10)` was kept as
written.
