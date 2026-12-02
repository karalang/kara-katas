# 3076. Shortest Uncommon Substring in an Array

You are given an array `arr` of size `n` consisting of **non-empty**
strings.

Find a string array `answer` of size `n` such that:

- `answer[i]` is the **shortest** substring of `arr[i]` that does
  **not** occur as a substring in any other string in `arr`. If
  multiple such substrings exist, `answer[i]` should be the
  lexicographically smallest. And if no such substring exists,
  `answer[i]` should be an empty string.

Return *the array* `answer`.

```
arr = ["cab", "ad", "bad", "c"]  ->  ["ab", "", "ba", ""]
arr = ["abc", "bcd", "abcd"]     ->  ["", "", "abcd"]
```

**Constraints:** `2 <= n == arr.length <= 100`; `1 <= arr[i].length <=
20`; `arr[i]` consists only of lowercase English letters.

## Approaches

Every arm asks of each substring whether another word has it, and
keeps, per word, the shortest and then smallest that none does; they
differ in how the question is asked and in what order the substrings
are met.

| file | mechanism |
|---|---|
| `substrings.kara` ★ | for each word, its substrings by length, shortest first, each asked of every other word by `contains`, stopping at the first length with an answer. O(n^2 L^3) for words of length up to L |
| `substrings_owners.kara` | every substring in a `Map` to the one word that has it, or -1 once a second word has it; each word's answer the shortest, then smallest, it alone owns |
| `substrings_text.kara` | for each word, the other words joined by `\|` into one text, so a substring is asked by a single `contains` |
| `substrings_sorted.kara` | every substring in a `SortedMap` keyed by (length, text) to its one owner or -1; one walk in key order meets each word's answer first |
| `substrings_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` counting the words that have each substring, a `HashSet` per word so a word counts once, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The owners arm walks a `Map`, whose order is the per-process hash
order, but it keeps the least substring by (length, text) of all it
meets, so its answers do not depend on that order.

Every arm prints the same 3 lines: LeetCode's two examples; for 100
random words of 20 letters, the first and last answers and the answers'
total length, and how many of 100 words of 20 a's are answered `""`
(all of them); then 3000 random arrays of 2 to 8 words of 1 to 8
letters from an alphabet of 2, 3 or 26, the answers' total length, how
many are empty, and a checksum over every answer's bytes.
`substrings.py` mirrors the ★ arm with `in`, and its output is
byte-identical.

```
["ab", "", "ba", ""] ["", "", "abcd"]
abd wh 232, 100 empty
3000 random arrays: answer length 23997, 3834 empty, checksum 840988935
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring of each word, kept when no window of
any other word is equal to it letter by letter, sorted by (length,
text), and the first. It draws 2000 random arrays of 2 to 6 words of 1
to 6 letters from an alphabet of 2, 3 or 26, all before any arm
answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | the words in reverse order: the answers reversed |
| P3 | every word in capitals: the answers in capitals |
| P4 | the first word repeated at the end: both answered `""`, the rest the same |
| P5 | a word `"#"` appended: it answered `"#"`, the rest the same |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, answer length 10650: checksum
392319057, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, every
substring tested with `in` against the others and the set sorted,
gives the same length and checksum. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the word itself counted as elsewhere | P1 1992, P5 2000, P6 1992 |
| M2 | ★: the largest of the shortest kept | P1 1368, P6 1368 |
| M3 | owners: a substring given up when its own word has it twice | P1 1675, P2 1721, P4 2000, P6 1675 |
| M4 | owners: the longest owned substring kept | P1 1970, P6 1970 |
| M5 | text: the other words joined with nothing between | P1 735, P2 768, P4 337, P6 735 |
| M6 | text: single letters never tried | P1 967, P5 2000, P6 967 |
| M7 | sorted: a substring kept by its first word when a second has it | P1 1646, P2 1744, P4 2000, P6 1646 |
| M8 | sorted: the keys ordered by text alone | P1 1055, P6 1055 |
| M9 | solution: a word counted again for each time it has a substring | P1 716, P6 716 |
| M10 | solution: a later substring of the same length taken | P1 1015, P6 1015 |

## Benchmarks

The bench builds 100 arrays of 100 words of 20 letters from `abcd`, all
first, then answers each three times by the ★ arm in all five
languages, every answer's bytes folded into the checksum: `contains`
in Kāra and Rust, `strstr` in C, `strings.Contains` in Go and `in` in
Python. Every implementation prints `100 arrays of 100 words of 20
letters, 3 rounds: checksum 768312975`.

BENCHTAB

## Verification

All five arms print the same output as `substrings.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: string slices by
`word[start..end].to_string()`, a guarded `Some(o) if *o != i` arm in a
`match` on `Map.get`, a tuple key `(i64, String)` in a `SortedMap` and
a nested tuple pattern `((_, piece), o)` over its walk, and a `String`
collected from `char`s in the harness. Collecting `String` pieces into
a `String` is refused with E0200, which names the fix: collect into a
`Vec[String]` and `join("")`.

LeetCode's Rust template took 29 `karac fix` edits in one run, the glue
included: `use std::collections::{HashMap, HashSet}` gave way to
`struct Solution {}`; `HashMap`/`HashSet` became `Map`/`Set`, `for s in
&arr` became `for s in ref arr`, `&s[i..j]` became `s[i..j]`, `||` and
`&&` became `or` and `and`, `Vec<String>` became `Vec[String]`,
`&Vec<String>` became `ref Vec[String]` and `Solution::` became
`Solution.`, and the glue's `arr.clone()` was dropped, the parameter
borrowing by default. `seen.insert(sub)`, `*cnt.entry(..).or_insert(0)
+= 1`, `cnt[sub]` and `best.as_str()` were kept as written.
