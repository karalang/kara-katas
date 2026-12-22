# 1858. Longest Word With All Prefixes

Given an array of strings `words`, return the longest string in
`words` such that every prefix of it is also in `words`. If there
are multiple strings with the same length, return the
lexicographically smallest one. If no such string exists, return
`""`.

```
words = ["k","ki","kir","kirik","kiri"]                       ->  "kirik"
words = ["a","banana","app","appl","ap","apply","apple"]      ->  "apple"
words = ["abc","bc","ab","qwe"]                               ->  ""
```

**Constraints:** `1 <= words.length <= 10^5`,
`1 <= words[i].length <= 10^5`, `words[i]` consists of lowercase
English letters. The harness and bench stay inside the length
constraint per word; the big line uses the full 100000 words.

Each arm is `fn longest_word(words: Vec[String]) -> String` (the
solution arm as `Solution.longest_word`, taking `own Vec[String]`;
the brute arm as `longest_word_brute`).

## Approaches

| file | mechanism |
|---|---|
| `longest_word.kara` ★ | every word collected into a `Set[String]`, then a word qualifies when each prefix slice `w[0..i].to_string()` is in the set; longest kept, ties lexicographically smallest. O(total length^2) for the slices |
| `longest_word_solution.kara` | the Solution template's arm: a trie in an arena `Vec` of nodes, each with a `Map[char, i64]` of children and an end-of-word flag; insert all words, then walk each word and require every node on its path to end a word. O(total length) expected |
| `longest_word_brute.kara` | for each word, scan the whole list with `contains` for every prefix. O(words^2 * length) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's three
examples, a single `"a"`, a length tie (`"aa"` over `"ab"`), and a
length-4 tie (`[kirik] [apple] [] [a] [aa] [abcd]`); 100000 words
as 10000 chains of a length-10 base over `a` to `d` with all its
prefixes, so every base qualifies (`100000 words: aaaaaaaadb`); and
2000 random cases of 1 to 20 words of length 1 to 8 over `a` to `d`
(`2000 random cases: 1966 in all, checksum 466285770`, the total
being the answer lengths and the checksum folding each answer
character by character). The brute arm prints the same first and
third lines, but its big line runs the same chains on their first
2000 words only (`first 2000 of 100000 words: aaaaacdabc`).
`longest_word.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: for each word, a scan of the list for every prefix.
1500 random cases of 1 to 16 words of length 1 to 8 over `a` to `d`,
each with one more word drawn for P4. Every case is drawn before any
arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is empty, or a listed word whose every prefix is listed |
| P3 | reading the list backwards changes nothing |
| P4 | appending a word never shortens the answer |
| P5 | renaming `a`..`d` to `e`..`h` renames the answer the same way |
| P6 | the ★ arm's answer |

All 12,000 checks pass on every arm: `1500 cases: checksum
995716778, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 20000 prefix-chain words:
2000 length-10 bases over `a` to `z`, all prefixes emitted, so the
answer is the smallest base. Every implementation prints `200
rounds of 20000 words: checksum 149431101`, the checksum folding
each round's answer character by character. The Rust version uses a
`HashSet` of word slices; C an open-addressing hash table over
(pointer, length) slices; Go a `map`; Python a `set`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
