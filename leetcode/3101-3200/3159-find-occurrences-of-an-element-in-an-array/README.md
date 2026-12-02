# 3159. Find Occurrences of an Element in an Array

You are given an integer array `nums`, an integer array `queries`, and
an integer `x`. For each `queries[i]`, you need to find the index of
the `queries[i]`-th occurrence of `x` in the `nums` array. If there are
fewer than `queries[i]` occurrences of `x`, the answer should be -1 for
that query. Return an integer array `answer` containing the answers to
all queries.

```
nums = [1, 3, 1, 7], queries = [1, 3, 2, 4], x = 1  ->  [0, -1, 2, -1]
nums = [1, 2, 3],    queries = [10],         x = 5  ->  [-1]
```

**Constraints:** `1 <= nums.length, queries.length <= 10^5`,
`1 <= queries[i] <= 10^5`, `1 <= nums[i], x <= 10^4`.

## Approaches

The copies of `x` sit in the array in order, so the q-th occurrence is
the q-th of them; a query only has to reach it without walking the
whole array again.

| file | mechanism |
|---|---|
| `occurrences.kara` ★ | the indices that hold `x` listed once, in order, and the q-th occurrence read as entry `q - 1`, or -1 when the list is shorter. O(n + q) |
| `occurrences_prefix.kara` | a prefix count of the copies of `x`, never falling, and each query's occurrence found by bisection as the first prefix to reach `q`, less one. O(n + q log n) |
| `occurrences_offline.kara` | the queries sorted by the occurrence they ask for (`sort_by_key` over their indices), so one walk along the array answers each as its count is reached, written back by the query's place. O(n + q log q) |
| `occurrences_blocks.kara` | the array cut into blocks of 256 with the copies of `x` in each counted; a query skips whole blocks while their counts fall short, then walks the one that holds its occurrence, returning from inside the closure's `loop`. O(n + q (n / 256 + 256)) |
| `occurrences_solution.kara` | a Rust solution as LeetCode's Rust users write it: the indices of `x` gathered by an `enumerate`, `filter`, `map` chain into a `Vec<usize>`, and each query a bounds test against its length; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three
arrays of 100000 values, the constraints' most, of 1 to 2, 1 to 100 and
1 to 10^4, each with 100000 queries for `x = 1` of up to 10^5 (the
most), up to a little past the copies of `x`, and up to 100, the
occurrences found counted and every answer folded into a checksum; then
3000 random arrays of 1 to 12 values of 1 to 3 with 1 to 8 queries of 1
to 10 and `x` of 1 to 4, folded likewise. `occurrences.py` mirrors the
★ arm, and its output is byte-identical.

```
[0, -1, 2, -1] [-1]
50091 (957518596) 92905 (616436944) 14020 (974677714)
3000 random arrays: 2232 found, checksum 675176775
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query `q` the array is walked from the start,
the copies of `x` counted, and the index where the count reaches `q` is
the answer, -1 when the walk ends first. It draws 2000 random arrays of
1 to 12 values of 1 to 3 with 1 to 8 queries of 1 to 10 and `x` of 1 to
4, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every value and `x` raised by 7: the same answers |
| P3 | a value other than `x` put in front: every found index one later |
| P4 | the array written twice and each query asked `c` later, `c` the copies of `x`: every found index `n` later |
| P5 | a found index holds `x`, and -1 exactly when `q` is more than the copies of `x` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 1428 found: checksum 965908694,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same arrays, the indices of `x` listed and each
query looked up, gives the same count and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last occurrence on the list never read | P1 446, P5 446, P6 446 |
| M2 | ★: the positions listed counted from 1 | P1 764, P5 652, P6 764 |
| M3 | prefix: the bisection after the count passes q | P1 667, P5 274, P6 667 |
| M4 | prefix: a query for the last copy taken as past the end | P1 446, P5 446, P6 446 |
| M5 | offline: the index after the occurrence written | P1 764, P5 652, P6 764 |
| M6 | offline: the queries taken in the order asked | P1 525, P5 525, P6 525 |
| M7 | blocks: a query past the last block answered -2 | P1 1917, P3 1917, P4 1917, P5 1917, P6 1917 |
| M8 | blocks: the index after the occurrence returned | P1 764, P5 652, P6 764 |
| M9 | solution: a query for the last copy taken as past the end | P1 446, P5 446, P6 446 |
| M10 | solution: the indices that do not hold x listed | P1 1554, P3 1671, P4 1569, P5 1554, P6 1554 |

## Benchmarks

The bench runs the ★ arm on four arrays of 100000 values, the
constraints' most, of 1 to 2, 10, 100 and 10^4, each with 100000
queries for `x = 1` reaching a little past its copies, all drawn before
any is answered, each answered 60 rounds over, in all five languages.
Every implementation prints `4 arrays of 100000 values with 100000
queries, 60 rounds: 14263560 found, checksum 241806200`.

BENCHTAB

## Verification

All five arms print the same output as `occurrences.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 23 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]` and the
`Vec<usize>` of indices became `Vec[i64]`; the patterns `|&(_, &v)|` and
`|&q|` became `|(_, v)|` and `|q|`; `(q as usize) > ids.len()` became
`q > ids.len()` and `ids[(q - 1) as usize]` became `ids[q - 1]`; and in
the glue the closure `|v: ref Vec[i64]| -> Vec<i32> { ... }` became
`let to32: Fn(ref Vec[i64]) -> Vec[i32] = |v: ref Vec[i64]| { ... }`,
each `|&a|` became `|a|`, and `Solution::` became `Solution.`. The `as
i32` on each index and on `x`, and the casts in the glue, were kept as
written.
