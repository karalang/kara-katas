# 1930. Unique Length-3 Palindromic Subsequences

Given a string `s`, return the number of unique palindromes of length
three that are a subsequence of `s`. Note that even if there are
multiple ways to obtain the same subsequence, it is still only counted
once. A palindrome is a string that reads the same forwards and
backwards. A subsequence of a string is a new string generated from the
original string with some characters (can be none) deleted without
changing the relative order of the remaining characters. For example,
`"ace"` is a subsequence of `"abcde"`.

```
s = "aabca"    ->  3     "aba", "aaa", "aca"
s = "adc"      ->  0
s = "bbcbaba"  ->  4     "bbb", "bcb", "bab", "aba"
```

**Constraints:** `3 <= s.length <= 10^5`, `s` consists of only lowercase
English letters.

The arms are `fn count_palindromic_subsequence(s: String) -> i64`. A
palindrome of three is an outer letter, a middle letter and the outer
letter again, so it is found exactly when some place of its middle
letter lies strictly between the outer letter's first and last places.

## Approaches

| file | mechanism |
|---|---|
| `count_palindromic_subsequence.kara` ★ | each letter's first and last places in one pass, then, for each outer letter, the different letters strictly between them marked in 26 flags. O(26n) |
| `count_palindromic_subsequence_prefix.kara` | each letter's count in every prefix, a list of `n + 1` lists of 26; a middle letter lies between an outer letter's ends when its count grows from just after the first to just before the last. O(26n) |
| `count_palindromic_subsequence_masks.kara` | each place taken as the middle: the letters before it as a bit mask, the letters after it as counts, and every letter on both sides gets the middle letter's bit in its own mask; the answer is the masks' bits counted. O(26n) |
| `count_palindromic_subsequence_set.kara` | every palindrome found, by `position` and `rposition` for each outer letter, put in a `Set[String]` of its three letters. O(26n) |
| `count_palindromic_subsequence_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ search over `b'a'..=b'z'` with `position` and `rposition`, a `[false; 26]` for the middles), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 0 4`);
five edges, one letter three times, the shortest palindrome of two
letters, three letters and no palindrome, a palindrome of five, and the
alphabet followed by the alphabet backwards (`1 1 0 3 325`); the
constraints' most, 10^5 letters, all `a`, at random, and `ab` over and
over (`the most: 1 676 4`); and 3000 random strings of 3 to 12 letters
from the first 1 to 5 of the alphabet (`3000 random cases: 10157
palindromes in all, checksum 228911703`).
`count_palindromic_subsequence.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every three places tried,
agrees with it on 3000 more random strings. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 9 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `s.as_bytes()` to `s.bytes()`; `let mut ans
= 0` to `let mut ans: i32 = 0`, as the answer is an `i32`; `|&x|` to
`|x|` twice and `|&&x|` to `|x|`; and in the harness, `Solution::` to
`Solution.`, `s.clone()` to `s` and the answer's `as i64` dropped. Its
`b'a'..=b'z'` and `[false; 26]` stay as written, and so does its
`seen[(b[k] - b'a') as usize]` (B-2026-12-02-215). Every arm's output
matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every subsequence of three places tried, and each that reads
the same backwards kept once in a `Set[String]`. It runs 2000 random
strings drawn as the harness draws them. Each arm meets six properties
on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the letters backwards |
| P3 | the letters renamed by the alphabet shuffled at random |
| P4 | the string twice over: with `k` different letters, `k * k` less the letters there only once, as each letter is outside every letter but, when it is there only once, itself |
| P5 | at most `k * k`, and none when no letter comes twice |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 917802130, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the outer letter's first place counted as a middle | P1 657, P4 919, P6 2628 |
| M2 | ★: the first place overwritten at each sighting | P1 1792, P4 2000, P6 7168 |
| M3 | prefix: the outer letter's last place counted as a middle | P1 969, P4 919, P6 969 |
| M4 | prefix: an outer letter needing three sightings | P1 657, P4 919, P6 657 |
| M5 | masks: an outer letter needing two places after the middle | P1 1192, P2 653, P4 919, P6 1192 |
| M6 | masks: only the last letter remembered before the middle | P1 820, P2 560, P4 1084, P6 820 |
| M7 | set: the place before the last sighting never a middle | P1 926, P2 441, P4 223, P6 926 |
| M8 | set: only the middle letter kept, not the palindrome | P1 930, P4 1549, P6 930 |
| M9 | solution: an outer letter needing two places between its ends | P1 461, P6 461 |
| M10 | solution: the outer letter's first place counted as a middle | P1 657, P4 919, P6 657 |

## Benchmarks

The bench builds 20 strings of 10^5 letters at random once and makes 150
calls of the ★ arm, each call's string drawn from the checksum so far.
Each call is handed the string itself, not a copy, and allocates its 26
flags for each outer letter, as the ★ arm does: a `Vec` in Kāra and
Rust, a `calloc`ed block in C and a `make`d slice in Go. It checks clean
as first written. Every implementation prints `150 calls: checksum
592004581`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.32 s against Rust's 0.45 s (0.36 s with
overflow checks on), C's 0.12 s and Go's 0.36 s; Python takes 23.1 s.
