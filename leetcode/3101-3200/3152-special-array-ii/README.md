# 3152. Special Array II

An array is considered special if every pair of its adjacent elements
contains two numbers with different parity. You are given an array of
integers `nums` and a 2D integer matrix `queries`, where for
`queries[i] = [from_i, to_i]` your task is to check that the subarray
`nums[from_i..to_i]` is special or not. Return an array of booleans
`answer` such that `answer[i]` is `true` if `nums[from_i..to_i]` is
special.

```
nums = [3, 4, 1, 2, 6], queries = [[0, 4]]          ->  [false]
nums = [4, 3, 1, 6],    queries = [[0, 2], [2, 3]]  ->  [false, true]
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`,
`1 <= queries.length <= 10^5`, `queries[i].length == 2`,
`0 <= queries[i][0] <= queries[i][1] <= nums.length - 1`.

## Approaches

A subarray is special when none of its adjacent pairs shares a parity;
the arms differ in how they answer that for a range after one pass.

| file | mechanism |
|---|---|
| `ranges.kara` ★ | the pairs that share a parity counted by prefix, and a query asks whether the count over its own pairs, `bad[to] - bad[from]`, is 0. O(n + q) |
| `ranges_runs.kara` | the start of the alternating run ending at each index, carried forward and reset at each same-parity pair; a query is special when its end's run starts at or before its start. O(n + q) |
| `ranges_reach.kara` | how far the alternating run from each index reaches, filled from the end (an odd sum carries the next reach); a query is special when its start reaches its end. O(n + q) |
| `ranges_search.kara` | the indices `j` whose pair `(j - 1, j)` shares a parity, in order; a query is special when the first of them past its start, found by binary search, is past its end. O(n + q log n) |
| `ranges_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![0; n]` prefix count with an `if` adding 1, then `queries.iter().map(...)` with `as usize` indices; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100000
values, the constraints' most, alternating in parity with 1 pair in
1000 broken, with 100000 random queries; then 2000 random arrays of 1 to
12 values, 1 pair in 4 broken, with 1 to 10 queries each; the special
answers counted and their indices folded into checksums. `ranges.py`
mirrors the ★ arm, and its output is byte-identical.

```
[false] [false, true]
100000 values: 1679 special, checksum 568583979
2000 random arrays: 6899 special, checksum 63462425
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each query every adjacent pair of
`nums[from..=to]` is looked at, and one of the two must be even and the
other odd. It draws 2000 random arrays of 1 to 12 values of 1 to 100,
1 pair in 4 broken, with 1 to 10 queries each, all before any arm
answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | the array reversed and every query mirrored: the same answers |
| P3 | every value raised by 1: the same answers |
| P4 | each query with its start moved one in (when it can be): special whenever the query is |
| P5 | every single index asked alone: all special |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 7191 special answers: checksum
113260792, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, every adjacent sum in
the range odd, gives the same count and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a query of two values always taken as special | P1 473, P6 473 |
| M2 | ★: the pairs of different parity counted | P1 1606, P6 1606 |
| M3 | runs: a run never reset | P1 1230, P6 1230 |
| M4 | runs: the run start required strictly before the query | P1 1502, P2 1341, P5 2000, P6 1502 |
| M5 | reach: the reach compared one short | P1 804, P2 808, P6 804 |
| M6 | reach: the run carried across even sums | P1 1606, P6 1606 |
| M7 | search: the first break at or after the start taken | P1 678, P2 933, P5 1364, P6 678 |
| M8 | search: a break at the end let through | P1 804, P2 808, P6 804 |
| M9 | solution: the prefix count never carried | P1 1008, P2 1145, P4 599, P6 1008 |
| M10 | solution: the two ends compared the other way | P1 1230, P6 1230 |

## Benchmarks

The bench runs the ★ arm on four arrays of 100000 values, the
constraints' most, alternating in parity with 1 pair in 10, 100, 1000
and 10000 broken, each with 100000 queries of up to 1000 values; all
drawn before any is answered, each answered 25 rounds over, in all five
languages. Every implementation prints `4 arrays of 100000 values with
100000 queries, 25 rounds: 4291100 special, checksum 178711839`.

BENCHTAB

## Verification

All five arms print the same output as `ranges.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 24 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>`, `Vec<Vec<i32>>` and `Vec<bool>`
became `Vec[i32]`, `Vec[Vec[i32]]` and `Vec[bool]`; `vec![0; n]` became
`Vec.filled(n, 0)`; and in the glue the `Vec<...>` types became
`Vec[...]`, each `|&x|` became `|x|`, and `Solution::` became
`Solution.`. The `as usize` indices and the `as i32` casts were kept as
written.
