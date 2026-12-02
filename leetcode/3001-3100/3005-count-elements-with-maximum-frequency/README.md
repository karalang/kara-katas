# 3005. Count Elements With Maximum Frequency

You are given an array `nums` consisting of **positive** integers.

Return *the **total frequencies** of elements in* `nums` *such that
those elements all have the **maximum** frequency*.

The **frequency** of an element is the number of occurrences of that
element in the array.

```
nums = [1, 2, 2, 3, 1, 4]  ->  4
nums = [1, 2, 3, 4, 5]     ->  5
```

**Constraints:** `1 <= nums.length <= 100`; `1 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `frequency.kara` ★ | each value's count in a table of 101, values running 1 to 100, then the highest count, and every count that reaches it added up. O(n + 100) |
| `frequency_running.kara` | one pass: as each value's count rises, a count above the best so far starts the total afresh at that count, and a count equal to it adds itself, since that value now has the most too. O(n) |
| `frequency_sorted.kara` | the values sorted, so equal values stand in runs; each run's length against the longest so far, the total restarted by a longer run and grown by an equal one. O(n log n) |
| `frequency_map.kara` | the counts in a `Map` from value to count, the highest found among its values, and the values that reach it counted, each worth the highest count. O(n) |
| `frequency_solution.kara` | a Rust solution as LeetCode's Rust users write it: the counts in a `HashMap`, the largest of its values, and the values that reach it summed, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100 copies
of one value and 1 to 100 once each, LeetCode's longest; then the
counts' sum and a checksum over 20000 random arrays of 1 to 100 values
up to 1, 3, 10 or 100. `frequency.py` mirrors the ★ arm and its output
is byte-identical.

```
4 5
100 100
20000 random arrays: 450867 counted, checksum 426557097
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each element's frequency as the elements equal to it,
counted by passing over the array, the maximum of those, and the
elements whose frequency is the maximum counted one by one. It draws
2000 random arrays of 1 to 10 values up to 1, 2, 4 or 100, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | every value v made 101 - v: the same count |
| P4 | the array followed by itself: twice the count |
| P5 | the count is a multiple of the highest frequency, at least it and at most the array's length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 9107 counted: checksum 829409458,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same arrays gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: counts below the highest summed instead | P1 1926, P5 1866, P6 1926 |
| M2 | ★: the table one short, value 100 left out | P1 18, P3 1015, P5 1, P6 18 |
| M3 | running: a tying count not added | P1 624, P6 624 |
| M4 | running: a higher count adding to the total, not restarting it | P1 1349, P2 641, P4 1999, P5 1315, P6 1349 |
| M5 | sorted: the last run never compared | P1 651, P4 651, P5 201, P6 651 |
| M6 | sorted: a longer run kept without restarting the total | P1 430, P3 698, P5 380, P6 430 |
| M7 | map: the values that reach the top counted, not weighed | P1 1349, P4 2000, P5 1272, P6 1349 |
| M8 | map: the lowest count taken as the top | P1 732, P5 687, P6 732 |
| M9 | solution: every value's count summed | P1 762, P5 628, P6 762 |
| M10 | solution: each value counted once | P1 1180, P4 2000, P5 1092, P6 1180 |

## Benchmarks

The bench draws 100000 arrays of 100 values, LeetCode's longest, up to
3, 10 or 100, all first, then answers each 5 times by the ★ arm in all
five languages, every count folded into the checksum. Every
implementation prints `100000 arrays of 100 values, 5 rounds: checksum
487818518`.

BENCHTAB

## Verification

All five arms print the same output as `frequency.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written:
`count.iter().max().unwrap()` compared against each `c` in
`filter(|c| c == top)` and summed, `*counts.entry(x).or_insert(0) += 1`
on a `Map[i64, i64]`, and `counts.values().filter(..).count()`
multiplied by the top count. The differential's `twice.extend(nums.iter().cloned())`
checked clean too.

LeetCode's Rust template took 19 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashMap` went and
`HashMap<i32, i32>` with `HashMap::new()` became `Map[i32, i32]` with
`Map.new()`; `struct Solution {}` came for the `impl`; `Vec<..>` became
`Vec[..]`; the `&Vec<i64>` parameter became `ref Vec[i64]`; `for &x`,
`|&x|` and the `|&&v|` filter lost their `&`s; `Solution::` took `.`,
and the final `as i64` went. The `*cnt.values().max().unwrap()` and the
`i32` `sum()` passed as written.
