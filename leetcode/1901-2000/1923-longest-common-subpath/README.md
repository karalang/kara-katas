# 1923. Longest Common Subpath

There is a country of `n` cities numbered from `0` to `n - 1`. In this
country, there is a road connecting every pair of cities. There are `m`
friends numbered from `0` to `m - 1` who are traveling through the
country. Each one of them will take a path consisting of some cities.
Each path is represented by an integer array that contains the visited
cities in order. The path may contain a city more than once, but the
same city will not be listed consecutively. Given an integer `n` and a
2D integer array `paths` where `paths[i]` is an integer array
representing the path of the `i`th friend, return the length of the
longest common subpath that is shared by every friend's path, or `0` if
there is no common subpath at all. A subpath of a path is a contiguous
sequence of cities within that path.

```
n = 5, paths = [[0,1,2,3,4],[2,3,4],[4,0,1,2,3]]  ->  2    [2,3]
n = 3, paths = [[0],[1],[2]]                      ->  0
n = 5, paths = [[0,1,2,3,4],[4,3,2,1,0]]          ->  1
```

**Constraints:** `1 <= n <= 10^5`, `m == paths.length`, `2 <= m <=
10^5`, `sum(paths[i].length) <= 10^5`, `0 <= paths[i][j] < n`, the same
city is not listed multiple times consecutively in `paths[i]`.

The arms are `fn longest_common_subpath(n: i64, paths: Vec[Vec[i64]]) ->
i64`. They also answer a single path, its own length, which the harness
and the differential use though the constraints start at two.

## Approaches

| file | mechanism |
|---|---|
| `longest_common_subpath.kara` ★ | a length shared by every path has every shorter length shared too, so the longest is found by a binary search over lengths, each length tested by intersecting the paths' sets of window hashes, two rolling hashes to a window packed into one key. O(S log S) expected, S the cities over all paths |
| `longest_common_subpath_automaton.kara` | the suffix automaton of the shortest path; each other path walked through it, the longest match ending in each state carried up the suffix links, and each state's least match over the paths kept. O(S log S) |
| `longest_common_subpath_verified.kara` | the binary search with one rolling hash a window, one start of the first path kept for each hash, and every match in a later path confirmed city by city, so a collision cannot pass. O(S log S) expected |
| `longest_common_subpath_suffix_array.kara` | the paths joined, each followed by a separator of its own, the suffixes sorted by doubling and their common starts found by Kasai's walk; the answer is the largest least common start over a run of sorted suffixes from every path, the runs by a sliding window and their minima by a `VecDeque`. O(S log^2 S) |
| `longest_common_subpath_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ search in a closure, a `HashSet` of `(u64, u64)` hash pairs), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 0 1`);
five edges, one path, two equal paths, two cities taken in turn five
times and three, a shared stretch at the end of one path and the start
of the other, and the longest shared stretch not the first one found (`3
3 3 3 3`); the constraints' most, two paths of 50000 cities at random
holding a planted stretch of 1000, 10^5 paths of the same one city, and
one path of 10^5 cities (`the most: 1000 1 100000`); and 3000 random
cases of 1 to 4 paths of 1 to 8 cities from 3 (`3000 random cases: 195
sharing no city, checksum 158185945`). `longest_common_subpath.py`
mirrors the ★ arm, and its output is byte-identical; Python's check of
every stretch of the first path against every path agrees with it on
3000 more random cases. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm but the automaton and the harness check clean
as first written. The automaton compared `a.next[p].get(city) ==
Some(q)`, a `Map.get`'s `Option[ref i64]` against an `Option[i64]`, and
`karac fix` wrote `.cloned()` on the `get`. The Rust solution takes 28
fixes by `karac fix`'s count, and its diff is: `use
std::collections::HashSet;` to `struct Solution {}`; `Vec<Vec<i32>>` to
`Vec[Vec[i32]]`; the closure `|len: usize| -> bool` to `|len: i64|`;
`HashSet<(u64, u64)>` to `Set[(u64, u64)]` and `HashSet::new()` to
`Set.new()` twice; `let (mut h1, mut h2) = (0u64, 0u64)` to `let mut
(h1, h2) = (0u64, 0u64)`; `||` to `or`; `common.contains(&key)` to
`common.contains(key)`; and in the harness, `Vec<Vec<i64>>` to
`Vec[Vec[i64]]` twice, `|&c|` to `|c|`, `Solution::` to `Solution.`, and
the answer's `as i64` dropped. The solution takes `i32`s, so its harness
narrows the cities. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every stretch of the first path tried, city by city, against
every place in every path, and the longest that every path holds. It
runs 2000 random cases drawn as the harness draws them. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the paths in reverse order |
| P3 | every path walked backwards, so every shared stretch is shared backwards |
| P4 | no longer than the shortest path, and the cities renamed at random change nothing |
| P5 | one more path, a copy of the first, changes nothing |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 810249370, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried but M3. The automaton's first two edits passed every
check. The first, a match carried up a suffix link without being capped
at the link's own length, cannot change an answer, as each state's least
match starts at that length. The second, the states taken shortest first
in the suffix-link pass, changed no answer in a Python model of the arm
over 20,000 random cases of 2 to 5 paths of up to 12 cities from 2 to 4.
The pass itself matters in few cases this small: switched off, it fails
14 of the 2000.

| | edit | failures by property |
|---|---|---|
| M1 | ★: no key for the first window of each path | P1 861, P3 348, P5 510, P6 3444 |
| M2 | ★: the power that rolls a city off one place short | P1 1205, P3 409, P6 4820 |
| M3 | automaton: the suffix-link pass switched off | P1 14, P2 7, P3 18, P5 2, P6 14 |
| M4 | automaton: a match restarting from 0 after a suffix link, not from the link's length | P1 58, P2 26, P3 84, P6 58 |
| M5 | verified: each city rolled off one window late | P1 1196, P3 409, P6 1196 |
| M6 | verified: the first path's windows never kept as candidates | P1 1380, P5 510, P6 1380 |
| M7 | suffix array: one separator shared by every path | P1 176, P3 283, P4 112, P5 510, P6 176 |
| M8 | suffix array: the queue keeping rising maxima, not rising minima | P1 1009, P2 56, P3 279, P4 698, P5 981, P6 1009 |
| M9 | solution: a later path's window kept when the paths before it do not hold it | P1 1188, P2 719, P5 660, P6 1188 |
| M10 | solution: the first hash's power taken by the second modulus | P1 529, P3 143, P6 529 |

## Benchmarks

The bench builds 20 inputs once, each 4 paths of 25000 cities at random
from 50000 holding a planted stretch of 100 to 2099 cities from 50000
others, and makes 30 calls of the ★ arm, each call's input drawn from
the checksum so far. Each call is handed the paths themselves, not
copies, and builds its sets with each language's own: Rust's `HashSet`,
Kāra's `Set`, Go's `map`, and Python's `set`; C, which has none, takes
an open-addressing table with linear probing. It checks clean as first
written. Every implementation prints `30 calls: checksum 193797333`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.97 s against Rust's 0.77 s (0.80 s with overflow checks
on), C's 0.77 s and Go's 1.7 s; Python takes 22.9 s.
