# 3137. Minimum Number of Operations to Make Word K-Periodic

You are given a string `word` of size `n`, and an integer `k` such that
`k` divides `n`. In one operation, you can pick any two indices `i` and
`j`, that are divisible by `k`, then replace the substring of length `k`
starting at `i` with the substring of length `k` starting at `j`. That
is, replace the substring `word[i..i + k - 1]` with the substring
`word[j..j + k - 1]`. Return the minimum number of operations required
to make `word` k-periodic: `word` is k-periodic if there is some string
`s` of length `k` such that `word` can be obtained by concatenating `s`
an arbitrary number of times.

```
word = "leetcodeleet", k = 4  ->  1
word = "leetcoleet",   k = 2  ->  3
```

**Constraints:** `1 <= n == word.length <= 10^5`, `1 <= k <= word.length`,
`k` divides `word.length`; `word` consists only of lowercase English
letters.

## Approaches

An operation copies one block over another, so no new block can ever
appear: the word ends with every block equal to one block it already
has, and each block that differs from it takes one operation. The best
block to keep is the most frequent, so the answer is `n / k` less its
count.

| file | mechanism |
|---|---|
| `periodic.kara` ★ | the blocks tallied in a `Map[String, i64]` keyed by each block's text, `entry().or_insert()`, and `values().max()`. O(n) |
| `periodic_sorted.kara` | the blocks cut out into a `Vec[String]`, sorted, and the longest run of equal neighbours taken. O(n log(n / k)) |
| `periodic_hash.kara` | each block folded into two polynomial hashes under two primes and the pairs tallied in a `Map[(i64, i64), i64]`, so no block's text is copied; unequal blocks would have to collide in both. O(n) |
| `periodic_trie.kara` | every block walked down a trie of 26 children per node, held as a `Vec[Array[i64, 26]]`, the count kept at the node the block ends on. O(n) steps |
| `periodic_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<&str, i32>` of the blocks, cut with `(0..n).step_by(k)`, and `values().max()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; words of
100000 letters, the constraints' longest, at `k` = 1, 100 and 50000;
then 2000 random words of 1 to 8 blocks of 1 to 5 letters, each block
one of up to 4 kinds over 1 to 3 letters so blocks repeat, the
operations summed and folded into a checksum. `periodic.py` mirrors the
★ arm, and its output is byte-identical.

```
1 3
84731 836 1
2000 random words: operations sum 1523, checksum 248510282
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the operation itself, copying one block over another,
is searched breadth first from the word over the words it can reach,
and the fewest operations that reach a word with every block equal is
the answer. It draws 2000 random words of 1 to 5 blocks of 1 to 3
letters, each block one of up to 3 kinds, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the blocks in reverse order: the same count |
| P3 | every letter moved two on (`a` to `c`, `b` to `d`, `c` to `e`): the same count |
| P4 | the word written twice: twice the count |
| P5 | between 0 and the number of blocks less one |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 words, operations sum 717: checksum
280759429, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same words that tries every block
the word has as the one to keep, counting the blocks that differ from
it, gives the same sum and checksum. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each block cut one letter short | P1 218, P6 218 |
| M2 | ★: the rarest block kept | P1 354, P6 354 |
| M3 | sorted: a run never broken by a new block | P1 153, P4 504, P6 153 |
| M4 | sorted: the blocks never sorted | P1 203, P4 449, P6 203 |
| M5 | hash: both hashes blind to letter order | P1 60, P6 60 |
| M6 | hash: a new block counted twice | P1 2000, P4 2000, P5 1496, P6 2000 |
| M7 | trie: a block's count reset to one each time | P1 1516, P4 2000, P6 1516 |
| M8 | trie: the letter a always given a new node | P1 1101, P3 1101, P4 1339, P6 1101 |
| M9 | solution: blocks keyed by their first letter | P1 138, P6 138 |
| M10 | solution: the number of kinds of block taken off | P1 1412, P4 2000, P6 1412 |

## Benchmarks

The bench runs the ★ arm on twelve words of 100000 letters, the
constraints' longest, at `k` = 1, 2, 4, 5, 8, 10, 16, 20, 25, 40, 50 and
100, blocks drawn from 20 kinds over 3 letters, all drawn before any is
answered, each answered 120 rounds over, in all five languages. Rust's
and Kāra's maps own a copy of each block's text, as the ★ arm does;
Go's map keys share the word's bytes; C has no map, so its blocks go
into an open-addressing table that owns a copy of each new block's
text, hashed with FNV-1a and compared with `memcmp`. Every
implementation prints `12 words of 100000 letters, 120 rounds:
checksum 198201660`.

BENCHTAB

## Verification

All five arms print the same output as `periodic.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The hash arm first widened each byte with `bytes[i] as i64`; `karac
check` warns that the cast is unnecessary, since a `u8` widens to `i64`
on its own, and `karac fix` took both casts out. The other arms and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 13 fixes; a second run found nothing left. `use
std::collections::HashMap;` became `struct Solution {}`; `k as usize`
became `k as i64`; `HashMap<&str, i32>` with `HashMap::new()` became
`Map[Str, i32]` with `Map.new()`, keyed by `Str` views of the word; the
`&` before `word[i..i + k]` was dropped; and in the glue `Solution::`
became `Solution.`, the `.clone()` was dropped and so was the `as i64`
on the result. `(0..n).step_by(k)`, `(n / k) as i32` and the `*` on
`cnt.values().max().unwrap()` were kept as written.
