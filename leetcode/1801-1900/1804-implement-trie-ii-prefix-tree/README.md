# 1804. Implement Trie II (Prefix Tree)

A trie (pronounced "try") or prefix tree is a tree data structure used
to efficiently store and retrieve keys in a dataset of strings. There
are various applications of this data structure, such as autocomplete
and spellchecker.

Implement the `Trie` class:

- `Trie()` initializes the trie object.
- `void insert(String word)` inserts the string `word` into the trie.
- `int countWordsEqualTo(String word)` returns the number of instances
  of the string `word` in the trie.
- `int countWordsStartingWith(String prefix)` returns the number of
  strings in the trie that have the string `prefix` as a prefix.
- `void erase(String word)` erases the string `word` from the trie.

```
["Trie","insert","insert","countWordsEqualTo","countWordsStartingWith",
 "countWordsEqualTo","erase","countWordsEqualTo","countWordsStartingWith"]
[[],["apple"],["apple"],["apple"],["app"],["app"],["apple"],["apple"],["app"]]
  ->  [null,null,null,2,2,0,null,1,1]
```

**Constraints:** `1 <= word.length, prefix.length <= 2000`; `word` and
`prefix` consist only of lowercase English letters; at most `3 * 10^4`
calls in total will be made to `insert`, `countWordsEqualTo`,
`countWordsStartingWith`, and `erase`; it is guaranteed that for any
`erase` call, the string `word` exists in the trie.

Each arm is a `struct Trie` with `Trie.new()`, `insert(word: String)`,
`count_words_equal_to(word: String) -> i64`,
`count_words_starting_with(prefix: String) -> i64` and
`erase(word: String)`. Words may be inserted more than once, and every
instance counts; `erase` removes one instance of a word that is
guaranteed present.

## Approaches

| file | mechanism |
|---|---|
| `trie.kara` ★ | an arena trie: all nodes in one `Vec`, children node indices in a per-node `Map[char, i64]` (root is node 0); each node counts the inserted words passing through it and those ending exactly there, so both count queries are one walk and `erase` is a walk decrementing both counts. O(word length) per operation |
| `trie_solution.kara` | no tree at all, two hash maps: one counts whole words, the other counts every prefix of every inserted word, so both queries are single map lookups and insert/erase touch one entry per character. O(word length) expected, at the cost of storing every distinct prefix as its own string key |
| `trie_brute.kara` | a plain list of every inserted word, duplicates kept; counts scan the whole list and `erase` removes one matching entry. O(words) per operation |
| `differential.kara` | the three arms against the statement read literally, six properties |

The ★ and solution arms print the same 3 lines: LeetCode's example
(`2 2 0 | 1 1`); 20000 words of length 1 to 6 over 5 letters inserted,
a prefix count for each, then the first 10000 erased (`20000 words:
prefix total 16157527, left 10000`); and 2000 random sequences of 40
operations over a 3-letter alphabet, so words collide and share
prefixes constantly, erasing only words known present (`2000 random
sequences: 36304 answers, checksum 828324864`). The brute arm's big
line differs, since its counts are linear scans: it draws the same
20000 words but inserts only the first 2000, counts those, and erases
1000 (`first 2000 of 20000 words: prefix total 165637, left 1000`); its
example and random-sequence lines are the same. `trie.py` mirrors the
★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: a list of the words currently inserted, duplicates
kept, counted by scanning. 800 random operation sequences of 30
operations on a 3-letter alphabet, words of length 1 to 5, erasing
only words present in the model; on each count operation every arm is
checked, and after each sequence the remaining properties are.

| | property |
|---|---|
| P1 | every arm's count equals the literal count, for both equal and prefix counts |
| P2 | equal count never exceeds prefix count for the same string, on every arm |
| P3 | prefix counts of `"a"`, `"b"`, `"c"` sum to the number of words present, on every arm |
| P4 | insert then erase of a probe word restores its equal count, per arm |
| P5 | the prefix count of a word is at least the equal count of any one-letter extension of it |
| P6 | the three arms agree with each other |

All 50,872 checks pass: `800 cases: checksum 882626376, 50872 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench draws 100000 words of length 1 to 10 over 8 letters once.
Then it inserts all of them into the ★ arm, asks a prefix count for
every word, erases the first 50000, and asks an equal count for each
of the remaining 50000, folding every answer into a checksum. Every
implementation prints `100000 words inserted, counted, half erased:
checksum 890901975`. The Rust, Go and Python versions keep children in
a per-node hash map, as the Kāra arm does; C keeps a fixed child slot
per letter of the bench's 8-letter alphabet.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`.
