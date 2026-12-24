# 3485. Longest Common Prefix of K Strings After Removal

You are given an array of strings `words` and an
integer `k`. For each index `i`, remove `words[i]`
and find the length of the longest prefix shared by
at least `k` of the remaining strings (distinct
indices); if fewer than `k` strings remain, the
answer for that index is `0`. Return the answers for
every index, in order.

```
words = ["jump","run","run","jump","run"], k = 2  ->  [3,4,4,3,4]
words = ["dog","racer","car"], k = 2              ->  [0,0,0]
```

**Constraints:** `1 <= k <= n <= 10^5` where `n` is
`words.length`; the sum of the word lengths is at
most `10^5`; every word consists of lowercase English
letters. Each arm is `fn longest_common_prefix(words:
Vec[String], k: i64) -> Vec[i64]` (the solution arm
as `Solution.longest_common_prefix`; the brute arm as
`longest_common_prefix_brute`), keeping LeetCode's
own method name (`longestCommonPrefix`) for the
question.

## Approaches

Count, for every distinct prefix, how many words
carry it. At a fixed depth `d` only the largest
count, the second-largest count and the prefix
supplying the largest can matter: after removing
`words[i]` the best count at depth `d` is unchanged
unless `words[i]` itself carries the argmax prefix,
in which case it falls to the larger of `best - 1`
and the second-best count. No answer exceeds the
deepest depth whose best count reaches `k`, so each
removal is answered by checking depths downward from
there and taking the first whose effective count
still reaches `k` (0 when none does, which covers
`n - 1 < k`). The `k = 1` case needs no special
branch: the same check returns the longest remaining
word, since every depth up to that length keeps an
effective count of at least 1 and no deeper depth
does. Duplicates are just words carrying the same
prefixes.

| file | mechanism |
|---|---|
| `longest_common_prefix_of_k_strings_after_removal.kara` ★ | one pass inserting every prefix of every word into a `Map[String, i64]` of prefix counts, maintaining per depth the best count, second-best count and argmax prefix as each count increments; each removal then checks depths downward from the deepest depth whose best count reaches `k`, dropping the best count only when the removed word starts with that depth's argmax prefix; O(total length) expected |
| `longest_common_prefix_of_k_strings_after_removal_solution.kara` | the Solution template's arm: a trie with 26-wide child rows, each node counting the words passing through it; one pass over the nodes gives the per-depth best/second-best counts and argmax node, and each removal walks the removed word's path down the trie so the depth check compares node identity instead of prefix strings; O(total length) time and space |
| `longest_common_prefix_of_k_strings_after_removal_brute.kara` | no prefix table, no trie, no state between removals: for each removal and each remaining anchor word, count matches per prefix length by direct pairwise longest-common-prefix comparisons against every remaining word (the anchor counts itself), and keep the largest length whose match count reaches `k`; O(n^3 * L) |
| `differential.kara` | the three arms against a literal oracle that enumerates every prefix of every remaining word and counts carriers by `starts_with`, twelve more properties |

