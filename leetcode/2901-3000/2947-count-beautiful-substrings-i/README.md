# 2947. Count Beautiful Substrings I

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

**Constraints:** `1 <= s.length <= 1000`; `1 <= k <= 1000`; `s`
consists of only English lowercase letters.

## Approaches

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | every start, the substring grown one letter at a time over the lent `bytes()`, its vowels and consonants counted as it goes and each checked as it stands. O(n^2) |
| `beautiful_prefix.kara` | by prefix sums: the vowels before each position counted once through a `Set[char]`, so any substring's vowels are a difference and its consonants its length less that; every pair of positions checked. O(n^2) |
| `beautiful_lengths.kara` | by length: a beautiful substring has an even length `2v` with `v * v` divisible by `k`, so only those lengths are tried, each as a window slid along a `Vec[bool]` of vowels. O(n^2) at most, far less when `k` is large |
| `beautiful_map.kara` | in one pass, as the harder 2949 needs: `v * v` is divisible by `k` exactly when `v` is a multiple of the least `m` whose square `k` divides, so earlier prefixes are counted in a `Map` keyed by the balance of vowels less consonants and the vowels modulo `m`. O(n + k) |
| `beautiful_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes()`, a `matches!` for the vowels, and `let (mut v, mut c)` in two nested loops, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
letters, LeetCode's most, with `k` = 1 and `k` = 1000; then a total and
a checksum over 2000 random cases of 1 to 200 letters from the first 2
to 10 of "abecidofug", which takes vowels and consonants in turn, with
`k` from 1 to 1, 10 or 1000. `beautiful.py` mirrors the ★ arm and its
output is byte-identical.

```
2 3 0
15215 106
2000 random cases: 385335 beautiful, checksum 905560012
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring cut out as a `String`, its vowels and
consonants counted letter by letter, kept when they are equal and their
product is divisible by `k`. It draws 1000 random cases of 1 to 14
letters from the first 2 to 10 of "abecidofug", with `k` from 1 to 1, 4
or 30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every vowel and every consonant swapped for another of its kind: the same answer |
| P3 | the string reversed: the same answer |
| P4 | `k` = 1: no fewer |
| P5 | `k` replaced by `m * m`, `m` the least whose square `k` divides: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1000 cases, 3573 beautiful: checksum 90204488,
30000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading of the statement over the same cases gives the
same total and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the balance never checked | P1 1000, P5 184, P6 1000 |
| M2 | ★: 'u' read as a consonant | P1 72, P2 181, P6 72 |
| M3 | prefix: no substring reaching the end | P1 391, P3 345, P6 391 |
| M4 | prefix: the consonants taken as the whole length | P1 568, P6 568 |
| M5 | lengths: the half, not its square, divided by k | P1 73, P5 101, P6 73 |
| M6 | lengths: the whole string never a window | P1 97, P6 97 |
| M7 | map: m the least multiple of k, not of its root | P1 73, P5 101, P6 73 |
| M8 | map: the empty prefix never counted | P1 377, P3 345, P6 377 |
| M9 | solution: 'u' read as a consonant | P1 72, P2 181, P6 72 |
| M10 | solution: each substring's first letter not counted | P1 377, P3 345, P6 377 |

## Benchmarks

The bench draws 120 strings of 1000 letters, LeetCode's most, from
"abecidofug", each with a `k` from 1 to 100, all first, then answers
each 3 times by the ★ arm in all five languages. Every implementation
prints `120 strings of 1000 letters, 3 rounds: checksum 848950956`.

BENCHTAB

## Verification

All five arms print the same output as `beautiful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The lengths arm first counted the vowels in its first window with
`.iter().filter(|v| **v).count()`, as Rust needs: there `iter()` yields
`&bool` and `filter` lends it again as `&&bool`. The check refused the
second `*` (E0209): Kāra's `filter` lends the item once, as a `ref
bool`, so one `*` reaches the `bool`. Its fix dropped the other. The other arms checked
clean as written.

The differential's own helper first made the next consonant with
`((c as u32) + 1) as char`. The check refused the cast (E_INT_AS_CHAR),
as Rust does, since not every integer is a `char`, and named
`char.try_from`; the helper became an explicit `match`.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.as_bytes()` became `s.bytes()`; `let (mut v, mut c)` became `let mut
(v, c)`; `matches!(s[j], b'a' | ..)` became a `match` with `=> true, _
=> false`; `&&` became `and`; the `&str` parameter became `Str`, the
`as i64` widening of the `i32` answer was dropped as lossless, and
`Solution::` took `.`.
