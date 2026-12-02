# 3093. Longest Common Suffix Queries

You are given two arrays of strings `wordsContainer` and `wordsQuery`.

For each `wordsQuery[i]`, you need to find a string from
`wordsContainer` that has the **longest common suffix** with
`wordsQuery[i]`. If there are two or more strings in `wordsContainer`
that share the longest common suffix, find the string that is the
**smallest** in length. If there are two or more such strings that have
the **same** smallest length, find the one that occurred **earlier** in
`wordsContainer`.

Return *an array of integers* `ans`*, where* `ans[i]` *is the index of
the string in* `wordsContainer` *that has the **longest common suffix**
with* `wordsQuery[i]`*.*

```
wordsContainer = ["abcd","bcd","xbcd"],
wordsQuery = ["cd","bcd","xyz"]               ->  [1,1,1]
wordsContainer = ["abcdefgh","poiuygh","ghghgh"],
wordsQuery = ["gh","acbfgh","acbfegh"]        ->  [2,0,2]
```

**Constraints:** `1 <= wordsContainer.length, wordsQuery.length <=
10^4`; `1 <= wordsContainer[i].length, wordsQuery[i].length <= 5 *
10^3`; both consist only of lowercase English letters; the sum of
`wordsContainer[i].length` is at most `5 * 10^5`, and so is the sum of
`wordsQuery[i].length`.

## Approaches

Read back to front, a common suffix is a common prefix, so the
container words go into a trie of their reversed letters. Every word
through a node shares that node's suffix, so each node keeps the best
of them (shortest, then earliest), and a query takes the best at the
deepest node its own reversed letters reach.

| file | mechanism |
|---|---|
| `suffix.kara` ★ | the trie as a `Vec[Array[i64, 26]]` of children and a `Vec[i64]` of the best word per node; a query walks back to front as far as the trie goes. O(total letters) |
| `suffix_brute.kara` | every query against every container word, the common suffix counted from the ends inward, the best kept by (longest suffix, shortest word, earliest index). O(queries * words * letters) |
| `suffix_map.kara` | every suffix of every container word, the empty one included, in a `Map[String, i64]` holding its best word; a query looks its own suffixes up from the longest down with `filter_map` and `next`. **It does not run**: B-2026-12-02-206, below |
| `suffix_sorted.kara` | the reversed words sorted with their lengths and indices; a query's reverse placed by `partition_point`, the longest prefix it shares with a neighbour found, and the best taken by `min_by_key` over the range of words sharing that much |
| `suffix_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `Trie` struct of `Vec<[usize; 26]>` children (0 for none) and a `Vec<usize>` of best indices, built from `w.as_bytes().iter().rev()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The map arm's `Map` is only looked up, never walked, so its hash order
never shows.

Every arm prints the same 3 lines: LeetCode's two examples; 1000 words
against 1000 queries of 1 to 12 letters from a to b, by the indices'
sum and a digest; then 2000 random cases of 1 to 8 words and 1 to 8
queries of 1 to 6 letters from a to b, c or z, the indices summed and a
checksum of the digests. `suffix.py` mirrors the ★ arm, and its output
is byte-identical.

```
[1, 1, 1] [2, 0, 2]
329406 744247666
2000 random cases: index sum 14170, checksum 389830793
```

**`suffix_map.kara` checks clean and does not run.** Its query looks up
each suffix inside a `filter_map` closure, `holder.get(..)` handing back
an `Option[ref i64]` into the captured map, and every lane stops in the
MIR borrow check of the library's `IterFilterMap.next`: "the result
borrows (*_1).1, which the receiver owns". The closure only lends
`holder`; that is the `filter_map` form of kara `B-2026-12-02-206`
(found there with `map` and a `Str` view). The arm keeps the lookup, the
natural form. Its logic was checked by a copy made only for that, with
`.cloned()` on the lookup, which prints the same output as the other
arms; the differential below fails to build for the same reason, and
its results here are from the same kind of copy.

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query, every container word tried with every
suffix of the query by `ends_with`, the longest it ends with kept, and
the best word by longest common suffix, then shortest, then earliest.
It draws 2000 random cases of 1 to 6 words and 1 to 6 queries of 1 to 5
letters from a to b, c or z, all before any arm answers.

