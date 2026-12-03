# 3295. Report Spam Message

You are given an array of strings `message` and an array of strings
`bannedWords`. An array of words is considered spam if there are at
least two words in it that exactly match any word in `bannedWords`.
Return `true` if the array `message` is spam, and `false` otherwise.

```
message = ["hello","world","leetcode"], bannedWords = ["world","hello"]                  ->  true
message = ["hello","programming","fun"], bannedWords = ["world","programming","leetcode"] ->  false
```

**Constraints:** `1 <= message.length, bannedWords.length <= 10^5`, `1
<= message[i].length, bannedWords[i].length <= 15`, `message[i]` and
`bannedWords[i]` consist only of lowercase English letters.

## Approaches

Two message words that match count twice even when they are the same
word, and a banned word listed twice still matches each message word
once; every arm keeps those two straight.

| file | mechanism |
|---|---|
| `spam.kara` ★ | the banned words cloned into a `Set[String]`, the message words counted against it, stopping at the second match. O(m + b) expected |
| `spam_sorted.kara` | the banned words sorted, each message word found by `binary_search`. O((m + b) log b) |
| `spam_map.kara` | the message words counted in a `SortedMap[String, i64]` through `entry(..).or_insert(0)`, then the counts of the distinct banned words, kept apart by a `SortedSet`, added up. O((m + b) log m) |
| `spam_trie.kara` | the banned words in a trie with a mark on each node that ends one; a message word matches when its walk ends on a mark. O(15 (m + b)) |
| `spam_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashSet<&String>` collected from the banned words, and `filter(..).count() >= 2` over the message; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one banned word twice in the message, one message word banned
twice, and a banned word that only begins a message word), on one line;
100000 message words and 100000 banned words, the constraints' most, of
6 to 15 letters, at random, then with one message word copied from the
banned words, then with two, on one line; then 3000 random cases of 1
to 6 message words and 1 to 6 banned words of 1 or 2 letters over a, b
and c, folded into a count and a checksum. `spam.py` mirrors the ★
arm, and its output is byte-identical.

```
[true, false, true, false, false]
[false, true, true]
3000 random cases: 871 spam, checksum 811367969
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each message word compared with every banned word by
`any`, those that match counted, and spam at two or more. It draws 2000
random cases of 1 to 6 message words and 1 to 5 banned words of 1 or 2
letters over a and b, so that repeats on both sides are common, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the message cut to its first word: not spam |
| P3 | the message reversed: the same answer |
| P4 | every banned word listed twice: the same answer |
| P5 | the message written twice: spam whenever the answer is spam |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 cases, 865 spam: checksum 694199009, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same cases, with `any`, gives the same count and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: spam at the first match | P1 625, P2 888, P6 625 |
| M2 | ★: only the first banned word kept | P1 581, P6 581 |
| M3 | sorted: the banned words searched unsorted | P1 353, P6 353 |
| M4 | sorted: three matches needed | P1 427, P6 427 |
| M5 | map: a banned word listed twice counted twice | P1 164, P2 217, P4 461, P6 164 |
| M6 | map: each message word counted once however often it comes | P1 274, P6 274 |
| M7 | trie: a walk that only begins a banned word matching | P1 251, P6 251 |
| M8 | trie: the first node made never marked as an end | P1 376, P6 376 |
| M9 | solution: two matches not enough | P1 427, P6 427 |
| M10 | solution: the words not in the banned set counted | P1 1082, P6 1082 |

## Benchmarks

The bench runs the ★ arm on 28 cases of 100000 message words and
100000 banned words, the constraints' most: the message picked from the
first half of a pool of 50000 words of 6 to 15 letters, the banned
words from the second half, and then 0, 1 or 2 banned words copied into
the message, so that most cases read the whole message. All are drawn
before any is answered, and each case is asked both ways round, in 2
rounds, in all five languages. Kāra and Rust clone each banned word
into the set, as the ★ arm does; Python's set and Go's map hold the
words without a copy, and C's open-addressing table holds pointers to
them. Every implementation prints `28 cases of 100000 words, both
ways, 2 rounds: 46 spam, checksum 431463821`.

BENCHTAB

## Verification

All five arms print the same output as `spam.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

Three arms of my own checked clean as written: a `Set[String]` filled
with `word.clone()` and probed with `contains(word)`, a `SortedMap`
counted through `*count.entry(word.clone()).or_insert(0) += 1` and read
with `get(word).unwrap_or(0)`, and the trie's `children[node][c - b'a']`
indexed by a `u8` difference. In the sorted arm Rust's
`binary_search(word).is_ok()` drew a `deprecated` warning: Kāra's
`binary_search` returns an `Option[i64]`, the index or `None`, and
`is_ok()` on an `Option` means `is_some()`, which becomes an error at
the next minor release. `karac fix` rewrote it to `is_some()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 19 fixes; a second run found nothing left. The `use
std::collections::HashSet;` line gave way to `struct Solution {}`;
`HashSet<&String>` became `Set[ref String]`, a set of borrowed words,
still filled by `banned_words.iter().collect()`; `Vec<String>` became
`Vec[String]`; and in the glue `&Vec<String>` became `ref Vec[String]`,
`Solution::` became `Solution.` and the two `.clone()`s were dropped.
`filter(|w| banned.contains(w)).count() >= 2` passed as written.
