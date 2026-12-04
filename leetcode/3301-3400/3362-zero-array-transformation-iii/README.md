# 3362. Zero Array Transformation III

You are given an integer array `nums` and ranges `queries[i] = [l, r]`.
Each query may take at most one off each value in `[l, r]`, chosen for
each place on its own. Return the most queries that can be removed
with the rest still able to make `nums` all 0s, or -1 if even all of
them cannot.

```
nums = [2,0,2],   queries = [[0,2],[0,2],[1,1]]        ->  1
nums = [1,1,1,1], queries = [[1,3],[0,2],[1,3],[1,2]]  ->  2
nums = [1,2,3,4], queries = [[0,3]]                    ->  -1
```

**Constraints:** `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^5`,
`1 <= queries.length <= 10^5`, `0 <= l <= r < nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `removal.kara` ★ | a sweep from the left, the queries that have begun waiting in a `PriorityQueue` by where they end, largest first through the negated end. A place short of its value takes in the waiting query that reaches furthest, as it helps the most places to come; if none reaches the place, it cannot be cleared. The queries never taken in can all be removed. O((n + q) log q) |
| `removal_counts.kara` | the same sweep with the waiting queries counted in a `SortedMap` from where they end to how many end there; the furthest is its last key, and a count that falls to 0 is taken out. O((n + q) log n) |
| `removal_fenwick.kara` | the same sweep with the waiting queries counted by where they end in a Fenwick tree, a `struct Counts` with an `add(mut ref self, ..)` and a `furthest(self)` method that walks down the tree to the last end whose prefix count is the whole count. O((n + q) log n) |
| `removal_set.kara` | the same sweep with the waiting queries kept in a `SortedSet` of (end, index) pairs, so two that end at the same place stay apart; the furthest comes off with `pop_last` through `let Some((end, _)) = .. else`. O((n + q) log q) |
| `removal_solution.kara` | a Rust solution as LeetCode's Rust users write it: the queries sorted with `sort_unstable`, a `BinaryHeap` of right ends, a `vec![0i32; n + 1]` difference array for the queries in use, and `match heap.peek()` with a guarded `Some(&r)` arm inside the place's loop; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (nothing to clear, one query just enough, and two short queries
that one long one replaces), on one line; then 10^5 values and 10^5
queries, the constraints' most (all 1s under queries over everything;
random ranges with values up to 3, none above its place's reach; and the
same with one place raised past it), on one line; then 2000 random
arrays of 1 to 30 values from 0 to a top of 0 to 4, each with 1 to 20
random ranges, folded into a sum and a checksum. `removal.py` mirrors
the ★ arm, and its output is byte-identical.

```
[1, 2, -1, 2, 0, 2]
[99999, 99994, -1]
2000 random arrays: sum 10832, checksum 41298483
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of the queries to keep, picked by the bits
of a mask, each place's value followed through the kept queries that
cover it as the set of values it can reach, each query taking 0 or 1
off; the answer the most queries left out of a choice under which every
place can reach 0, or -1. It draws 2000 random arrays of 1 to 5 values
from 0 to a top of 0 to 3, each with 1 to 6 random ranges, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1, or from 0 to the number of queries |
| P3 | the queries in reverse order: the same answer |
| P4 | a query over the whole array added: at least one more, when it was not -1 |
| P5 | every value made 0: all the queries |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 3855: checksum 334826126, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, the same masks and sets of reachable values, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a query that ended before the place still used | P1 101, P6 101 |
| M2 | ★: a query in use taken to end one place early | P1 340, P4 66, P6 340 |
| M3 | counts: a query that ended before the place still used | P1 101, P6 101 |
| M4 | counts: the waiting query that ends soonest taken, not the furthest | P1 342, P6 342 |
| M5 | fenwick: the count of waiting queries never kept | P1 801, P6 801 |
| M6 | fenwick: the walk down the tree starting a level low | P1 171, P6 171 |
| M7 | set: the waiting query that ends soonest taken, not the furthest | P1 342, P6 342 |
| M8 | set: a query not waiting on the place where it begins | P1 618, P6 618 |
| M9 | solution: a query that ends at the place not used for it | P1 417, P6 417 |
| M10 | solution: a query in use taken to end one place early | P1 340, P4 66, P6 340 |

## Benchmarks

The bench runs the ★ arm on 10^5 random ranges over 10^5 places, the
constraints' most, drawn once; then 28 rounds, the r-th with each
place's value `(i + r) % 4`, none above the place's reach, in all five
languages. Every implementation prints `28 rounds over 100000 ranges:
sum 2799832, checksum 274993407`. Rust keeps the waiting ends in a
`BinaryHeap`, Go in a `container/heap`, and C in a max-heap of its own.

BENCHTAB

## Verification

All five arms print the same output as `removal.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: a `PriorityQueue` of
negated ends read by `match waiting.pop()` with a guarded `Some(far)`
arm and `_ => return -1`, a `Vec[Vec[i64]]` of ends by
where each query begins, `*waiting.entry(end).or_insert(0) += 1`, a
Fenwick `struct` walked down bit by bit, a `SortedSet[(i64, i64)]` built
from `iter().enumerate().map(|(k, q)| (q[0], q[1], k))` sorted, and
`let Some((end, _)) = waiting.pop_last() else { .. }`. The counts arm,
written with `waiting.last_key_value()`, drew E0236, and `karac fix`
wrote `last()`. It then drew E0516 twice on `let far = match
waiting.last() { Some((end, _)) => end, None => return -1 };`, followed
by `waiting.remove(far)`: `far` is held as a borrow of the map. No
machine fix came with it; I applied the help by hand, writing `*end`.
The same `match` with `None => -1` in place of the `return` checks
clean, so whether the key is a borrow turns on whether the other arm
diverges. That is noted for review.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 32 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` and `Vec<Vec<i32>>` became `Vec[i32]` and
`Vec[Vec[i32]]`; the parameter `mut queries` became `own` with `let mut
queries = queries;` as the body's first line; `sort_unstable()` became
`sort()`; `BinaryHeap::new()` became `PriorityQueue.max_first()`;
`vec![0i32; n + 1]` became `Vec.filled(n + 1, 0i32)`; `heap.peek()`
matched with `Some(&r) if r as usize >= i` became `heap.peek().cloned()`
with `Some(r) if r >= i`; `queries[j][0] as usize == i` lost its cast
and the `&&` before it became `and`; `diff[r as usize + 1]` became
`diff[r as i64 + 1]`; and in the glue `&Vec<i64>` and `&Vec<Vec<i64>>`
became `ref`, `|&x|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` was dropped. `heap.len() as i32` passed as
written.
