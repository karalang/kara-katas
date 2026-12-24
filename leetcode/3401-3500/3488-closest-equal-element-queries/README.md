# 3488. Closest Equal Element Queries

You are given a circular array `nums` and an array
`queries`. For each query `i`, find the minimum
distance between the element at index `queries[i]`
and any other index `j` in the circular array where
`nums[j] == nums[queries[i]]`; if no such index
exists, the answer for that query is `-1`. Return the
answers in query order.

```
nums = [1,3,1,4,1,3,2], queries = [0,3,5]  ->  [2,-1,3]
nums = [1,2,3,4], queries = [0,1,2,3]      ->  [-1,-1,-1,-1]
```

**Constraints:** `1 <= queries.length <= nums.length
<= 10^5`; `1 <= nums[i] <= 10^6`; `0 <= queries[i] <
nums.length`. Each arm is `fn solve_queries(nums:
Vec[i64], queries: Vec[i64]) -> Vec[i64]` (the
solution arm as `Solution.solve_queries`; the brute
arm as `solve_queries_brute`), keeping LeetCode's own
method name (`solveQueries`) for the question.

## Approaches

Only the nearest occurrence on each side can be the
closest, so every arm is a way of finding, for a
queried index, its predecessor and successor among the
indices holding the same value on the circle. The
distance to each is measured the short way round --
the wrap from the last occurrence back to the first
crosses the array boundary -- and the smaller of the
two is the answer. A value occurring once has no
other occurrence at all, which is exactly the `-1`
case; `n = 1` is that case, and two occurrences
opposite each other in an even-length array answer
`n / 2` from both sides at once.

| file | mechanism |
|---|---|
| `closest_equal_element_queries.kara` ★ | one pass grouping the indices of each value into a `Map[i64, Vec[i64]]` (each group in increasing order); each query binary-searches its own index inside its group with `partition_point` and takes the nearer of the previous and next group members, wrapping within the group across the boundary; a group of one answers `-1`; O(n + q log n) expected |
| `closest_equal_element_queries_solution.kara` | the Solution template's arm: precompute every index's answer with two sweeps over the doubled array -- a last-seen `Map[i64, i64]` forward gives the previous occurrence's distance, the same map backward gives the next one's, and the nearer candidate wins; a value occurring once only meets itself one full lap away at distance exactly `n`, so a best distance of `n` reads back as `-1`; queries are then table lookups; O(n + q) expected |
| `closest_equal_element_queries_brute.kara` | no grouping, no precomputation, no state between queries: for each query scan every other index, and among equal values keep the smallest circular distance `min(|q - j|, n - |q - j|)`; `-1` when the scan finds none; O(n * q) |
| `differential.kara` | the three arms against a literal oracle that expands the distance `d = 1, 2, ...` and checks the two indices `d` steps away on the circle, twelve more properties |

Idiomatic probing notes. Everything probed worked as
written: the entry API for grouping,
`positions.entry(nums[i]).or_insert(Vec.new()).push(i)`
on a `Map[i64, Vec[i64]]`, reading a group back with
`positions.get(nums[q]).unwrap()`, locating the query
inside it with `group.partition_point(|p| p < q)`,
the solution arm's `match last.get(v) { Some(prev) =>
..., None => {} }` and its backward sweep over
`(0..2 * n).rev()`, and the brute arm's `(q - j).abs()`
with `straight.min(n - straight)`. In the
differential the oracle takes `nums: ref Vec[i64]` and
`queries: ref Vec[i64]` and is called as
`oracle(nums, queries)`, `ref` not being written at
call sites, and the arms' bare parameters already
borrow, so the same `nums` and `queries` go to all
three arms and to the property variants without
clones except where a variant is built. No feature
gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `[5]` (the single element), `[5,5]` and
`[5,6]` at `n = 2`, all-same `[7,7,7]`, the
wrap-adjacent `[1,2,1]`, `[1,2,3,1]` queried at both
ends, `[1,2,3,4,1]` with a singleton in the middle,
`[2,1,2,1,2]` queried everywhere,
`[10,20,30,20,10,40]` queried everywhere, the
repeated query `[3,1,3]` at `[0,0,2,1]`, the
constraint-maximum value `[1000000,1,1000000]`, the
adjacent pairs `[1,1,2,2,3,3]`, the opposite pair
`[9,1,9,2]`, and the opposite pair at `n = 8`
`[4,5,6,7,4,8,9,10]`, the answer vectors flattened
and space-joined (`2 -1 3 -1 -1 -1 -1 -1 1 1 -1 -1 1
1 1 1 -1 1 1 1 1 1 -1 1 2 2 2 1 2 2 -1 2 2 -1 1 1 1
-1 1 1 1 1 1 1 1 1 2 2 4 4`); a big case, `n = 2000`
values in `1..50` from the LCG (seed 1234567)
querying every index in order, sized so the brute
arm's per-query scan of the whole array still
finishes while the star and solution arms are
near-linear at the constraint maximum, which answers
`big case: checksum 509887759`; and 1000 random cases
from the LCG (seed 3488: `n` in `1..12` drawn first,
then the `n` values in `1..4`, then the query count
in `1..n`, then that many query indices in `0..n`, so
duplicates, wrap-around neighbours, singletons and
repeated queries are all common) (`1000 random cases:
checksum 426491522`). The checksums fold in each
answer element as `check = (check * 131 + got) %
1000000007`.
`closest_equal_element_queries.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: for each query, expand the
distance `d = 1, 2, ...` and check the two indices
`d` steps away on the circle, `(q + d) mod n` and
`(q - d) mod n`, exactly as the statement reads --
no grouping, no sweeps, no distance formula -- with
`-1` when no `d` up to `n / 2` reaches an equal
value. 1200 random cases from the LCG (seed 3488:
`n` in `1..10` drawn first, then the `n` values in
`1..4`, then the query count in `1..n`, then that
many query indices in `0..n`).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | every answer is `-1` or between 1 and `n / 2` |
| P3 | the answer is `-1` exactly when the queried value occurs once |
| P4 | the answer is 1 exactly when a circular neighbour holds the same value |
| P5 | rotating the array by one and shifting every query with it changes nothing |
| P6 | reflecting the circle (index `i` to `(n - i) mod n`) changes nothing |
| P7 | asking the same query twice gives the same answer twice |
| P8 | relabelling every value by the same offset changes nothing |
| P9 | one repeated value answers 1 everywhere (`-1` for the single element) |
| P10 | distinct values answer `-1` everywhere |
| P11 | slipping a unique filler between every pair of neighbours doubles every distance and keeps every `-1` |
| P12 | querying every index, the number of `-1` answers is the number of values occurring once |
| P13 | the arms agree |

All 19,200 checks pass: `1200 cases: checksum
494292882, 19200 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer element as
in the harness.

## Benchmarks

The bench runs the ★ arm on 50 random instances of
`n = 10000` values in `1..1000` with 10000 queries
from the LCG (seed 3488: the values drawn first, then
the queries), folding each answer element into the
checksum. Every implementation prints `50 random
cases: checksum 523532940`; that sink was verified
identical across the Kara, Rust, C and Python
mirrors, and `bench.sh` checks the compiled Kara sink
against the mirrors before timing. Generation is
inside the timed region for every implementation; per
case it builds the value and query arrays and groups
10000 indices by value (one flat array laid out by a
counting pass over the bounded value range in the C
mirror, where the other mirrors use a map of
vectors), so generation and the grouping pass are the
same order of magnitude. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 75 ms, Rust 57 ms (59 ms overflow-checks), C 30 ms, Python 903 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
