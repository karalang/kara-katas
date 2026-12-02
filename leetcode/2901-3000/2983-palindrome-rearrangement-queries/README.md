# 2983. Palindrome Rearrangement Queries

You are given a **0-indexed** string `s` having an **even** length `n`.

You are also given a **0-indexed** 2D integer array, `queries`, where
`queries[i] = [a_i, b_i, c_i, d_i]`.

For each query `i`, you are allowed to perform the following
operations:

- Rearrange the characters within the **substring** `s[a_i:b_i]`,
  where `0 <= a_i <= b_i < n / 2`.
- Rearrange the characters within the **substring** `s[c_i:d_i]`,
  where `n / 2 <= c_i <= d_i < n`.

For each query, your task is to determine whether it is possible to
make `s` a **palindrome** by performing the operations.

Each query is answered **independently** of the others.

Return *a **0-indexed** array* `answer`*, where* `answer[i] == true`
*if it is possible to make* `s` *a palindrome by performing operations
specified by the* `i`*th query, and* `false` *otherwise.*

```
s = "abcabc",     queries = [[1,1,3,5],[0,2,5,5]]  ->  [true, true]
s = "abbcdecbba", queries = [[0,2,7,9]]            ->  [false]
s = "acbcab",     queries = [[1,2,4,5]]            ->  [true]
```

**Constraints:** `2 <= n == s.length <= 10^5`; `1 <= queries.length <=
10^5`; `queries[i].length == 4`; `a_i == queries[i][0], b_i ==
queries[i][1]`; `c_i == queries[i][2], d_i == queries[i][3]`; `0 <= a_i
<= b_i < n / 2`; `n / 2 <= c_i <= d_i < n`; `n` is even; `s` consists of
only lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `queries.kara` ★ | the string folded in half, so place i of the first half faces place i of the reversed second half, and the right range mirrored into the same places. A pair free on neither side must already match, which a prefix count of mismatches answers; per letter, prefix counts give each side's pool, and what the pairs free on one side alone ask of it, the parts of each range outside the other found by `outside()`. Each side must hold what is asked, and both must keep the same letters. O(26 (n + queries)) |
| `queries_pairs.kara` | each query walks the facing pairs itself into two `[0; 26]` pools, a pair free on neither side failing on a mismatch and a side free alone asking its pool for the letter it faces; the pools must keep the same counts. O(n * queries) |
| `queries_sorted.kara` | each side's free letters gathered and sorted, and the letters each side must supply sorted too; a merge walk takes each asked letter out of its pool, an `Option[Vec[u8]]` that is `None` when one is missing, and the leftovers compare whole. O(n log n * queries) |
| `queries_maps.kara` | each side's free letters counted into a `Map[u8, i64]` with `*entry(..).or_insert(0) += 1`, every asked letter taken out with `get` and `insert`, or `remove` on the last one, and the two maps compared with `==`. O(n * queries) |
| `queries_solution.kara` | a Rust solution as LeetCode's Rust users write it: the second half reversed into `t`, prefix counts as `Vec<[i32; 26]>` over half-open ranges, the query turned so the left range starts first, and the three cases, apart, one inside the other and overlapping, each checked on its own, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
letters, LeetCode's most, near a palindrome from three letters with
one piece of each half shuffled, and 200 queries, the count true and a
checksum; then the same over 20000 random strings of 2 to 60 letters
from the first 2, 3 or 26, near a palindrome with 0 to 2 places
redrawn, each with 1 to 10 queries. The long string has 200 queries
rather than LeetCode's 10^5 because three of the arms walk the ranges
for every query, and 10^5 queries over 10^5 letters would take them
minutes in the interpreter. `queries.py` mirrors the ★ arm and its
output is byte-identical.

```
[true, true] [false] [true]
50 190778494
20000 random strings: 23786 of 109917 queries true, checksum 327262473
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query, every distinct arrangement of the
letters in `s[a..b]` tried with every distinct arrangement of those in
`s[c..d]`, and true when one pair of them leaves a palindrome. It draws
2000 random strings of 2 to 8 letters from the first 2 or 3, near a
palindrome with 0 to 2 places redrawn, each with 1 to 4 queries, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every letter moved one on, a to b, b to c, c to d: the same answers |
| P3 | the string reversed and each query mirrored, `[a, b, c, d]` to `[n-1-d, n-1-c, n-1-b, n-1-a]`: the same answers |
| P4 | the queries asked in reverse order: the answers in reverse |
| P5 | a query freeing both whole halves: true exactly when the halves hold the same letters |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 2598 of 5017 queries true:
checksum 34168074, 60000 checks over 5 arms: 0 failures` under every
lane in Verification, and a Python reading over the same strings gives
the same count and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left-only part reaching into the overlap | P1 366, P6 366 |
| M2 | ★: the leftover pools never compared | P1 547, P5 833, P6 547 |
| M3 | ★: a mismatch in both ranges counted twice | P1 11, P6 11 |
| M4 | pairs: a lone left side asking for its own letter | P1 306, P3 488, P6 306 |
| M5 | pairs: a pool short of a letter let through | P1 75, P6 75 |
| M6 | sorted: a missing asked letter ignored | P1 77, P6 77 |
| M7 | sorted: a lone right side asking for its own letter | P1 288, P3 488, P6 288 |
| M8 | maps: the leftover maps never compared | P1 547, P5 833, P6 547 |
| M9 | solution: one mismatch before the ranges let through | P1 111, P6 111 |
| M10 | solution: the left range asked for its whole length | P1 165, P3 302, P6 165 |

## Benchmarks

The bench draws 5 strings of 10^5 letters, LeetCode's most, near a
palindrome from three letters, each with 10^5 queries, LeetCode's
most, all first, then answers each twice by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `5 strings of 100000 letters with 100000 queries, 2 rounds:
checksum 357700986`.

BENCHTAB

## Verification

All five arms print the same output as `queries.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own and the differential checked clean as
written: the `outside()` ranges as a `Vec[(i64, i64)]` summed with
`.iter().map(|(lo, hi)| ..).sum()`, a closure over the mismatch prefix,
`Option[Vec[u8]]` from the merge walk, and `Map` equality. In ★, `(0..m).map(|i|
b[i] - b'a').collect()` into a `Vec[i64]` was refused, since the
subtraction is a `u8`; `karac fix` added the `as i64` to both halves.

LeetCode's Rust template took 86 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.as_bytes()` became `s.bytes()`; `Vec<..>` became `Vec[..]` and
`[i32; 26]` in a type `Array[i32, 26]`; `vec![x; m + 1]` became
`Vec.filled(m + 1, x)` and `Vec::with_capacity` `Vec.with_capacity`;
every `usize` became `i64`, and the `as usize` in an index went; `for q
in &queries` became `for q in ref queries`; the `&Vec<..>` parameters
became `ref Vec[..]` and the `&` on each argument went; `&&` became
`and`; `Self::` became `Solution.`. `s[m..].iter().rev().cloned()
.collect()`, the `[0i32; 26]` value, `==` on two arrays and
`(0..26).all(|k| ..)` passed as written.
