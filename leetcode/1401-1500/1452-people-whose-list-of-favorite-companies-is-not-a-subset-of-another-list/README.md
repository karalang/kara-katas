# 1452. People Whose List of Favorite Companies Is Not a Subset of Another List

Given `favoriteCompanies[i]`, the list of favorite companies of
person `i`, return the indices of people whose list is not a subset
of any other person's list, in ascending order. Equal lists are
subsets of each other, so duplicates are all excluded.

```
[["leetcode","google","facebook"],["google","microsoft"],
 ["google","facebook"],["google"],["amazon"]]        ->  [0,1,4]
[["leetcode","google","facebook"],["leetcode","amazon"],
 ["facebook","google"]]                              ->  [0,1]
[["leetcode"],["google"],["facebook"],["amazon"]]    ->  [0,1,2,3]
```

**Constraints:** `1 <= favoriteCompanies.length <= 100`, each list
has 1 to 500 distinct company names.

Each arm is `fn people_indexes(favorite: Vec[Vec[String]]) ->
Vec[i32]` (the solution arm as `Solution.people_indexes`).

## Approaches

| file | mechanism |
|---|---|
| `people_indexes.kara` ★ | a `Set[String]` per person, `is_subset` tested against every other list. O(n^2) subset tests |
| `people_indexes_solution.kara` | the Solution template's arm: sort indices by list size descending (`sort_by` with `cmp`), test each size group only against larger lists and its own group. O(n^2) worst case |
| `people_indexes_brute.kara` | pairwise `contains` scans over the raw lists, no sets. O(n^2) list scans |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's three
examples and two identical lists (`0,1,4 | 0,1 | 0,1,2,3 | `, the
last empty); 2000 people with lists of up to 8 drawn from 12
companies (176 indices survive); and 2000 random cases of 1 to 12
people from 6 companies (`2000 random cases: 4801 indices in all,
checksum 385913866`). The brute arm prints the same first and third
lines, but its big line runs the first 200 of the 2000 people.
`people_indexes.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: pairwise containment scans. 1200 random cases of 1
to 10 people, lists of up to 5 from 5 companies.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | indices strictly ascending |
| P3 | nobody kept is covered by another list |
| P4 | everybody dropped is covered |
| P5 | appending an empty list changes nobody |
| P6 | the ★ arm's answer |

All 9,600 checks pass: `1200 cases: checksum 793401150, 9600 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of 1000 people, lists of up to
8 drawn from a pool of 100 companies (`c0`..`c99` strings in Kāra and
Python; integer ids in Rust, C and Go, C using 100-bit masks). Every
implementation prints `50 rounds of 1000 people: checksum 143623981`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
