# 2949. Count Beautiful Substrings II

You are given a string `s` and a positive integer `k`.

Let `vowels` and `consonants` be the number of vowels and consonants
in a string.

A string is **beautiful** if:

- `vowels == consonants`.
- `(vowels * consonants) % k == 0`, in other terms the multiplication
  of `vowels` and `consonants` is divisible by `k`.

Return *the number of **non-empty beautiful substrings** in the given
string* `s`.

A **substring** is a contiguous sequence of characters in a string.

**Vowel letters** in English are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

**Consonant letters** in English are every letter except vowels.

```
s = "baeyh", k = 2  ->  2
s = "abba", k = 1   ->  3
s = "bcdf", k = 1   ->  0
```

**Constraints:** `1 <= s.length <= 5 * 10^4`; `1 <= k <= 1000`; `s`
consists of only English lowercase letters.

The statement is 2947's with fifty times the length, so the O(n^2)
scans there no longer fit. With `v` vowels and `v` consonants the
product is `v * v`, and `k` divides `v * v` exactly when `v` is a
multiple of the least `m` whose square `k` divides; a substring is
beautiful when its two ends see the same balance of vowels less
consonants and vowel counts that agree modulo `m`.

## Approaches

| file | mechanism |
|---|---|
| `beauty.kara` ★ | each prefix counted in a `Map[(i64, i64), i64]` keyed by its balance and its vowels modulo `m`, `m` found by trying 1, 2, 3, ..., and each new prefix pairing with every earlier one of its key. O(n + k) |
| `beauty_packed.kara` | the pair packed into one `i64`, `(balance + n) * m + vowels % m`, bumped through `entry().or_insert(0)`, with `m` found from `k`'s prime factors, each to half its power rounded up. O(n + sqrt k) |
| `beauty_sorted.kara` | no hashing: every prefix's pair collected, the pairs sorted, and each run of `c` equal pairs giving `c * (c - 1) / 2`. O(n log n) |
| `beauty_residue.kara` | a `Vec[Map[i64, i64]]` with one map of balances per residue of the vowels modulo `m`, each prefix looking only in its own, reached by `mut ref by_residue[..]`. O(n + k) |
| `beauty_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<(i32, i32), i64>` updated through `entry().or_insert(0)` and `b"aeiou".contains(&c)` over `bytes()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 5 * 10^4
letters, LeetCode's most, with `k` = 1, 4 and 1000; then a total and a
checksum over 2000 random cases of 1 to 500 letters from the first 2
to 10 of "abecidofug", which takes vowels and consonants in turn, with
`k` from 1 to 1, 10 or 1000. `beauty.py` mirrors the ★ arm and its
output is byte-identical.

```
2 3 0
5143552 2564518 47665
2000 random cases: 1523623 beautiful, checksum 526076188
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, as in 2947: every substring cut out as a `String`, its
vowels and consonants counted letter by letter, kept when they are
equal and their product is divisible by `k`. It draws 1000 random cases
of 1 to 14 letters from the first 2 to 10 of "abecidofug", with `k`
from 1 to 1, 4 or 30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every vowel and every consonant swapped for another of its kind: the same answer |
| P3 | the string reversed: the same answer |
| P4 | `k` = 1: no fewer |
| P5 | `k` replaced by `m * m`, `m` the least whose square `k` divides: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, 3345 beautiful: checksum
293676294, 30000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the statement over the same
cases gives the same total and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the empty prefix never counted | P1 347, P3 341, P6 347 |
| M2 | ★: the vowels matched exactly, not modulo m | P1 532, P6 532 |
| M3 | packed: each prime to half its power rounded down | P1 21, P5 21, P6 21 |
| M4 | packed: the last prime dropped | P1 316, P5 316, P6 316 |
| M5 | sorted: the last run never counted | P1 155, P3 228, P6 155 |
| M6 | sorted: a consonant leaves the balance as it was | P1 835, P6 835 |
| M7 | residue: the empty prefix never counted | P1 347, P3 341, P6 347 |
| M8 | residue: the table chosen by the balance | P1 478, P6 478 |
| M9 | solution: the vowels kept modulo k, not l | P1 65, P5 104, P6 65 |
| M10 | solution: each prefix paired with itself | P1 1000, P6 1000 |

## Benchmarks

The bench draws 100 strings of 5 * 10^4 letters, LeetCode's most, from
"abecidofug", each with a `k` from 1 to 1000, all first, then answers
each 3 times by the ★ arm in all five languages: Rust's `HashMap` and
Go's `map` keyed by the pair, C's own open-addressing table. Every
implementation prints `100 strings of 50000 letters, 3 rounds: checksum
74520407`.

BENCHTAB

## Verification

All five arms print the same output as `beauty.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The sorted arm first tested a letter with `matches!(c, 'a' | 'e' |
..)`. The check refused it (E0001): Kāra has no macros, and its fix
wrote `match c { 'a' | 'e' | .. => true, _ => false }`. The residue arm
first took its table as `let table = mut by_residue[..]`, the argument
marker; the check refused that too (E0001), naming `mut ref` for a
borrow to write through, and its fix wrote `mut ref`. The ★ and packed
arms checked clean as written.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`, and the
`use std::collections::HashMap;` went; `HashMap<..>` became `Map[..]`;
`let mut l = 1` was typed `i32`, the type `l * l % k` needs; `let (mut
sum, mut v)` became `let mut (sum, v)`; `0i64` lost its suffix as the
default; `contains(&c)` lost its `&`; the `&str` parameter became
`Str`, and `Solution::` took `.`.
