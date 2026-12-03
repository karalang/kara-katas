# 3210. Find the Encrypted String

You are given a string `s` and an integer `k`. Encrypt the string using
the following algorithm: for each character `c` in `s`, replace `c`
with the `k`th character after `c` in the string (in a cyclic manner).
Return the encrypted string.

```
s = "dart",  k = 3  ->  "tdar"
s = "aaa",   k = 1  ->  "aaa"
```

**Constraints:** `1 <= s.length <= 100`, `1 <= k <= 10^4`, `s` consists
only of lowercase English letters.

## Approaches

Character `i` of the answer is character `(i + k) % n` of `s`, so the
answer is `s` turned left by `k % n`. The arms differ in how they make
that turn.

| file | mechanism |
|---|---|
| `encrypted.kara` ★ | the characters collected into a `Vec[char]` and each read at `(i + k) % n`, the answer collected from a `map` over `0..n`. O(n) |
| `encrypted_rotate.kara` | the characters turned in place by `rotate_left(k % n)` and collected back into a `String`. O(n) |
| `encrypted_slices.kara` | the tail `s[cut..]` and the head `s[..cut]`, with `cut = k % n`, joined in an f-string. O(n) |
| `encrypted_walk.kara` | a cursor starting `k % n` characters in steps round the string once, wrapping to the front at the end, pushing the character under it. O(n) |
| `encrypted_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.as_bytes()`, `k as usize % n`, and each byte read at `(i + k) % n` and turned back into a `char` with `as char`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's two examples and three
more (one letter with the constraints' largest `k`, `k` a whole number
of turns, and `k` past `n`); 100 letters, the constraints' most, turned
by `k` of 1 and of 99, with whether `k` of 100 and of 10^4 give the
string back; then 3000 random strings of 1 to 100 letters from the
first 2 to 26 of the alphabet with `k` of 1 to 10^4, each answer
digested and folded into a checksum. `encrypted.py` mirrors the ★ arm,
and its output is byte-identical.

```
[tdar, aaa, z, abc, leetcode]
yesssytvvkdhnaoldotreniqtzcmvlqaxpsabzazvhxfazwvnwspisbtecftefouiputsckkcyoimkitqubjsjwxqaohwdhdpoav
avyesssytvvkdhnaoldotreniqtzcmvlqaxpsabzazvhxfazwvnwspisbtecftefouiputsckkcyoimkitqubjsjwxqaohwdhdpo true true
3000 random strings: digest sum 1464530, checksum 486204056
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each character replaced by the one reached by stepping
`k` times to the next character, wrapping from the last to the first.
It draws 2000 random strings of 1 to 12 letters from the first 1 to 4
of the alphabet with `k` of 1 to 40, all before any arm answers.

| | property |
|---|---|
| P1 | the string is the literal reading's |
| P2 | `k + n` in place of `k`: the same string |
| P3 | the same letters, in some order |
| P4 | encrypted again with `n - k % n`: `s` itself |
| P5 | encrypted again with 1: the string for `k + 1` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, digest sum 862039: checksum
922256704, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each character read k - 1 places on | P1 1272, P4 1178, P5 1272, P6 1272 |
| M2 | ★: each character read k places back | P1 904, P6 904 |
| M3 | rotate: the string turned right, not left | P1 904, P6 904 |
| M4 | rotate: whole turns taken as n + 1 characters | P1 925, P2 1082, P4 925, P5 177, P6 925 |
| M5 | slices: the head put before the tail | P1 1045, P6 1045 |
| M6 | slices: the cut one character late | P1 1272, P4 1178, P5 1272, P6 1272 |
| M7 | walk: the cursor starting at the front | P1 1045, P6 1045 |
| M8 | walk: the wrap landing on the second character | P1 961, P3 719, P4 1056, P5 253, P6 961 |
| M9 | solution: whole turns taken as n + 1 characters | P1 925, P2 1082, P4 925, P5 177, P6 925 |
| M10 | solution: each byte read k + 1 places on | P1 1272, P4 1178, P5 1272, P6 1272 |

## Benchmarks

The bench runs the ★ arm on 1000 strings of 100 letters, the
constraints' most, with `k` of 1 to 10^4; all drawn before any is
encrypted, each encrypted 500 rounds over, one letter of each answer
folded into the checksum, in all five languages. Every implementation
prints `1000 strings of 100 letters, 500 rounds: letter sum 54787000,
checksum 204312952`.

BENCHTAB

## Verification

All five arms print the same output as `encrypted.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: `rotate_left` on a
`Vec[char]`, a `String` collected from an iterator of `char`, the
slices `s[cut..]` and `s[..cut]` of a `String` inside an f-string, and
`String.push` of a `char`. Writing a probe first, Rust's `&s[1..]` drew
E0001 (a slice is already a view and takes no borrow), and `s.as_bytes()`
drew E0236 naming `.bytes()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 7 fixes; a second run found nothing left. `struct
Solution {}` was added; `s.as_bytes()` became `s.bytes()`; `k as usize
% n` became `k % n`; and in the glue `&String` became `ref String`,
the `s.clone()` passed to the solution became `s`, and `Solution::`
became `Solution.`. The `as char` on each byte passed as written.
