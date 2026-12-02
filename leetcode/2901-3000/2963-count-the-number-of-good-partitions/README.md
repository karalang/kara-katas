# 2963. Count the Number of Good Partitions

You are given a **0-indexed** array `nums` consisting of **positive**
integers.

A partition of an array into one or more **contiguous** subarrays is
called **good** if no two subarrays contain the same number.

Return *the **total number** of good partitions of* `nums`.

Since the answer may be large, return it **modulo** `10^9 + 7`.

```
nums = [1, 2, 3, 4]  ->  8
nums = [1, 1, 1, 1]  ->  1
nums = [1, 2, 1, 3]  ->  2
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | each number's last place in a `Map`, then one scan that stretches the current block to the furthest last place of anything in it and closes it where it gets there; k blocks give 2^(k - 1) partitions. O(n) |
| `good_intervals.kara` | each number's first and last place in a `SortedMap`, the spans sorted by their start and overlapping ones merged; every merged span is a block. O(n log n) |
| `good_open.kara` | the copies of each number still to come in a `Map`, the numbers met in a `Set`, and a count of open numbers, met with copies still ahead; a cut is allowed where none is open. O(n) |
| `good_sorted.kara` | no hashing: the (number, place) pairs sorted so each number's copies sit side by side, each span adding one at its first place and taking it away at its last, and a cut allowed where the running sum is zero. O(n log n) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: the last places in a `HashMap<i32, usize>`, a `const MOD` declared inside the method as `1_000_000_007`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, all different, then up to 10^9 with every
number written twice side by side, then all equal; then a total and a
checksum over 20000 random cases of 1 to 60 numbers up to 3, 10 or
10^9. `good.py` mirrors the ★ arm and its output is byte-identical.

```
8 1 2
303861760 509082729 1
20000 random cases: 1606537406785 partitions, checksum 345829685
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of cutting the array, one choice per gap,
taken in turn, and kept when no two of its pieces share a number. It
draws 2000 random cases of 1 to 12 numbers up to 2, 4, 8 or 100, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same count |
| P3 | every number times 3 plus 1: the same count |
| P4 | a number larger than all appended: twice the count |
| P5 | a power of two from 1 to 2^(n - 1) |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 99740 partitions: checksum
454524801, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each number's first place kept, not its last | P1 1219, P2 380, P4 1031, P6 1219 |
| M2 | ★: the block stretched only to the current place | P1 1319, P6 1319 |
| M3 | intervals: the end set by the latest span, not the furthest | P1 408, P2 125, P6 408 |
| M4 | intervals: one doubling too many | P1 2000, P5 681, P6 2000 |
| M5 | open: a cut allowed with one number open | P1 1319, P6 1319 |
| M6 | open: the cut after the last place counted | P1 2000, P5 681, P6 2000 |
| M7 | sorted: each span closed one place late | P1 1092, P4 2000, P6 1092 |
| M8 | sorted: the pairs left in place order | P1 1075, P6 1075 |
| M9 | solution: the block stretched only to the latest number's last place | P1 1075, P6 1075 |
| M10 | solution: the cut after the last place counted | P1 2000, P5 681, P6 2000 |

## Benchmarks

The bench draws 2000 arrays of 1000 numbers, each run of 10 places
drawing from 12 numbers, two of them shared with the next run, so the
blocks come and go; all first, then answers each 5 times by the ★ arm
in all five languages, every count folded into the checksum. The C
mirror keeps the last places in an open-addressing table cleared per
array. Every implementation prints `2000 arrays of 1000 numbers, 5
rounds: checksum 971009252`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`last[x] = i` inserting on a missing key, `*ahead.entry(x)
.or_insert(0) += 1`, `met.insert(x)` read as whether the number was
new, and the sorted arm's `pairs[end + 1].0` on a tuple element.

LeetCode's Rust template took 20 `karac fix` edits in one run, the
wrapper included: the `use std::collections::HashMap;` line went, and
`HashMap<i32, usize>` with `HashMap::new()` became `Map[i32, i64]` with
`Map.new()`, the `usize` value turning `i64`; `struct Solution {}` came
for the `impl`; `Vec<i32>` became `Vec[i32]`; `&&` became `and`; the
`&Vec<i64>` parameter became `ref Vec[i64]`; the widening `as i64` on
the call went; `Solution::` took `.`, and the `(i, &x)` pattern and
`|&x|` lost their `&`. The `const MOD: i64 = 1_000_000_007;` inside the
method, `last[x]` on a `&i32` key and `ans as i32` passed as written.
