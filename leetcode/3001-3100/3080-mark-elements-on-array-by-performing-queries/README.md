# 3080. Mark Elements on Array by Performing Queries

You are given a **0-indexed** array `nums` of size `n` consisting of
positive integers.

You are also given a 2D array `queries` of size `m` where `queries[i] =
[index_i, k_i]`.

Initially all elements of the array are **unmarked**.

You need to apply `m` queries on the array in order, where on the `i`th
query you do the following:

- Mark the element at index `index_i` if it is not already marked.
- Then mark `k_i` unmarked elements in the array with the **smallest**
  values. If multiple such elements exist, mark the ones with the
  smallest indices. And if less than `k_i` unmarked elements exist,
  then mark all of them.

Return *an array answer of size* `m` *where* `answer[i]` *is the
**sum** of unmarked elements in the array after the* `i`th *query*.

```
nums = [1,2,2,1,2,3,1], queries = [[1,2],[3,3],[4,2]]  ->  [8, 3, 0]
nums = [1,4,2,3], queries = [[0,1]]                    ->  [7]
```

**Constraints:** `n == nums.length`; `m == queries.length`; `1 <= m <=
n <= 10^5`; `1 <= nums[i] <= 10^5`; `queries[i].length == 2`; `0 <=
index_i, k_i <= n - 1`.

## Approaches

Every arm keeps the unmarked total as it goes and takes the smallest
unmarked by (value, place); they differ in how that order is kept.

| file | mechanism |
|---|---|
| `unmarked.kara` ★ | the places sorted once by `sort_by_key(\|i\| (nums[i], i))`, and a cursor through that order that skips places already marked. O(n log n + m) |
| `unmarked_heap.kara` | every (value, place) in a smallest-first `PriorityQueue`, popped per query, a marked place thrown away uncounted. O(n log n + m log n) |
| `unmarked_set.kara` | the unmarked as (value, place) in a `SortedSet`: a query's own place removed, then `pop_first` k times. O((n + m) log n) |
| `unmarked_buckets.kara` | the places grouped by value in a `SortedMap[i64, VecDeque[i64]]`, taken from the front of the first bucket, marked places skipped, an emptied bucket removed |
| `unmarked_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable_by_key(\|&i\| (nums[i], i))`, a `Vec<bool>` of marks and a pointer, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; for 100000
values up to 10^5 and 100000 queries each marking 0 to 3 more, the
first, 1000th and last answers and a checksum over all of them; then
3000 random cases of 1 to 12 values from 1 up to 3, 20 or 10^5, and 1
to n queries each marking 0 to n - 1 more. `unmarked.py` mirrors the ★
arm, and its output is byte-identical.

```
[8, 3, 0] [7]
4993343978 4940658835 0, checksum 919853747
3000 random cases: answer sum 72361728, checksum 900549900
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each query marks its place, then k times scans every
place for the unmarked one of smallest value, the smaller place on a
tie, and marks it; each answer adds the unmarked values up afresh. It
draws 2000 random cases of 1 to 10 values from 1 up to 3, 20 or 10^5,
and 1 to n queries each marking 0 to n - 1 more, all before any arm
answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every value doubled: every answer doubled |
| P3 | every k made 0: each answer the total less the places named so far |
| P4 | a query [0, n] appended: the same answers, then 0 |
| P5 | every query preceded by [its place, 0]: every second answer the same |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, answer sum 41247951: checksum
138038153, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same cases, the smallest
found by `min` over (value, place) pairs, gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: ties between equal values taken from the larger place | P1 34, P6 34 |
| M2 | ★: a query's own place taken off again when already marked | P1 1307, P3 919, P4 1865, P5 2000, P6 1307 |
| M3 | heap: the largest popped first | P1 1162, P6 1162 |
| M4 | heap: a marked place counted again when popped | P1 1409, P4 2000, P6 1409 |
| M5 | set: a query's own place left in the set | P1 1468, P3 919, P4 2000, P5 2000, P6 1468 |
| M6 | set: one smallest fewer taken per query | P1 1622, P6 1622 |
| M7 | buckets: a bucket's places kept last place first | P1 34, P6 34 |
| M8 | buckets: the marking stopped at the first emptied bucket | P1 1479, P4 1447, P6 1479 |
| M9 | solution: one fewer marked per query | P1 1622, P6 1622 |
| M10 | solution: the last place in the order never reached | P1 914, P4 773, P6 914 |

## Benchmarks

The bench builds 10 cases of 100000 values up to 10^5 with 100000
queries each marking 0 to 2 more, all first, then answers each twice by
the ★ arm in all five languages, every answer folded into the
checksum: the order by `sort_by_key` in Kāra and Rust, `qsort` with a
(value, place) comparison in C, `sort.Slice` in Go and `sorted(..,
key=..)` in Python. Every implementation prints `10 cases of 100000
values and queries, 2 rounds: checksum 726723314`.

BENCHTAB

## Verification

All five arms print the same output as `unmarked.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The buckets arm first asked `buckets.first_key_value()`, Rust's name;
`karac check` refused it with E0236 and named Kāra's, `first()`, which
`karac fix` wrote. The arm reads the first bucket's front into a local
with `.front().cloned()` before it removes the bucket or pops it
through `get_mut`. The other three arms checked clean as written:
`sort_by_key` with a tuple key, a `PriorityQueue[(i64, i64)]` popped in
a `match`, and `SortedSet.remove` returning whether it held the pair.

LeetCode's Rust template took 40 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<usize>` became
`Vec[i64]` and `q[0] as usize` became `q[0] as i64`;
`sort_unstable_by_key(|&i| ..)` became `sort_by_key(|i| ..)`;
`vec![false; n]` became `Vec.filled(n, false)`; `Vec::with_capacity`
became `Vec.with_capacity`; `for q in &queries` became `for q in ref
queries`; `let (i, mut k) = ..` became `let mut (i, k) = ..`; `!` and
`&&` became `not` and `and`; `nums[i] as i64` lost its cast while
`.map(|x| x as i64)` kept it; `Vec<..>` became `Vec[..]`, `&Vec<..>`
became `ref Vec[..]`, `|&x|` became `|x|` and `Solution::` became
`Solution.`.
