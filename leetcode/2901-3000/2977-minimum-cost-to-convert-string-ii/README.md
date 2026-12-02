# 2977. Minimum Cost to Convert String II

You are given two **0-indexed** strings `source` and `target`, both of
length `n` and consisting of **lowercase** English characters. You are
also given two **0-indexed** string arrays `original` and `changed`,
and an integer array `cost`, where `cost[i]` represents the cost of
converting the string `original[i]` to the string `changed[i]`.

You start with the string `source`. In one operation, you can pick a
**substring** `x` from the string, and change it to `y` at a cost of
`z` **if** there exists **any** index `j` such that `cost[j] == z`,
`original[j] == x`, and `changed[j] == y`. You are allowed to do **any**
number of operations, but any pair of operations must satisfy **either**
of these two conditions:

- The substrings picked in the operations are `source[a..b]` and
  `source[c..d]` with either `b < c` **or** `d < a`. In other words,
  the indices picked in both operations are **disjoint**.
- The substrings picked in the operations are `source[a..b]` and
  `source[c..d]` with `a == c` **and** `b == d`. In other words, the
  indices picked in both operations are **identical**.

Return *the **minimum** cost to convert the string* `source` *to the
string* `target` *using **any** number of operations*. *If it is
impossible to convert* `source` *to* `target`, *return* `-1`.

**Note** that there may exist indices `i`, `j` such that
`original[j] == original[i]` and `changed[j] == changed[i]`.

```
source = "abcd", target = "acbe", original = ["a","b","c","c","e","d"],
changed = ["b","c","b","e","b","e"], cost = [2,5,5,1,2,20]           ->  28
source = "abcdefgh", target = "acdeeghh", original = ["bcd","fgh","thh"],
changed = ["cde","thh","ghh"], cost = [1,3,5]                        ->  9
source = "abcdefgh", target = "addddddd", original = ["bcd","defgh"],
changed = ["ddd","ddddd"], cost = [100,1578]                         ->  -1
```

**Constraints:** `1 <= source.length == target.length <= 1000`;
`source`, `target` consist only of lowercase English characters;
`1 <= cost.length == original.length == changed.length <= 100`;
`1 <= original[i].length == changed[i].length <= source.length`;
`original[i]`, `changed[i]` consist only of lowercase English
characters; `original[i] != changed[i]`; `1 <= cost[i] <= 10^6`.

This is [2976](../2976-minimum-cost-to-convert-string-i/) with words
in place of letters. A rule only ever joins two words of one length,
so the source is cut into pieces, each kept when it already matches
letter by letter or changed whole by the cheapest chain of rules.

## Approaches

| file | mechanism |
|---|---|
| `convert.kara` ★ | every word in the rules numbered in a `Map[String, i64]`, Floyd-Warshall between the numbers, and a DP over the source's prefixes that keeps a matching letter or changes a whole piece of some rule's length, looking both pieces up by slice. O(w^3 + n * lengths * piece) |
| `convert_trie.kara` | the words in a trie of `Array[i64, 26]` nodes, each word's end numbered, and a DP that from each reachable place walks the trie down the source and the target side by side, relaxing wherever both walks end a word. O(w^3 + n * longest) |
| `convert_groups.kara` | the words split by length into a `SortedMap` of `Group` structs, each with its own `Map` and Floyd-Warshall table, and a DP from the end: the cheapest way to finish from each place. O(sum of group^3 + n * lengths * piece) |
| `convert_memo.kara` | a memoized recursion over the places, each word's cheapest changes found by Dijkstra on a smallest-first `PriorityQueue` only when a piece first needs them, kept in a `Map[i64, Vec[i64]]` inside a `Rules` struct passed as `mut ref` |
| `convert_solution.kara` | a Rust solution as LeetCode's Rust users write it: the words numbered in a `HashMap<&str, usize>` by `entry(..).or_insert(k)`, Floyd-Warshall on `vec![vec![i64::MAX; m]; m]`, and a DP over `&source[i..i + l]` for each length in a `HashSet`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a source
of 1000 letters, LeetCode's longest, with 100 rules, LeetCode's most,
of 1 to 4 letters from two; then the count that cannot be converted,
the total cost and a checksum over 20000 random cases of 1 to 20
letters from the first 2 or 3 with 0 to 12 rules of 1 to 3 letters
costing up to 3, 100 or 10^6. Each random target is the source with
some pieces left and others redrawn at the same length, so about half
can be reached; a case with no rules, which LeetCode leaves out, can
only answer 0 or -1. `convert.py` mirrors the ★ arm and its output is
byte-identical.

