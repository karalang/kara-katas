# 3045. Count Prefix and Suffix Pairs II

You are given a **0-indexed** string array `words`.

Let's define a **boolean** function `isPrefixAndSuffix` that takes two
strings, `str1` and `str2`:

- `isPrefixAndSuffix(str1, str2)` returns `true` if `str1` is **both**
  a prefix and a suffix of `str2`, and `false` otherwise.

For example, `isPrefixAndSuffix("aba", "ababa")` is `true` because
`"aba"` is a prefix of `"ababa"` and also a suffix, but
`isPrefixAndSuffix("abc", "abcd")` is `false`.

Return *an integer denoting the **number** of index pairs* `(i, j)`
*such that* `i < j`*, and* `isPrefixAndSuffix(words[i], words[j])` *is*
`true`*.*

```
words = ["a", "aba", "ababa", "aa"]     ->  4
words = ["pa", "papa", "ma", "mama"]    ->  2
words = ["abab", "ab"]                  ->  0
```

**Constraints:** `1 <= words.length <= 10^5`; `1 <= words[i].length
<= 10^5`; `words[i]` consists only of lowercase English letters; the
sum of the lengths of all `words[i]` does not exceed `5 * 10^5`.

The same problem as 3042 at a scale where trying every pair is too
slow: n can be 10^5, so every arm here is near linear in the total
length.

## Approaches

| file | mechanism |
|---|---|
| `pairs.kara` ★ | a trie whose steps are pairs of letters, the k-th from the front and the k-th from the back, so a path from the root spells a word that is both prefix and suffix of every word that walks it whole; its nodes in a `Vec` of `struct`s with a `Map[(u8, u8), i64]` of children. Each word walks its own pairs, adding up the words that ended on the nodes it passes. O(total length) |
| `pairs_z.kara` | the Z-function: a length L is a border when L is the whole word or z[n - L] == L; each border looked up among the words seen so far, counted by text in a `Map[String, i64]` |
| `pairs_kmp.kara` | KMP's failure function: the borders of the whole word are n, fail[n - 1], fail[fail[n - 1] - 1], ... down to 0, each looked up in a `Map[String, i64]` |
| `pairs_hash.kara` | rolling hashes under two moduli: each word's prefixes hashed front to back and its suffixes back to front, a length a border when the two agree; the words seen so far counted by their hash pair in a `Map[(i64, i64), i64]`. O(total length) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `#[derive(Default)] struct Trie` owning its children in a `HashMap<(u8, u8), Trie>`, walked by reborrowing `let mut node = &mut root;` through `node.children.entry(key).or_default()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
words, LeetCode's most, all `"a"`, and 50000 words `"ab"` to
`"ababababab"` in turn; then a count and a checksum over 20000 random
lists of 1 to 50 words of 1 to 2, 5 or 10 letters from the first 1, 2
or 3. `pairs.py` mirrors the ★ arm and its output is byte-identical.

```
4 2 0
4999950000 750025000
20000 random lists: 2302077 pairs, checksum 119378841
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every pair i < j, every prefix and every suffix of
`words[j]` written out as `String`s, and the pair counted when
`words[i]` is among the prefixes and among the suffixes. It draws 2000
random lists of 1 to 8 words of 1 to 4 letters from the first 1, 2 or
3, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every word reversed: the same answer |
| P3 | every letter moved one along the alphabet: the same answer |
| P4 | the word `"zq"` added at the end: the same answer |
| P5 | 0 <= the answer <= n (n - 1) / 2, and no fewer than the pairs of equal words |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, 5921 pairs: checksum 681545453,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same lists, with `startswith` and
`endswith`, gives the same count and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each step keyed on the front letter twice | P1 517, P2 557, P6 517 |
| M2 | ★: each word counted twice where it ends | P1 1159, P5 446, P6 1159 |
| M3 | z: the Z box trusted past its bound | P1 536, P2 69, P6 536 |
| M4 | z: the whole word never taken as its own border | P1 944, P5 430, P6 944 |
| M5 | kmp: one fallback per letter at most | P1 29, P2 62, P6 29 |
| M6 | kmp: the border chain stopped after the whole word | P1 836, P6 836 |
| M7 | hash: the suffix hashed back to front | P1 174, P2 86, P5 90, P6 174 |
| M8 | hash: each word stored under half its hash | P1 1159, P5 944, P6 1159 |
| M9 | solution: the words ending at a node counted once at most | P1 476, P5 74, P6 476 |
| M10 | solution: each step paired with the last letter | P1 87, P2 146, P6 87 |

## Benchmarks

The bench draws 10 lists of 50000 words of 1 to 10 letters, three in
four of them `a` so that pairs are common, all first, then answers each
3 times by the ★ arm in all five languages, every answer folded into
the checksum. The C twin keeps the trie's edges in one open addressing
table keyed by (node, front, back). Every implementation prints `10
lists of 50000 words, 3 rounds: checksum 316601957`.

BENCHTAB

## Verification

All five arms print the same output as `pairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ and KMP arms checked clean as written: the trie's `match` on
`get` pushing a new node in its `None` arm, as in 3042, and the KMP
arm's `if let Some(c) = seen.get(..)`. The Z arm's `let (mut l, mut r)
= (0, 0)` was refused (E0001) and `karac fix` wrote `let mut (l, r)`.
The Z and hash arms read a count with `seen.get(..).copied()`, Rust's
spelling; Kāra's `Option` has `cloned`, and the fix renamed the call.
The hash arm's `letters[len - 1] as i64` casts were taken off as
widenings the compiler does itself (a `lossless_cast` warning).

LeetCode's Rust template took 16 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl` and the
`use std::collections::HashMap` went, `HashMap<(u8, u8), Trie>`
becoming `Map[(u8, u8), Trie]`; `Vec<String>` became `Vec[String]`;
`Trie::default()` and `Solution::` took `.`; `w.as_bytes()` became
`w.bytes()`; `&mut root` became `mut ref root`, and
`entry(key).or_default()` became `entry(key).or_insert(Trie.default())`;
the `&Vec<String>` parameter became `ref Vec[String]`, and the
`words.clone()` passed to the `impl` went. The `#[derive(Default)]` and
the walk that reassigns `node` to a child of itself passed as written,
and run the same under every lane.
