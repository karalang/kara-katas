# 3042. Count Prefix and Suffix Pairs I

You are given a **0-indexed** string array `words`.

Let's define a **boolean** function `isPrefixAndSuffix` that takes two
strings, `str1` and `str2`: `isPrefixAndSuffix(str1, str2)` returns
`true` if `str1` is **both** a prefix and a suffix of `str2`, and
`false` otherwise.

Return *an integer denoting the **number** of index pairs* `(i, j)`
*such that* `i < j`*, and* `isPrefixAndSuffix(words[i], words[j])`
*is* `true`*.*

```
words = ["a", "aba", "ababa", "aa"]   ->  4
words = ["pa", "papa", "ma", "mama"]  ->  2
words = ["abab", "ab"]                ->  0
```

**Constraints:** `1 <= words.length <= 50`;
`1 <= words[i].length <= 10`; `words[i]` consists only of lowercase
English letters.

## Approaches

| file | mechanism |
|---|---|
| `pairs.kara` ★ | every pair i < j tried, counted when `words[j].starts_with(words[i])` and `words[j].ends_with(words[i])`. O(n^2 L) |
| `pairs_bytes.kara` | by bytes: each pair compared by hand, the shorter word's bytes against the longer's first bytes and its last, position by position. O(n^2 L) |
| `pairs_borders.kara` | by borders: a word that is both prefix and suffix of words[j] is one of its borders, so the earlier words are counted in a `Map[String, i64]`, and each word looks up every border it has, the lengths whose first letters equal its last, before it is added. O(n L^2) |
| `pairs_trie.kara` | a trie over letter pairs: a word read as the pairs (its k-th letter, its k-th from the end), so a prefix that is also a suffix is a prefix in that pair alphabet; each word walks the trie of the earlier words, adding those that ended on its path, then is inserted. Nodes in a `Vec` of `struct`s with a `Map[(char, char), i64]` of children. O(n L) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for i in 0..n { for j in i + 1..n` with `starts_with(&words[i]) && ends_with(&words[i])`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
words, LeetCode's most, `"a"` to `"aaaaaaaaaa"` five times over, and 50
random words of 10 letters from `a` and `b`; then the pairs and a
checksum over 20000 random lists of 1 to 50 words of 1 to 2, 5 or 10
letters from the first 1, 2 or 3. `pairs.py` mirrors the ★ arm and its
output is byte-identical.

```
4 2 0
775 2
20000 random lists: 2306257 pairs, checksum 556169818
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

The differential prints `2000 lists, 5467 pairs: checksum 437138571,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same lists gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a prefix or a suffix enough | P1 699, P6 699 |
| M2 | ★: each word paired with itself too | P1 2000, P4 2000, P5 833, P6 2000 |
| M3 | bytes: only the first bytes compared | P1 497, P2 573, P6 497 |
| M4 | bytes: words of the same length passed over | P1 924, P5 415, P6 924 |
| M5 | borders: the whole word not taken as its own border | P1 924, P5 415, P6 924 |
| M6 | borders: each word counted before its own lookups | P1 2000, P4 2000, P5 1064, P6 2000 |
| M7 | trie: the words ending at a node counted once at most | P1 443, P5 57, P6 443 |
| M8 | trie: each letter paired with itself, not its mirror | P1 497, P2 573, P6 497 |
| M9 | solution: each word paired with itself too | P1 2000, P4 2000, P5 833, P6 2000 |
| M10 | solution: a prefix taken for the suffix too | P1 497, P2 573, P6 497 |

## Benchmarks

The bench draws 4000 lists of 50 words, LeetCode's most, of 1 to 10
letters, three in four of them `a` so that pairs are common, all first,
then answers each 25 times by the ★ arm in all five languages, every
answer folded into the checksum. Every implementation prints `4000
lists of 50 words, 25 rounds: checksum 372201012`.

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

The ★, borders and trie arms checked clean as written: `starts_with`
and `ends_with` given a `String`, `border == w[n - len..n]` between a
`String` and a cut, a `Map` keyed by `String` filled with
`entry(w.clone())`, and a trie of `struct` nodes in a `Vec` whose
children are found with a `match` on `get` that pushes a new node in
its `None` arm. The bytes arm gathered each word's bytes with
`.map(|w| w.bytes()).collect()` into a `Vec[Vec[u8]]`; Kāra's `bytes`
gives a `Slice[u8]`, so the check refused the collect (E0200) and
`karac fix` added `.map(|c| c.to_vec())`.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the `&words[i]` arguments lost their `&`; `&&` became
`and`; the `&Vec<String>` parameter became `ref Vec[String]`, and
`Solution::` took `.` with the `words.clone()` and final `as i64`
gone. The nested ranges, `i + 1..n` among them, passed as written.
