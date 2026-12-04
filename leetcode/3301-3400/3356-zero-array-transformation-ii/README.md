# 3356. Zero Array Transformation II

You are given an integer array `nums` and queries `queries[i] = [l, r,
val]`. A query takes any amount from 0 to `val` off each value in `[l,
r]`, chosen for each place on its own. Return the least `k` such that
the first `k` queries, applied in order, can make `nums` all 0s, or -1
if no `k` can.

```
nums = [2,0,2],   queries = [[0,2,1],[0,2,1],[1,1,3]]  ->  2
nums = [4,3,2,1], queries = [[1,3,2],[0,2,1]]          ->  -1
```

**Constraints:** `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 5 *
10^5`, `1 <= queries.length <= 10^5`, `0 <= l <= r < nums.length`, `1 <=
val <= 5`.

## Approaches

| file | mechanism |
|---|---|
| `zero.kara` ★ | a binary search on `k`, each guess checked with a difference array of the first `k` queries' values, taken with `iter().take(k)`: every place needs as much reach as its value. -1 when even all of them fall short. O((n + q) log q) |
| `zero_sweep.kara` | one sweep from the left: a place short of its value takes in the next query, and the next, until it is covered; a query that ended before the place is used up for nothing, and one that reaches it adds its value from here to its end. O(n + q) |
| `zero_tree.kara` | the queries applied one at a time to a segment tree over what each place still needs, a `struct` with recursive `build` and `take` methods through `mut ref self`, a lazy subtraction per node and the largest need at the root. O(n + q log n) |
| `zero_gallop.kara` | a galloping search: the count doubled from 1 until it covers every place, then a binary search between the last count that fell short and that one; each count checked over the slice `queries[0..k]`, the prefix sums by `scan` and the comparison by `zip` and `all`. O((n + q) log q) |
| `zero_solution.kara` | a Rust solution as LeetCode's Rust users write it: the sweep, with a `vec![0i32; n + 1]` difference array, each query taken in by `let (l, r, v) = (queries[k][0] as usize, queries[k][1] as usize, queries[k][2]);`, and `diff[l.max(i)] += v`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (all 0 already, one query that is just enough, and the last of
three needed), on one line; then 10^5 values and 10^5 queries, the
constraints' most (every value 5 * 10^5 under queries over everything of
5 each; random ranges with each value the reach of the first 70000; the
reach of all of them with one place raised by 1; and values up to 3,
none above its place's full reach), on one line; then 2000 random arrays
of 1 to 30 values from 0 to a top of 0 to 6, each with 1 to 20 random
ranges of values 1 to 5, folded into a sum and a checksum. `zero.py`
mirrors the ★ arm, and its output is byte-identical.

```
[2, -1, 0, 1, 3]
[100000, 70000, -1, 8975]
2000 random arrays: sum 4282, checksum 52243873
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each count `k` of queries from 0 up, each place's
value followed through the first `k` queries as a `SortedSet` of the
values it can reach, each query that covers the place taking any amount
from 0 to its value off any of them, never below 0; the answer the
first `k` at which every place can reach 0, or -1. It draws 2000 random
arrays of 1 to 6 values from 0 to a top of 0 to 8, each with 1 to 6
random ranges of values 1 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | 0 exactly when every value is 0, else -1 or from 1 to the number of queries |
| P3 | the queries listed twice over: the same answer when it is not -1, else -1 or past the first copy |
| P4 | every query's value doubled: an answer no later, and -1 only if it was |
| P5 | every value halved, rounded down: an answer no later, and -1 only if it was |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 1316: checksum 630626968, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, the same sets of reachable values, gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the binary search stopping one count short | P1 915, P2 332, P3 75, P6 915 |
| M2 | ★: each range taken to end one place early | P1 814, P6 814 |
| M3 | sweep: a query that ended before the place still counted | P1 189, P6 189 |
| M4 | sweep: a query that begins later put to work at once | P1 411, P6 411 |
| M5 | tree: a node's subtraction forgotten when it is rebuilt | P1 133, P6 133 |
| M6 | tree: the right half of a range never taken from | P1 344, P6 344 |
| M7 | gallop: the binary search stopping a count late | P1 149, P3 59, P6 149 |
| M8 | gallop: each count read as one query fewer | P1 915, P6 915 |
| M9 | solution: the value added from the query's start, not from the place | P1 267, P4 19, P5 48, P6 267 |
| M10 | solution: a query that ended before the place still counted | P1 68, P6 68 |

## Benchmarks

The bench runs the ★ arm on 10^5 random ranges of values 1 to 5 over
10^5 places, the constraints' most, drawn once; then 24 rounds, the
r-th with the values the reach of the first `4000 * r` ranges, less one
at every other place, in all five languages. Every implementation prints
`24 rounds over 100000 ranges: sum 1200000, checksum 383045643`. Each
check builds its difference array afresh, as the ★ arm does; C frees
its own.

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

All four arms of my own checked clean as written: `queries.iter()
.take(k)`, `let q = ref queries[used];` read after `used += 1` and
before a `continue`, recursive methods on a `struct` through `mut ref
self` with `self.build(2 * node, ..)`, `for (k, q) in queries.iter()
.enumerate()` returning `k + 1`, `queries[0..k].iter()`, a `scan`
closure `|sum, d| Some((sum + d, sum + d))`, and a `loop` with a `break`
after `k = at`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 20 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` and `Vec<Vec<i32>>` became `Vec[i32]` and
`Vec[Vec[i32]]`; `vec![0i32; n + 1]` became `Vec.filled(n + 1, 0i32)`,
its suffix kept; both `as usize` casts in the tuple `let (l, r, v) =
(..)` became `as i64`; and in the glue `&Vec<i64>` and `&Vec<Vec<i64>>`
became `ref`, `|&x|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` was dropped. `sum + diff[i] < nums[i]`,
`diff[l.max(i)] += v` and `k as i32` passed as written.