```
28 9 -1
13494152
20000 random cases: 11662 impossible, cost 1985407601, checksum 136632317
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to cut the source into pieces, the operations
on one piece all on that same range, each piece changed into the
target's by whatever words the rules can reach from it, found by
relaxing every rule until nothing changes, and the cheapest cutting
kept. It draws 2000 random cases of 1 to 8 letters from the first 2 or
3 with 0 to 6 rules of 1 to 3 letters costing up to 3, 20 or 10^6, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the letters a and c swapped everywhere: the same cost |
| P3 | every word read backwards, the source, the target and each rule's: the same cost |
| P4 | the rules listed in reverse, each repeated at 1 more: the same cost |
| P5 | -1 or at least 1 when the source and the target differ, and 0 when the source is its own target |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 1035 impossible: checksum
950515405, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a differing letter kept free instead of a matching one | P1 1006, P5 1551, P6 1006 |
| M2 | ★: the lengths never sorted before the early stop | P1 64, P3 67, P4 76, P6 64 |
| M3 | trie: the first word renumbered when it comes again | P1 35, P4 104, P6 35 |
| M4 | trie: every chain through a reachable word skipped | P1 16, P6 16 |
| M5 | groups: a kept letter charged 1 | P1 902, P3 680, P5 1066, P6 902 |
| M6 | groups: the longer pieces given up after one that cannot finish | P1 16, P3 23, P6 16 |
| M7 | memo: the rest's cost left out | P1 81, P3 40, P6 81 |
| M8 | memo: each piece's change read the wrong way round | P1 351, P6 351 |
| M9 | solution: a kept letter's cost written over a cheaper one | P1 5, P3 12, P6 5 |
| M10 | solution: no piece reaching the end | P1 98, P3 134, P6 98 |

## Benchmarks

The bench draws 1000 cases of a source of 1000 letters from two with
100 rules of 1 to 4 letters costing up to 10^6, LeetCode's longest and
most, all first, then answers each 3 times by the ★ arm in all five
languages, every cost folded into the checksum. Rust uses a
`HashMap<String, usize>` looked up by `&str` slices, Go a `map[string]int`,
Python a `dict`, and C an open-addressing table hashed by FNV-1a. Every
implementation prints `1000 cases of 1000 letters and 100 rules, 3
rounds: checksum 743409792`.

BENCHTAB

## Verification

All five arms print the same output as `convert.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own and the differential checked clean as
written: `Map.get` takes the slice `source[i..i + len]` straight, and
`match` on a pair of `Option`s and `if let (Some(x), Some(y)) = ..`
both work. The trie arm declared its nodes as `Vec[[i64; 26]]`, Rust's
array type; the check refused it (E0001), and `karac fix` wrote
`Vec[Array[i64, 26]]`, leaving the `[[-1; 26]].to_vec()` value as it
was. The harness first built its example lists with Rust's array
`.map(|s| s.to_string())`; Kāra's check asked for `.into_iter()`
(E0236), and since a list of string literals already holds `String`s,
`["a", "b"].to_vec()` is all it needs.

LeetCode's Rust template took 56 `karac fix` edits in one run, the
wrapper included: `use std::collections::{HashMap, HashSet};` went;
`HashMap<&str, usize>` became `Map[Str, i64]` and `HashSet<usize>`
became `Set[i64]`; `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`, both `vec![..]`s became `Vec.filled(..)`, and every
`i64::MAX` took `.`; `source.as_bytes()` became `source.bytes()`;
`for &l in &lens` became `for l in ref lens`; `if let (Some(&u),
Some(&v)) = (id.get(&source[i..i + l]), ..)` lost all four `&`s; the
`&String` and `&Vec<..>` parameters became `ref`, and the `.clone()`s
on the call went; `Solution::` took `.`, and `|&x|` lost its `&`.
`id.entry(s.as_str()).or_insert(k)` and the walk over the `Set` passed
as written; the walk uses `continue`, not `break`, so the set's order
does not matter.
