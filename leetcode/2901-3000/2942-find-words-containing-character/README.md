# 2942. Find Words Containing Character

You are given a **0-indexed** array of strings `words` and a character
`x`.

Return *an **array of indices** representing the words that contain
the character* `x`.

**Note** that the returned array may be in **any** order.

```
words = ["leet", "code"], x = 'e'              ->  [0, 1]
words = ["abc", "bcd", "aaaa", "cbc"], x = 'a' ->  [0, 2]
words = ["abc", "bcd", "aaaa", "cbc"], x = 'z' ->  []
```

**Constraints:** `1 <= words.length <= 50`; `1 <= words[i].length <=
50`; `x` is a lowercase English letter; `words[i]` consists only of
lowercase English letters.

Every arm returns the indices rising, so the answers compare as they
are.

## Approaches

| file | mechanism |
|---|---|
| `words.kara` ★ | each word asked `contains(x.to_string())`, its index kept when it does. O(total length) |
| `words_chain.kara` | one iterator chain: `enumerate`, then `filter_map` turning each word whose `chars().any(..)` is the letter into `Some(i)`. O(total length) |
| `words_bytes.kara` | by bytes: the letter is ASCII, so `x as u32 as u8` is its one byte, and each word's lent `bytes()` are scanned by index until it turns up. O(total length) |
| `words_mask.kara` | by letter sets: each word folded into a 26-bit mask of the letters it holds, and a word kept when its mask has the letter's bit. O(total length) |
| `words_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `for` over `enumerate`, `w.contains(x)`, and the index pushed as an `i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50 words
of 50 letters, LeetCode's most, each missing one letter of the alphabet,
asked for `q` and for `a`; then the words found and a checksum over 5000
random cases of 1 to 50 words of 1 to 50 letters from the first 1 to 26
of the alphabet, with a letter from the first 1 to 26. `words.py`
mirrors the ★ arm and its output is byte-identical.

```
[0, 1] [0, 2] []
48 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49]
5000 random cases: 71299 words found, checksum 982027071
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every letter of every word compared with `x`, and a
word's index kept the first time one matches. It draws 1500 random
cases of 1 to 8 words of 1 to 6 letters from the first 1 to 5 of the
alphabet, with a letter from the first 1 to 6, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the words in reverse order: the indices mirrored, in reverse |
| P3 | every word spelled backwards: the same answer |
| P4 | a word of just `x` put last: the same answer and its index |
| P5 | the indices rise strictly and each names a word |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 cases, 2212 words found: checksum
618826382, 45000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the words without the letter kept | P1 1500, P4 1500, P6 1500 |
| M2 | ★: the first word skipped | P1 503, P2 565, P6 503 |
| M3 | chain: a word kept when some letter differs | P1 1386, P4 1500, P6 1386 |
| M4 | chain: a word kept only when every letter matches | P1 636, P6 636 |
| M5 | bytes: a word's last byte never compared | P1 1289, P6 1289 |
| M6 | bytes: the last word skipped | P1 491, P2 565, P4 1500, P6 491 |
| M7 | mask: the words without the bit kept | P1 1500, P4 1500, P6 1500 |
| M8 | mask: the letters toggled into the mask | P1 436, P6 436 |
| M9 | solution: each index put first | P1 536, P4 705, P5 536, P6 536 |
| M10 | solution: only a word starting with the letter kept | P1 522, P3 532, P6 522 |

## Benchmarks

The bench draws 4000 cases of 50 words of 50 random letters, LeetCode's
most, and a letter, all first, then answers each 50 times by the ★ arm
in all five languages: Rust's `str::contains` with the `char`, C's
`strchr` and Go's `strings.ContainsRune`. Every implementation prints
`4000 cases of 50 words, 50 rounds: checksum 330238333`.

BENCHTAB

## Verification

All five arms print the same output as `words.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The ★ arm was first written `word.contains(x)`, as Rust takes a `char`
pattern. The check refused it (E0200): Kāra's `contains` takes a `Str`
pattern. Its fix wrote `x.to_string()`. The bytes arm first took the
letter's byte as `x as u8`; the check refused the cast
(E_CHAR_AS_NARROW_INT), since a `char` runs to `0x10FFFF`, and its fix
wrote the explicit truncation `x as u32 as u8`. The chain and mask arms
checked clean as written.

The harness first drew 20000 random cases, which took about 95 seconds
an arm under `karac __mir-run`, most of it spent building the words;
5000 cases do the same work in about 22.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]` and `vec![]` `Vec.new()`; `w.contains(x)` took
`x.to_string()` as above; and `Solution::` took `.`.