Idiomatic probing notes. Everything probed worked as
written: `Map[String, i64]` with
`counts.get(prefix.clone()).unwrap_or(0)` and
`counts.insert(prefix.clone(), c)`, prefixes cut with
`words[i][0..d].to_string()`, the argmax test as
`words[i].starts_with(argmax[d].as_str())` (the same
`starts_with` the oracle counts carriers with, so no
gap there), `Vec.filled(max_len + 1, "")` for the
argmax table, the trie's nested
`children[node][c] = fresh` assignment into
`Vec[Vec[i64]]` rows, byte copies via
`words[i].bytes().iter().collect()`, and
`words.iter().rev().cloned().collect()` plus
`sort()` on the answer copies in the differential.
Two ownership corrections, both from diagnostics: a
`ref` parameter is not written at call sites
(`error[E0001]: ref is not written at call sites`),
so the oracle takes `words: ref Vec[String]` and is
called as `oracle(words, k)`; and `redundant_clone`
warnings showed the arms' bare parameters already
borrow, so the differential passes `words` directly
instead of `words.clone()`. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `["abc","a","ab"]` at `k = 1` (the longest
remaining word each time), `["ab","ac","ad"]` at
`k = 3 = n` (fewer than `k` remain, all zeros),
`["hello"]` at `k = 1`, the duplicates
`["run","run","jump"]` at `k = 2`,
`["app","apple","apply"]` with a prefix of the
others, all-same `["aaa","aaa","aaa"]`, the disjoint
`["abc","def","ghi"]`, `["ab","ab","ac"]`,
`["abcd","abcd","a"]` at `k = 1`, `["a","a"]` at
`k = 2`, `["a","a","b"]` at `k = 2`,
`["prefixa","prefixb","prefixc","other"]` at `k = 3`
and at `k = 2`, the two disjoint pairs
`["abc","abd","xyz","xyw"]` at `k = 2`, `["a"]` at
`k = 1`, and `["ab","a"]` at `k = 2`, the answer
vectors flattened and space-joined (`3 4 4 3 4 0 0 0
2 3 3 0 0 0 0 0 0 3 4 3 3 3 3 3 0 0 0 1 1 2 4 4 4
0 0 0 0 1 0 0 0 6 6 6 6 6 2 2 2 2 0 0 0`); a big
case, 120 words of length 12 over the first 4
letters from the LCG (seed 1234567) at `k = 4`,
sized so the brute arm's removal-by-removal pairwise
scan still finishes while the star and solution arms
are linear in the total length at the constraint
maximum, which answers `big case: checksum
77088606`; and 1000 random cases from the LCG (seed
3485: `n` in `1..12`, `k` in `1..n` drawn next, then
each word of length `1..6` over `'abc'`, so shared
prefixes, duplicates and the `k = 1` and `k = n`
edges are all common) (`1000 random cases: checksum
343097982`). The checksums fold in each answer
element as `check = (check * 131 + got) %
1000000007`.
`longest_common_prefix_of_k_strings_after_removal.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: for each removal, enumerate
every prefix of every remaining word and count how
many remaining words carry it, by `starts_with`,
exactly as the statement reads -- no prefix table,
no top two, no trie -- and keep the deepest prefix
whose count reaches `k`. 1200 random cases from the
LCG (seed 3485: `n` in `1..10`, `k` in `1..n` drawn
next, then words of length `1..6` over `'abc'`, so
duplicates, prefixes of other words and the `k = 1`
and `k = n` edges are all common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | every answer is between 0 and the longest word length |
| P3 | `k = 1` answers the longest remaining word (0 when nothing remains) |
| P4 | `k = n` answers all zeros (only `n - 1 < k` strings remain) |
| P5 | raising `k` by one never raises any answer |
| P6 | reversing the word order permutes the answers: the sorted answers agree |
| P7 | duplicate copies are interchangeable: an appended copy of `words[0]` gets the same answer at both positions |
| P8 | removing a word never beats removing none: each answer is at most the literal depth with nothing skipped |
| P9 | a prefix shared by `k + 1` words survives any removal: each answer reaches at least the literal depth for `k + 1` |
| P10 | `n` copies of one word at `k = n - 1` all answer the word's length (a single word alone answers 0) |
| P11 | words over disjoint first letters answer all zeros at `k = 2` |
| P12 | appending the same letter to every word keeps each answer or raises it by exactly one |
| P13 | the arms agree |

All 19,200 checks pass: `1200 cases: checksum
189616346, 19200 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer element as
in the harness.

## Benchmarks

The bench runs the ★ arm on 100 random instances of
`n = 1000` words of length 10 over the first 4
letters from the LCG (seed 3485), at `k = 10`,
folding each answer element into the checksum. Every
implementation prints `100 random cases: checksum
965787610`; that sink was verified identical across
the Kara, Rust, C and Python mirrors, and `bench.sh`
checks the compiled Kara sink against the mirrors
before timing. Generation is inside the timed region
for every implementation; per case it builds 1000
ten-letter words and inserts all 10,000 of their
prefixes into the prefix-count map (a flat
open-addressing hash table in the C mirror, where
the other mirrors allocate a string per prefix), so
generation and the map pass are the same order of
magnitude. The Go mirror is written but untested --
no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 176 ms, Rust 163 ms (167 ms overflow-checks), C 31 ms, Python 744 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
