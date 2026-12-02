# 2950. Number of Divisible Substrings

Each character of the English alphabet has been mapped to a digit as
on an old phone keypad: `a` and `b` to 1; `c`, `d`, `e` to 2; `f`,
`g`, `h` to 3; `i`, `j`, `k` to 4; `l`, `m`, `n` to 5; `o`, `p`, `q` to
6; `r`, `s`, `t` to 7; `u`, `v`, `w` to 8; `x`, `y`, `z` to 9.

A string is **divisible** if the sum of the mapped values of its
characters is divisible by its length.

Given a string `s`, return *the number of **divisible substrings** of*
`s`.

A **substring** is a contiguous non-empty sequence of characters within
a string.

```
word = "asdf"  ->  6
word = "bdh"   ->  4
word = "abcd"  ->  6
```

**Constraints:** `1 <= word.length <= 2000`; `word` consists only of
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `divisible.kara` ★ | every start, the substring grown one letter at a time with its mapped sum kept as it goes, each checked for a sum divisible by its length; a letter's digit found by walking the keys' sizes. O(n^2) |
| `divisible_mean.kara` | by the mean: a sum divisible by its length is a whole mean, and every digit is 1 to 9, so the mean is too; for each mean `a`, equal prefix sums of `digit - a` counted in a `Map`, the digits looked up in a `Map[char, i64]` built from the keys' letters. O(9n) |
| `divisible_prefix.kara` | by prefix sums: the digits read off the string `"11222333444555666777888999"`, the sums before each position built with `scan`, every pair of positions checked. O(n^2) |
| `divisible_table.kara` | the mean counted in a `Vec` instead of a map: the prefix sums of `digit - a` stay within `-8n` to `8n`, so a table offset by `8n` holds them, cleared for each mean by walking the prefixes again; a digit computed as `2 + (at - 2) / 3`. O(9n) |
| `divisible_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `[i32; 26]` table built from the keys' strings, then two nested loops over `as_bytes()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 2000
letters, LeetCode's most, at random and all `z`; then a total and a
checksum over 2000 random cases of 1 to 200 letters from the first 2, 8
or 26 of the alphabet. `divisible.py` mirrors the ★ arm and its output
is byte-identical.

```
6 4 6
13257 2001000
2000 random cases: 5764589 divisible, checksum 242389900
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring cut out, each letter's digit found by
searching the keys' letter groups, kept when the digits' sum is
divisible by the length. It draws 1000 random cases of 1 to 14 letters
from the first 3, 9 or 23 of the alphabet (`a` to `w`, so every letter
has a key above it), all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the word reversed: the same answer |
| P3 | every letter swapped for another on its key: the same answer |
| P4 | every letter moved to the first letter of the next key: the same answer, every sum grown by the length |
| P5 | at least one per letter, at most one per substring |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, 15498 divisible: checksum
757887866, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the statement over the same
cases gives the same total and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. A first M9 lowered every key's digit by one and
survived: it lowers a substring's sum by its length, which leaves
divisibility as it was (the property P4 checks), so it was replaced.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first key given three letters | P1 741, P3 769, P4 741, P6 741 |
| M2 | ★: no single letter counted | P1 1000, P5 563, P6 1000 |
| M3 | mean: a mean of 1 never tried | P1 732, P4 732, P5 358, P6 732 |
| M4 | mean: the empty prefix never counted | P1 1000, P2 563, P5 209, P6 1000 |
| M5 | prefix: the keypad's digits one letter late | P1 741, P3 769, P4 741, P6 741 |
| M6 | prefix: no single letter counted | P1 1000, P5 563, P6 1000 |
| M7 | table: 'c' read as a 1 | P1 502, P3 616, P4 666, P6 502 |
| M8 | table: the counts never cleared between means | P1 977, P2 756, P4 862, P5 905, P6 977 |
| M9 | solution: each key's digit doubled | P1 837, P6 837 |
| M10 | solution: no substring reaching the end | P1 1000, P2 563, P5 204, P6 1000 |

## Benchmarks

The bench draws 20 words of 2000 random letters, LeetCode's most, all
first, then answers each twice by the ★ arm in all five languages.
Every implementation prints `20 words of 2000 letters, 2 rounds:
checksum 451231920`.

BENCHTAB

## Verification

All five arms print the same output as `divisible.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The prefix arm first built its sums with Rust's `scan`, `|total, v| {
*total += v; Some(*total) }`. The check refused it (E0200) and said
why: Kāra's `scan` closure takes the state by value and returns
`Some((next_state, item))`, where Rust's lends the state to be written
in place. Its fix rewrote the closure as `|total, v| { let total =
total + v; Some((total, total)) }`. The other arms checked clean as
written.

LeetCode's Rust template took 5 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`word.as_bytes()` became `word.bytes()`; the `&str` parameter became
`Str`, the `as i64` on the `i32` answer was dropped as lossless, and
`Solution::` took `.`. The `[0i32; 26]` table, its `usize` index casts
and the `(j - i + 1) as i32` divisor passed as written.
