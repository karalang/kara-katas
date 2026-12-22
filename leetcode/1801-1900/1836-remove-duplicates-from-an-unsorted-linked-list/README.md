# 1836. Remove Duplicates From an Unsorted Linked List

Given the head of a linked list, find all the values that appear
more than once in the list and delete the nodes that have any of
those values. Return the head of the modified list, keeping the
original order of the nodes that stay.

```
head = [1,2,3,2]          ->  [1,3]
head = [2,1,1,2]          ->  []
head = [3,2,2,1,3,2,4]    ->  [1,4]
```

**Constraints:** `1 <= number of nodes <= 100000`,
`-100000 <= Node.val <= 100000`. The harness and bench draw values
from a small non-negative range (0 to 1000 in the harness, 0 to
10000 in the bench) so that duplicates are plentiful at 100000
numbers.

Each arm takes and returns `Vec[i64]` (the solution arm as
`Solution.delete_duplicates_unsorted`, taking `own Vec[i64]`); the
★ arm builds the actual linked list from the vector and flattens
the filtered list back. Results print comma-joined in brackets, so
an empty result prints as `[]`.

## Approaches

| file | mechanism |
|---|---|
| `delete_duplicates_unsorted.kara` ★ | build a `shared struct Node { val, mut next: Option[Node] }` list, count values in a `Map` walking it, rebuild a filtered list of the values occurring once by tail-append, then flatten it. O(n) |
| `delete_duplicates_unsorted_solution.kara` | the Solution template's arm: a `seen` set and a `duplicated` set of the values seen again, then `filter` the input down to the values not duplicated. O(n) |
| `delete_duplicates_unsorted_brute.kara` | for each element, count its occurrences by scanning the whole input pairwise; keep it only when the count is one. O(n^2) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's three
examples, the empty list, a single value, and a value repeated
three times (`[1,3] [] [1,4] [] [5] []`); 100000 numbers drawn from
0 to 1000, where every value repeats and nothing is kept (`100000
numbers: 0 kept, sum 0`); and 2000 random cases of 1 to 40 numbers
from 0 to 10, each result hashed elementwise after its length
(`2000 random cases: 5420 kept in all, checksum 434813594`). The
brute arm prints the same first and third lines, but its big line
runs the same draws on their first 2000 numbers only (`first 2000
of 100000 numbers: 291 kept, sum 153452`).
`delete_duplicates_unsorted.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
statement read literally: a value stays only when no other element
holds it. 1500 random cases of 0 to 12 numbers from 0 to 10. Every
case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the output is no longer than the input and holds no repeats |
| P3 | reversing the input reverses the output |
| P4 | appending a fresh value appends it to the output |
| P5 | shifting every value by the same amount shifts the output |
| P6 | the ★ arm's answer |

All 12,000 checks pass on every arm: `1500 cases: checksum
212720638, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 100000 numbers drawn from
0 to 10000; the sink folds each round's kept length + kept sum.
Every implementation prints `200 rounds of 100000 numbers: checksum
248531489`. The Kāra version builds the shared-node list and counts
in a `Map`; the Rust version counts in a `HashMap`; C counts in an
array over the bounded value range; Go a `map`; Python a `dict`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
