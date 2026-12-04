# 3355. Zero Array Transformation I

You are given an integer array `nums` and ranges `queries[i] = [l, r]`.
For each query in order, you may pick any set of places in `[l, r]` and
take one off the value at each. Return whether `nums` can be made all
0s once every query is applied.

```
nums = [1,0,1],   queries = [[0,2]]        ->  true
nums = [4,3,2,1], queries = [[1,3],[0,2]]  ->  false
```

**Constraints:** `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^5`,
`1 <= queries.length <= 10^5`, `0 <= l <= r < nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `zero.kara` ★ | a difference array marks where each range begins and ends, its running sum is how many queries reach each place, and every place needs at least its value, since each query can take one from every place it reaches or leave it. O(n + q) |
| `zero_heap.kara` | a sweep from the left with the queries sorted by where they begin: each place lets in the ones that begin there and drops from a `PriorityQueue` of ends, smallest first, those that ended before it, read with `while let Some(end) = ends.peek()`; what is left reaches the place. O((n + q) log q) |
| `zero_fenwick.kara` | a Fenwick tree over the difference array, a `struct` with an `add(mut ref self, ..)` and a `prefix(self, ..)` method, each place's reach its prefix sum, checked with `(0..n).all(..)`. O((n + q) log n) |
| `zero_events.kara` | the ranges as events in a `SortedMap` from a place to how the reach changes there, walked in order: between two events the reach stays the same, so only the largest value in that stretch must be covered. O(q log q + n) |
| `zero_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![0; n + 1]` difference array indexed by `q[0] as usize`, and the check as one chain, the running sum by a `scan` that writes its state through `*s += d`, zipped with the values and tested by `all`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and five
more (a lone 0, a 2 met by two queries, 1 2 1 met exactly, a 2 above its
place's reach, and a place no query reaches), on one line; then 10^5
values and 10^5 queries, the constraints' most (all 1s under one query
over everything and 99999 over one place each; random ranges with each
value its place's reach, then one place raised by 1; and values up to 5
under the same ranges), on one line; then 2000 random arrays of 1 to 30
values from 0 to a top of 0 to 4, each with 1 to 20 random ranges,
folded into a count and a checksum. `zero.py` mirrors the ★ arm, and
its output is byte-identical.

```
[true, false, true, true, true, false, false]
[true, true, false, false]
2000 random arrays: 1071 true, checksum 357104190
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the arrays that can be reached, query by query, from
`nums`, in a `SortedSet[Vec[i64]]`, each query taking one from any
choice of the places in its range that are above 0, picked by the bits
of a mask, and the answer whether the array of 0s is among them. It
draws 2000 random arrays of 1 to 5 values from 0 to a top of 0 to 3,
each with 1 to 4 random ranges, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the queries in reverse order: the same answer |
| P3 | a query over the whole array added: a true stays true |
| P4 | every value made 0: true |
| P5 | the first value raised past the number of queries: false |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, 1341 true: checksum 646284153, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, the same sets of reachable arrays, gives
the same count and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each range taken to end one place early | P1 519, P6 519 |
| M2 | ★: a place let fall one short of its value | P1 391, P5 769, P6 391 |
| M3 | heap: a query dropped at the place where it ends | P1 519, P6 519 |
| M4 | heap: a place needing one query more than its value | P1 550, P4 706, P6 550 |
| M5 | fenwick: each range taken to end one place early | P1 519, P6 519 |
| M6 | fenwick: a place read as the prefix before it | P1 527, P6 527 |
| M7 | events: the reach set to each change, not moved by it | P1 651, P4 984, P6 651 |
| M8 | events: the last place of each stretch not looked at | P1 427, P5 1399, P6 427 |
| M9 | solution: a place needing more than its value | P1 550, P4 706, P6 550 |
| M10 | solution: each query counted twice where it begins | P1 335, P5 1037, P6 335 |

## Benchmarks

The bench runs the ★ arm on 10^5 random ranges over 10^5 places, the
constraints' most, drawn once, with each value its place's reach; then
400 rounds, each setting one place to its reach plus 0 or 1 by turns and
answering again, in all five languages. Every implementation prints
`400 rounds over 100000 ranges: 200 true, checksum 457835450`. Each
builds its difference array afresh on every call, as the ★ arm does; C
frees its own.

BENCHTAB

## Verification

All five arms print the same output as `zero.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: a `Vec[(i64, i64)]`
sorted and read with `.0` and `.1`, `while let Some(end) = ends.peek()`
with a `break` and a `pop()` in the body, `ends.len() < nums[i]`, `i +=
i & -i` and `i -= i & -i` in a `struct`'s methods, `(0..n).all(|i|
fenwick.prefix(i) >= nums[i])`, `*events.entry(q[0]).or_insert(0) +=
1`, a `SortedMap` walked into a `Vec` of pairs, `let (from, change) =
places[w];`, and `(from..to).map(|i| nums[i]).max().unwrap_or(0)`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 22 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` and `Vec<Vec<i32>>` became `Vec[i32]` and
`Vec[Vec[i32]]`; `vec![0; n + 1]` became `Vec.filled(n + 1, 0)`; `for q
in &queries` became `for q in ref queries`; `diff[q[0] as usize]` lost
its cast; the `scan` closure that wrote `*s += d` and returned
`Some(*s)` became `|s, d| { let s = s + d; Some((s, s)) }`, on one line
where it spread over four; `|(&x, c)|` lost its `&`; and in the glue
`&Vec<i64>` and `&Vec<Vec<i64>>` became `ref`, `|&x|` lost its `&` and
`Solution::` became `Solution.`. On the next line, `diff[q[1] as usize +
1]` kept its cast: the `as usize` there is an operand of `+`, and
W0327, the warning that fixes `as usize` in an index or a `let`, does
not reach it, so `karac check` reports nothing. That gap is noted for
review; the arm keeps the cast as `karac fix` left it.
