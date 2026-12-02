# 3092. Most Frequent IDs

The problem involves tracking the frequency of IDs in a collection that
changes over time. You have two integer arrays, `nums` and `freq`, of
equal length `n`. Each element in `nums` represents an ID, and the
corresponding element in `freq` indicates how many times that ID should
be added to or removed from the collection at each step.

- **Addition of IDs:** If `freq[i]` is positive, it means `freq[i]` IDs
  with the value `nums[i]` are added to the collection at step `i`.
- **Removal of IDs:** If `freq[i]` is negative, it means `-freq[i]` IDs
  with the value `nums[i]` are removed from the collection at step `i`.

Return an array `ans` of length `n`, where `ans[i]` represents the
**count** of the *most frequent ID* in the collection after the `i`th
step. If the collection is empty at any step, `ans[i]` should be 0 for
that step.

```
nums = [2,3,2,1], freq = [3,2,-3,1]  ->  [3,3,2,2]
nums = [5,5,3],   freq = [2,-2,1]    ->  [2,0,1]
```

**Constraints:** `1 <= nums.length == freq.length <= 10^5`; `1 <=
nums[i] <= 10^5`; `-10^5 <= freq[i] <= 10^5`; `freq[i] != 0`; the input
is generated such that the occurrences of an ID will not be negative in
any step.

## Approaches

Each step changes one id's count, and the answer is the largest count
after it, so the counts need a structure that gives its largest after
any one of them moves up or down.

| file | mechanism |
|---|---|
| `ids.kara` ★ | each id's count in a `Map[i64, i64]`, every new (count, id) pushed on a `PriorityQueue.max_first()`; a top whose count is no longer its id's is stale and popped before the answer is read. O(n log n) |
| `ids_sorted.kara` | a count of counts: how many ids hold each count in a `SortedMap`, each step moving its id from the old count to the new and dropping a count no id holds, the answer its `last()` key. O(n log n) |
| `ids_scan.kara` | the counts in a `Vec` indexed by id, and after each step the largest by `iter().max()` over every id. O(n * ids) |
| `ids_tree.kara` | a segment tree of maxima over the ids: a step sets its leaf and walks up, each parent the larger of its children, the answer the root. O(n log ids) |
| `ids_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<i32, i64>` of counts and a `BinaryHeap<(i64, i32)>` popped while its top is stale, read by `heap.peek().map_or(0, \|&(c, _)\| c)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The ★ arm's `Map` is only looked up, never walked, so its hash order
never shows.

Every arm prints the same 3 lines: LeetCode's two examples; 20000 steps
over 1000 ids and 100000 over 10, each by its last answer and a digest
of all of them; then 2000 random runs of 1 to 50 steps over 1 to 8 ids,
the last answers summed and a checksum of the digests. A step gives a
fresh id up to 20 (100000 and 1000 in the long runs) and a held one
either that or a loss of up to all its copies. `ids.py` mirrors the ★
arm with `heapq`, and its output is byte-identical.

```
[3, 3, 2, 2] [2, 0, 1]
270959 214786590 9748 821146578
2000 random runs: last answers sum 64756, checksum 40840264
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: after each step, every id's count summed afresh over
the steps so far, and the largest taken, 0 when the collection is
empty. It draws 2000 random runs of 1 to 12 steps over 1 to 5 ids, with
gains up to 10 and losses up to all of an id's copies, all before any
arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every id moved up by 7: the same answers |
| P3 | every gain and loss doubled: every answer doubled |
| P4 | the first half of the steps alone: the first half of the answers |
| P5 | a step giving a new id one more than the last answer: that answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 runs, last answers sum 21016: checksum
842982371, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same runs, a dict of counts
built afresh after every step, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a step's count not added to its id's | P1 1573, P6 1573 |
| M2 | ★: the walk stopping at the first stale top | P1 2000, P5 2000, P6 2000 |
| M3 | sorted: the old count never given up | P1 1171, P6 1171 |
| M4 | sorted: the smallest count read, not the largest | P1 1375, P5 1946, P6 1375 |
| M5 | scan: a step setting its id's count, not adding to it | P1 1531, P6 1531 |
| M6 | scan: the smallest count read | P1 2000, P5 2000, P6 2000 |
| M7 | tree: each parent taking its left child | P1 2000, P5 2000, P6 2000 |
| M8 | tree: the walk stopping below the root | P1 1125, P2 1125, P4 180, P5 260, P6 1125 |
| M9 | solution: a step setting its id's count | P1 1573, P6 1573 |
| M10 | solution: the top's id read, not its count | P1 1989, P2 2000, P3 2000, P5 2000, P6 1989 |

## Benchmarks

The bench builds 10 runs of 200000 steps over 50000 ids, gains up to
100000, all first, then answers each by the ★ arm in all five
languages, every answer folded into the checksum: `Map` and
`PriorityQueue.max_first()` in Kāra, `HashMap` and `BinaryHeap` in
Rust, a Go map with `container/heap`, a dict with `heapq` in Python,
and in C a hand-written binary heap with the counts in an array indexed
by id, as C has no hash map. Every implementation prints `10 runs of
200000 steps over 50000 ids: checksum 804210109`.

BENCHTAB

## Verification

All five arms print the same output as `ids.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of our own checked clean as written.

LeetCode's Rust template took 41 `karac fix` edits in one run, the glue
included: the `use std::collections::{BinaryHeap, HashMap}` line gave
way to `struct Solution {}`; `HashMap<i32, i64>` became `Map[i32, i64]`
and `BinaryHeap::new()` became `PriorityQueue.max_first()`, keeping
Rust's largest-first order; `Vec::with_capacity` took `.`; the `&x` and
`&f` loop patterns lost their `&`, and so did the closure's `|&(c, _)|`;
`while let Some(&(c, id)) = heap.peek()` became `while let Some((c, id))
= heap.peek().cloned()`; `cnt[&id]` became `cnt[id]`; `f as i64` lost
its cast; and in the glue `&Vec<i64>` became `ref Vec[i64]` and
`Solution::` became `Solution.`.
