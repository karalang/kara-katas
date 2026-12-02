# 2901. Longest Unequal Adjacent Groups Subsequence II

You are given a string array `words`, and an array `groups`, both of
length `n`.

The **hamming distance** between two strings of equal length is the
number of positions at which the corresponding characters are
**different**.

You need to select the **longest subsequence** from an array of indices
`[0, 1, ..., n - 1]`, such that for the subsequence denoted as `[i0, i1,
..., ik-1]` having length `k`, the following holds:

- For **adjacent** indices in the subsequence, their corresponding
  groups are **unequal**, i.e., `groups[ij] != groups[ij+1]`, for each
  `j` where `0 < j + 1 < k`.
- `words[ij]` and `words[ij+1]` are **equal** in length, and the
  **hamming distance** between them is `1`, where `0 < j + 1 < k`, for
  all indices in the subsequence.

Return *a string array containing the words corresponding to the
indices **(in order)** in the selected subsequence. If there are
multiple answers, return **any of them**.*

**Note:** strings in `words` may be **unequal** in length.

```
words = ["bab", "dab", "cab"], groups = [1, 2, 2]     ->  ["bab", "cab"]
words = ["a", "b", "c", "d"],  groups = [1, 2, 3, 4]  ->  ["a", "b", "c", "d"]
```

**Constraints:** `1 <= n == words.length == groups.length <= 1000`;
`1 <= words[i].length <= 10`; `1 <= groups[i] <= n`; `words` consists
of **distinct** strings; `words[i]` consists of lowercase English
letters.

## Approaches

| file | mechanism |
|---|---|
| `chain.kara` ★ | the longest chain starting at each word, from the last word back: one more than the longest of the later words it may precede (another group, the same length, one letter apart, by bytes). The chain starts at the earliest word with the longest, and each next word is the earliest later one that may follow and is one shorter in chain length. O(n² L) |
| `chain_memo.kara` | the same lengths by a recursive call remembered in a `Vec[i64]`, 0 for not yet known, asked of every word from the first, so the calls reach forward before any returns; the walk by `find` over the later indices. O(n² L), recursing as deep as the longest chain |
| `chain_buckets.kara` | two words one letter apart share exactly one pattern, the word with that letter replaced by `*`; each word's index goes into a `Map` bucket under each of its patterns, so the words a word may precede are the later ones of another group in its buckets, and no pair of words is compared letter by letter. O(n L²) to fill the buckets, then their sizes |
| `chain_pairs.kara` | the graph first: every pair tested once by `zip` over `chars`, and each word given the list of later words it may precede; the lengths as an iterator `max` over that list, and the walk takes the first word on each list that keeps a longest chain going. O(n² L) |
| `chain_solution.kara` | a Rust solution as LeetCode's Rust users write it: `dp[i]` and `nxt[i]` filled from the back with a strict `>`, the hamming test a `zip` over `as_bytes()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The statement accepts any longest subsequence. Every arm here returns
the same one, the earliest indices among the longest, so that their
outputs compare exactly: for the first example that is `["bab",
"dab"]`, where LeetCode shows `["bab", "cab"]`. The differential checks
what the statement asks of any answer as well. The ★ arm's choice was
checked first in Python against every subset of 4000 random cases of up
to 11 words, before any arm was written.

Every arm prints the same 4 lines: LeetCode's two examples; 1000 words,
LeetCode's most, every word of three letters from `a` to `j` in order,
in seven groups taking turns, as the length chosen and three of its
words; then 3000 random cases of 1 to 10 words of 1 to 3 letters from
`abc` in up to 3 groups, and 20 of 1000 words of 4 or 5 letters from
`abcd` in up to 4 groups, as a count of the words chosen and a checksum
over them. `chain.py` mirrors the ★ arm and its output is
byte-identical.

```
bab dab | a b c d
28: aaa afj jjj
3000 small cases: 5333 words chosen, checksum 4668596
20 cases of 1000: 383 words chosen, checksum 482532474
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every nonempty set of indices tried as a bit mask, kept
when each two neighbours in it are of different groups, the same length
and one letter apart, and the longest kept, the earliest indices among
equals. It draws 2000 random cases of 1 to 10 words of 1 to 3 letters
from `abc` in up to 3 groups, then 50 of up to 300 words of 3 to 5
letters from `abcd` in up to 4 groups, all before any arm answers; the
literal reading is asked only of the first 2000.

| | property |
|---|---|
| P1 | up to 10 words, the answer is the literal reading's |
| P2 | the answer is a subsequence of the words, each word of it allowed to follow the one before |
| P3 | no word before the first may precede it, and none after the last may follow it |
| P4 | the groups renamed: the same answer |
| P5 | every word spelt backwards: the same words chosen, spelt backwards |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2050 cases, 3900 words chosen: checksum
574229381, 61500 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the groups never compared | P1 636, P2 677, P3 677, P6 677 |
| M2 | ★: the walk's next word not tested to follow | P1 810, P2 859, P3 859, P6 859 |
| M3 | memo: only the first word's chain asked | P1 539, P6 580 |
| M4 | memo: the lengths never compared | P1 1494, P2 1544, P3 1544, P5 1290, P6 1544 |
| M5 | buckets: a bucket's words of the same group kept | P1 636, P2 677, P3 677, P6 677 |
| M6 | buckets: the star one place late | P1 894, P3 375, P5 892, P6 934 |
| M7 | pairs: two letters apart allowed | P1 861, P2 909, P3 909, P6 909 |
| M8 | pairs: the walk takes the last word on the list | P1 152, P6 174 |
| M9 | solution: the last longest start taken | P1 1070, P6 1096 |
| M10 | solution: the last next word of a tie taken | P1 152, P6 174 |

## Benchmarks

The bench draws 10 cases of 1000 words, LeetCode's most, of 4 or 5
letters from `abcd` in up to 4 groups, all first, each word's letters
kept distinct by a table of their codes in base 5, then answers each 10
times by the ★ arm in all five languages, every chosen word copied into
the answer: a `clone` in Kāra and Rust, `strdup` in C, a copy through a
byte slice in Go, and the shared string itself in Python. Every
implementation prints `10 cases of 1000, 10 rounds: 1950 words chosen,
checksum 719022668`.

BENCHTAB

## Verification

All five arms print the same output as `chain.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The ★ arm first collected `words.iter().map(|w| w.bytes())` into a
`Vec[Vec[u8]]`. `bytes()` lends a `Slice[u8]`, and the check said so,
named the `FromIterator` the target lacks, and said to copy each item
into a `Vec`; its fix adds a second `.map(|c| c.to_vec())`, and the arm
writes `w.bytes().to_vec()` in the one map instead. The harness's `b as
i64` drew the lossless-cast warning, and the cast went. The other arms
checked clean as written.

LeetCode's Rust template took 24 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![1; n]` and `vec![n; n]` became `Vec.filled`;
`&&` became `and`; `as_bytes()` became `bytes()`, with `.iter()` added
on the `zip`'s argument; `Vec::new` and `Solution::` took `.`, and `|&g|`
lost its `&`.
