# 3275. K-th Nearest Obstacle Queries

There is an infinite 2D plane. You are given a positive integer `k`. You
are also given a 2D array `queries`, which contains the following
queries: `queries[i] = [x, y]`: build an obstacle at coordinate `(x,
y)` in the plane. It is guaranteed that there is no obstacle at this
coordinate when this query is made. After each query, you need to find
the distance of the `k`-th nearest obstacle from the origin. Return an
integer array `results` where `results[i]` denotes the `k`-th nearest
obstacle after query `i`, or `results[i] == -1` if there are less than
`k` obstacles. Note that initially there are no obstacles anywhere. The
distance of an obstacle at coordinate `(x, y)` from the origin is given
by `|x| + |y|`.

```
queries = [[1,2],[3,4],[2,3],[-3,0]], k = 2  ->  [-1, 7, 5, 3]
queries = [[5,5],[4,4],[3,3]], k = 1         ->  [10, 8, 6]
```

**Constraints:** `1 <= queries.length <= 2 * 10^5`, all `queries[i]`
are unique, `-10^9 <= queries[i][0], queries[i][1] <= 10^9`, `1 <= k <=
10^5`.

## Approaches

| file | mechanism |
|---|---|
| `obstacles.kara` ★ | a max-first `PriorityQueue` holding the `k` nearest distances so far: each new one pushed, the largest popped past `k`, and the largest held, `peek`, the answer once there are `k`. O(n log k) |
| `obstacles_fenwick.kara` | offline: the distinct distances ranked with `partition_point`, a Fenwick tree counting the placed ones by rank, and the `k`-th found by descending the tree's powers of two. O(n log n) |
| `obstacles_multiset.kara` | the `k` nearest as a multiset, a `SortedMap` from distance to count, trimmed with `pop_last` past `k`, the answer its `last` key. O(n log k) |
| `obstacles_blocks.kara` | offline with square-root blocks: a count per rank and per block of ranks, whole blocks skipped while their counts stay below `k`, then the ranks walked. O(n sqrt n) |
| `obstacles_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BinaryHeap`, a max-heap, trimmed past `k`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and one
more (`k` past the number of obstacles throughout), one line each; then
200000 obstacles, the constraints' most, with `k = 1`, 1000 and `10^5`,
each result folded to a hash, on one line; then 2000 random runs of 1
to 30 obstacles with coordinates from -10 to 10 and `k` from 1 to 10,
folded into a checksum. The random runs may place two obstacles at one
point, which the statement rules out; every arm handles it the same way,
as one more distance. `obstacles.py` mirrors the ★ arm, and its output
is byte-identical.

```
[-1, 7, 5, 3]
[10, 8, 6]
[-1, -1]
546048216 22758076 979279775
2000 random runs: checksum 964700298
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: after each query, every obstacle placed so far measured
by `|x| + |y|`, the distances sorted, and the `k`-th taken, or -1 while
fewer than `k` are placed. It draws 2000 random runs of 1 to 15
obstacles with coordinates from -6 to 6, so that equal distances are
common, and `k` from 1 to 8, all before any arm answers.

| | property |
|---|---|
| P1 | the results are the literal reading's |
| P2 | the first `k - 1` results are -1 and the rest are distances, at least 0 |
| P3 | from the `k`-th query on, no result is larger than the one before |
| P4 | every obstacle turned a quarter about the origin: the same results |
| P5 | `k = 1`: the nearest distance so far after each query |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 runs, result sum 52482: checksum 125994451, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same runs, sorting the distances after each query, gives
the same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the queue trimmed once it holds k | P1 1473, P2 1473, P5 2000, P6 1473 |
| M2 | ★: the queue popping its smallest | P1 1453, P3 1213, P5 1852, P6 1453 |
| M3 | fenwick: one too many counted below at each step of the descent | P1 1034, P5 608, P6 1034 |
| M4 | fenwick: the update climbing one index at a time | P1 944, P6 944 |
| M5 | multiset: a repeated largest distance never given up | P1 601, P5 415, P6 601 |
| M6 | multiset: the held count never lowered | P1 1352, P2 1352, P5 1868, P6 1352 |
| M7 | blocks: each distance counted twice by rank | P1 1142, P6 1142 |
| M8 | blocks: the (k - 1)-th sought | P1 1383, P5 1487, P6 1383 |
| M9 | solution: y's sign kept | P1 1317, P2 416, P4 1388, P5 1812, P6 1317 |
| M10 | solution: 0 for fewer than k obstacles | P1 1779, P2 1779, P6 1779 |

M3 first let the Fenwick descent step onto a prefix count of exactly
`k`. The descent then stopped one rank too far, and past the last rank
when the counts of all the ranks came to `k` or less: an index out of
bounds under both backends rather than a kill, so it was replaced by the
edit above.

## Benchmarks

The bench runs the ★ arm on 200000 obstacles, the constraints' most,
with coordinates from `-10^9` to `10^9`, queried with `k = 1`, 10, 100,
1000, `10^4` and `10^5`, 6 rounds, all drawn before any is answered, in
all five languages. C and Go use a hand-written binary max-heap, Rust a
`BinaryHeap` and Python `heapq` on negated distances; C allocates the
heap and the results at their final size, the others grow them. Every
implementation prints `200000 obstacles, 6 values of k, 6 rounds: result
sum 1402143316871532, checksum 100201715`.

BENCHTAB

## Verification

All five arms print the same output as `obstacles.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: a max-first
`PriorityQueue[i64]` with `peek` dereferenced; `partition_point` and
`binary_search` on a sorted, deduplicated `Vec`; the Fenwick update's
lowest set bit as `i & (0 - i)`; `SortedMap` with `pop_last`, `last` and
`m[k] = v`; and a `continue` inside a `for` over an enumerated iterator.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 20 fixes; a second run found nothing left. The `use
std::collections::BinaryHeap;` line gave way to `struct Solution {}`; `k
as usize` became `k as i64`; `BinaryHeap::new()` became
`PriorityQueue.max_first()`, keeping Rust's largest-first order;
`Vec::with_capacity` became `Vec.with_capacity`; and in the glue
`&Vec<Vec<i64>>` became `ref Vec[Vec[i64]]`, `|&v|` lost its `&` and
`Solution::` became `Solution.`. `for q in queries` over the parameter,
`q[0].abs()` on an `i32` and `*pq.peek().unwrap()` passed as written.