| | property |
|---|---|
| P1 | the indices are the literal reading's |
| P2 | one index per query, each a place in the container |
| P3 | the queries added to the container: each answer's word ends with its whole query |
| P4 | one letter added to the end of every word and query: the same indices |
| P5 | each query asked alone: the same index as asked with the rest |
| P6 | each arm agrees with at least three of the other four |

With the map arm's lookup copied, the differential prints `2000 cases,
index sum 7562: checksum 393247178, 60000 checks over 5 arms: 0
failures` under every lane in Verification, and a Python reading of
the same cases, `min` over the words keyed by (longest common suffix,
length, index), gives the same sum and checksum. On a failure it prints
the first ten and then the count by property. As committed, it stops in
the borrow check above.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. They ran on the differential's copy with the
map arm's lookup copied, since the committed differential does not build
(B-2026-12-02-206). M7 replaces "the range stopping at a word sharing
exactly the longest", which can leave the range empty and then stopped
on `unwrap` of `None` instead of answering wrong.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie in length going to the later word | P1 204, P4 316, P6 204 |
| M2 | ★: the root holding the longest word, not the shortest | P1 819, P4 819, P6 819 |
| M3 | brute: a tie in length going to the later word | P1 482, P6 482 |
| M4 | brute: an equal suffix enough to replace the best | P1 1056, P6 1056 |
| M5 | map: a suffix taken over by a word as long | P1 482, P6 482 |
| M6 | map: the whole query never looked up | P1 465, P3 1020, P6 465 |
| M7 | sorted: the words sorted as written, not reversed | P1 1125, P3 1720, P4 1114, P6 1125 |
| M8 | sorted: the earliest word taken, not the shortest | P1 749, P6 749 |
| M9 | solution: a tie in length going to the later word | P1 204, P4 316, P6 204 |
| M10 | solution: a query that stops matching sent back to the root | P1 834, P6 834 |

## Benchmarks

The bench builds 150000 container words and 150000 queries of 1 to 30
letters from a to d, all first, then answers the queries by the ★ arm
in all five languages, every index folded into the checksum. Every
implementation prints `150000 words and 150000 queries of 1 to 30
letters: checksum 271787568`.

BENCHTAB

## Verification

The four arms that run print the same output as `suffix.py` under
`karac __mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error, and so does the copy of the map arm described above. `karac run`
and a `karac build` binary print the same output for them, the
differential's copy and the bench. `karac check` reports nothing on any
of them, the map arm and the committed differential included, and
`karac fix` has nothing left to change; the map arm and the committed
differential stop in the MIR borrow check under every lane and in
`karac build` (B-2026-12-02-206). Checked at kara `a57395b39`.

## Writing it

The ★ arm first typed its children `Vec[[i64; 26]]`; `karac check`
refused Rust's array type with E0001, and `karac fix` wrote
`Vec[Array[i64, 26]]`. The sorted arm's closure first declared `-> i64`,
refused with E0001 (a closure's return type is inferred), and `karac
fix` removed it. The brute arm checked clean as written, and so did the
map arm, which then stops as described above.

LeetCode's Rust template took 35 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the `Trie` fields `Vec<[usize;
26]>` and `Vec<usize>` became `Vec[Array[i64, 26]]` and `Vec[i64]`;
`vec![[0; 26]]` and `vec![0]` became list literals; `for &b in
w.as_bytes().iter().rev()` became `for b in w.bytes().iter().rev()`, and
`as usize` became `as i64`; `Vec::new()` took `.`; in the glue `&Vec<String>`
became `ref Vec[String]`, `Solution::` became `Solution.`, and the two
`.clone()` calls were dropped.
