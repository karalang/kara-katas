# 1851. Minimum Interval to Include Each Query

You are given a 2D integer array `intervals`, where `intervals[i] =
[left_i, right_i]` describes the `i`th interval starting at `left_i` and
ending at `right_i` (inclusive). The size of an interval is defined as
the number of integers it contains, or more formally `right_i - left_i +
1`. You are also given an integer array `queries`. The answer to the
`j`th query is the size of the smallest interval `i` such that `left_i
<= queries[j] <= right_i`. If no such interval exists, the answer is
`-1`. Return an array containing the answers to the queries.

```
intervals = [[1,4],[2,4],[3,6],[4,4]], queries = [2,3,4,5]       ->  [3,3,1,4]
intervals = [[2,3],[2,5],[1,8],[20,25]], queries = [2,19,5,22]   ->  [2,-1,4,6]
```

**Constraints:** `1 <= intervals.length <= 10^5`, `1 <= queries.length
<= 10^5`, `intervals[i].length == 2`, `1 <= left_i <= right_i <= 10^7`,
`1 <= queries[j] <= 10^7`.

The arms are `fn min_interval(intervals: Vec[Vec[i64]], queries:
Vec[i64]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `min_interval.kara` ★ | offline: the intervals by left end and the queries by value, so each query opens every interval starting at or before it, the open ones in a `PriorityQueue` of (size, right end), smallest first. Those ending before the query are dropped from the top, and the top is the answer. O((n + q) log n) |
| `min_interval_jump.kara` | the intervals smallest first, each answering every query inside it not yet answered: the queries sorted, the first inside found by `partition_point`, and the answered ones jumped over by a union-find of the next place not yet answered. O(n log n + q log q) |
| `min_interval_set.kara` | the intervals smallest first, the query values not yet answered in a `SortedSet`, each interval taking out every value in its `range` and answering it in a `Map` from value to size. O(n log n + q log q) |
| `min_interval_tree.kara` | a tree over the sorted distinct query values, each interval laid over the span of values inside it, keeping the least size at each node; a query's answer is the least on the path from the root to its leaf. O((n + q) log q) |
| `min_interval_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `BinaryHeap` of `Reverse((size, right))`, the intervals sorted in place), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[3, 3, 1,
4] [2, -1, 4, 6]`); six edges, a query before, between and after the
intervals, a one-point interval inside a long one, two equal intervals,
queries at both ends of an interval, the same query twice, and the least
and most values (`[-1, -1, -1] [1, 100] [5] [6, 6, 3, 3] [2, 2] [1, 1,
10000000]`); the constraints' most, 10^5 intervals with ends up to 10^7
and lengths up to 10^4, and 10^5 queries, the answers summed, and the
same with lengths up to 10^7 (`the most: 125376710 2910341833`); and
3000 random cases of 1 to 12 intervals within 1 to 20 and 1 to 8 queries
from 0 to 21 (`3000 random cases: checksum 515295569`).
`min_interval.py` mirrors the ★ arm, with `heapq` as the queue, and its
output is byte-identical. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and jump arms and the harness check clean as first
written. The set arm first read its answer with `found.get(q).copied()`;
check refuses `copied` with E0236, and `karac fix` makes it `.cloned()`.
The tree arm first wrote its laying method as Rust's `fn lay(mut self,
..)`; check refuses it with E0001, and `karac fix` makes it `mut ref
self`. The Rust solution takes 33 fixes by `karac fix`'s count, and its
diff is: the `Reverse` and `BinaryHeap` imports taken off and `struct
Solution {}` added; `mut intervals: Vec<Vec<i32>>` to `intervals: own
Vec[Vec[i32]]`, with `let mut intervals = intervals;`; `sort_unstable`
to `sort`; `Vec<(i32, usize)>` to `Vec[(i32, i64)]` and `|(i, &q)|` to
`|(i, q)|`; `BinaryHeap::new()` to `PriorityQueue.new()`, and
`Reverse((r - l + 1, r))` to `(r - l + 1, r)`, as a `PriorityQueue` pops
the least first; `Some(&Reverse((_, r))) = heap.peek()` to `Some((_, r))
= heap.peek().cloned()`; `vec![-1; queries.len()]` to
`Vec.filled(queries.len(), -1)`; `&&` to `and`; and in the harness, its
wrapper's parameter made `own` and three `.clone()`s dropped. The
solution takes and gives `i32`s, so its harness narrows each list and
widens the answer back. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: for each query, every interval looked at, and of those that
hold it, the least size, or -1 when none does. It runs 2000 random cases
of 1 to 12 intervals within 1 to 20 and 1 to 8 queries from 0 to 21.
Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | each answer the size of an interval holding its query, or -1 only when none does |
| P3 | the intervals in reverse order give the same answers |
| P4 | every interval and query 5 higher gives the same answers |
| P5 | an interval of one point at the first query answers it with 1 and makes no other answer larger |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 982242148, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: an interval ending at the query dropped | P1 981, P2 431, P5 2000, P6 3924 |
| M2 | ★: each size one short | P1 1864, P2 1864, P5 2000, P6 7456 |
| M3 | jump: a query at an interval's left end skipped | P1 963, P2 401, P5 2000, P6 963 |
| M4 | jump: the intervals taken by left end, not size | P1 1435, P3 446, P5 1471, P6 1435 |
| M5 | set: a query at an interval's right end left out | P1 981, P2 431, P5 2000, P6 981 |
| M6 | set: an answered query left waiting, so a larger interval answers it again | P1 1524, P5 1471, P6 1524 |
| M7 | tree: a query at an interval's right end left out | P1 981, P2 431, P5 2000, P6 981 |
| M8 | tree: only the leaf's size read, not the least on the path | P1 1082, P2 1051, P6 1082 |
| M9 | solution: an interval ending at the query dropped | P1 981, P2 431, P5 2000, P6 981 |
| M10 | solution: the intervals walked from the right | P1 1512, P2 1512, P5 1532, P6 1512 |

## Benchmarks

The bench builds one list of 10^5 intervals once, with ends up to 10^7
and lengths up to 10^5, and one of 10^5 queries, and makes 20 calls of
the ★ arm, each on the first 50000 to 99999 intervals and on 5 * 10^4
queries, the intervals' count and the queries' place drawn from the
checksum so far. Each call is handed its own copy of its intervals and
queries. C and Go write the queue out as a binary heap, and C copies
each interval as its own two-number array, as LeetCode's C signature
takes them. It checks clean as first written. Every implementation
prints `20 calls: checksum 630097070`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.26 s against Rust's 0.33 s (0.32 s with
overflow checks on), C's 0.62 s and Go's 1.00 s; Python takes 3.9 s.
