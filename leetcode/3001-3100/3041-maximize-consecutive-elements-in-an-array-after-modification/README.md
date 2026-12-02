# 3041. Maximize Consecutive Elements in an Array After Modification

You are given a **0-indexed** array `nums` consisting of **positive**
integers.

Initially, you can increase the value of **any** element in the array
by **at most** `1`.

After that, you need to select **one or more** elements from the final
array such that those elements are **consecutive** when sorted in
increasing order. For example, the elements `[3, 4, 5]` are
consecutive while `[3, 4, 6]` and `[1, 1, 2, 3]` are not.

Return *the **maximum** number of elements that you can select*.

```
nums = [2, 1, 5, 1, 1]  ->  3
nums = [1, 4, 7, 10]    ->  1
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `chain.kara` ★ | the values sorted, then for each value a, the run ending at a + 1 by raising it extends the run ending at a, and the run ending at a by keeping it extends the run ending at a - 1; a + 1 is written first so that one element is not used twice. Runs kept in a `Map`. O(n log n) |
| `chain_table.kara` | the same runs in a `Vec` indexed by the value itself, two past the largest, filled by the sorted values as the ★ arm does. O(n log n + max) |
| `chain_counts.kara` | by counts: the distinct values in order from a `SortedMap` of how many there are, and two runs carried from one value to the next, the longest ending at v and the longest ending at v + 1 with a v raised; a raised v may extend a run ending in a kept v only when there are two of them. O(n log n) |
| `chain_search.kara` | the runs found by binary search: every value a run can reach listed once with `flat_map`, sorted and `dedup`ed, the runs in a `Vec` beside them, each sorted value finding its places with `binary_search`. O(n log n) |
| `chain_solution.kara` | a Rust solution as LeetCode's Rust users write it: `use std::collections::HashMap`, `sort_unstable`, and `*dp.get(&x).unwrap_or(&0) + 1` for the runs, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100000
values, LeetCode's most, every other value from 1 to 99999 twice over,
and 100000 times 1000000, LeetCode's largest; then the elements
selected and a checksum over 20000 random arrays of 1 to 5, 50 or 500
values from 1 to 3, 20 or 1000000. `chain.py` mirrors the ★ arm and
its output is byte-identical.

```
3 1
100000 2
20000 random arrays: 106788 selected, checksum 202175723
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of raising each element by 0 or 1 tried, as
the bits of a mask, and for each the longest stretch of consecutive
values in the `Set` of final values found by walking up from every
value present; the longest of all kept. It draws 2000 random arrays of
1 to 9 values from 1 to 3, 6 or 12, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every value plus 10: the same answer |
| P3 | the array reversed: the same answer |
| P4 | a value 5 above the largest added: the same answer |
| P5 | 1 <= the answer <= n, and no shorter than the longest stretch of consecutive values already there |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 6862 selected: checksum
951960691, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the kept run written before the raised one | P1 1074, P5 610, P6 1074 |
| M2 | ★: a kept value extending the run two below | P1 1075, P5 37, P6 1075 |
| M3 | table: a kept value never extending a run | P1 1142, P5 84, P6 1142 |
| M4 | table: the runs ending in a raised value not counted | P1 1117, P6 1117 |
| M5 | counts: one element both kept and raised | P1 1074, P5 610, P6 1074 |
| M6 | counts: a run across a gap of one value lost | P1 801, P6 801 |
| M7 | search: a raised value counted twice | P1 2000, P5 1076, P6 2000 |
| M8 | search: a raised value written over its own place | P1 1498, P6 1498 |
| M9 | solution: a raised value two up | P1 868, P6 868 |
| M10 | solution: the runs ending in a raised value not counted | P1 1117, P6 1117 |

## Benchmarks

The bench draws 50 arrays of 100000 values from 1 to 150000, LeetCode's
longest, all first, then answers each once by the ★ arm in all five
languages, every answer folded into the checksum. The C twin keeps its
runs in an open-addressing hash table of its own, as C has no map;
Rust's is `HashMap`, Go's a `map`. Every implementation prints `50
arrays of 100000 values: checksum 475296825`.

BENCHTAB

## Verification

All five arms print the same output as `chain.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★, table and counts arms checked clean as written:
`run.get(a).cloned().unwrap_or(0)`, a `SortedMap` filled through
`entry(x).or_insert(0)`, and a `match` on an `Option` of a triple with
guards on the previous value. A first fourth arm walked the reachable
values upward greedily, filling each from a raised element left over
first; over the 20000 random arrays it selected 105174 against the
others' 106788, as a run that starts early can take an element a
later, longer run needed (`[1, 2, 4, 4]`, found against a brute force in Python: 2
against 4), and it was replaced by the binary-search arm. That arm first wrote `flat_map(|v| [v - 1, v, v + 1])`,
as Rust's `flat_map` takes anything iterable; Kāra's wants an
`Iterator`, so the check refused the array (E0200) and `karac fix`
added `.into_iter()`.

LeetCode's Rust template took 29 `karac fix` edits in one run, the
wrapper included: the `use std::collections::HashMap;` line went, as
`Map` needs no import, and `HashMap<i32, i32>` and `HashMap::new()`
became `Map[i32, i32]` and `Map.new()`; `mut nums: Vec<i32>` became
`nums: own Vec[i32]` with a `let mut nums = nums`, and `sort_unstable`
became `sort`; `for &x in &nums` became `for x in ref nums`;
`dp.get(&x).unwrap_or(&0)` became `dp.get(x).unwrap_or(0)` with the
`*` kept, and `&(x - 1)` lost its `&`; `let mut ans = 0` took an
`: i32`; `struct Solution {}` came for the `impl`; `Vec<..>` became
`Vec[..]`; the `&Vec<i64>` parameter became `ref Vec[i64]`;
`Solution::` took `.`, the `|&x|` lost its `&` and the final `as i64`
went.
