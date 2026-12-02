# 2971. Find Polygon With the Largest Perimeter

You are given an array of **positive** integers `nums` of length `n`.

A **polygon** is a closed plane figure that has at least `3` sides.
The **longest side** of a polygon is **smaller** than the sum of its
other sides.

Conversely, if you have `k` (`k >= 3`) **positive** real numbers `a1`,
`a2`, `a3`, ..., `ak` where `a1 <= a2 <= a3 <= ... <= ak` **and**
`a1 + a2 + a3 + ... + ak-1 > ak`, then there **always** exists a
polygon with `k` sides whose lengths are `a1`, `a2`, `a3`, ..., `ak`.

The **perimeter** of a polygon is the sum of lengths of its sides.

Return *the **largest** possible **perimeter** of a **polygon** whose
sides can be formed from* `nums`, *or* `-1` *if it is not possible to
create a polygon*.

```
nums = [5, 5, 5]                ->  15
nums = [1, 12, 1, 2, 5, 50, 3]  ->  12
nums = [5, 5, 50]               ->  -1
```

**Constraints:** `3 <= n <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `polygon.kara` ★ | sorted rising, the numbers before each one summed as the scan goes; a side closes a polygon with all the smaller ones exactly when they add up to more than it, and the last that does gives the largest perimeter. O(n log n) |
| `polygon_top.kara` | from the top: the sum of all, the numbers sorted falling by `sort_by(\|a, b\| b.cmp(a))`, and the largest dropped while it is at least the rest together. O(n log n) |
| `polygon_heap.kara` | every number in a `PriorityQueue.max_first()` with their sum, the top popped while the rest add up to no more than it. O(n log n) |
| `polygon_counts.kara` | each distinct length and its count in a `SortedMap`, walked from the shortest; of c copies of x the last closes when everything shorter and the other c - 1 copies add up to more than x. O(n log n) |
| `polygon_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` sorted in place, `for &x in nums.iter()`, and the running sum an `i64` fed by `x as i64`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
numbers, LeetCode's most, up to 10^9, and 30 powers of two, which never
close; then a total and a checksum over 20000 random cases of 3 to 60
numbers, two thirds drawn up to 10, 1000 or 10^9 and a third growing
about as fast as the sum before them, so that some never close.
`polygon.py` mirrors the ★ arm and its output is byte-identical.

```
15 12 -1
46619469106247 -1
20000 random cases: 67060180199267 in all, checksum 329058509
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of three or more of the numbers taken in
turn, kept when its longest side is shorter than the others together,
and the largest sum kept, or -1. It draws 2000 random cases of 3 to 10
numbers up to 5, 30 or 300, a third of them growing about as fast as
their sum, all before any arm answers; 237 of them have no polygon.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | every number doubled: the answer doubled, -1 staying -1 |
| P4 | a side longer than all the others together added: the same answer |
| P5 | -1, or at most the sum of all, and the sum of all exactly when the longest is shorter than the rest together |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 557141 in all: checksum
828908496, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a side equal to the rest together allowed | P1 233, P5 142, P6 233 |
| M2 | ★: the closing side left out of the perimeter | P1 1763, P5 1510, P6 1763 |
| M3 | top: the numbers sorted rising, not falling | P1 490, P4 2000, P5 490, P6 490 |
| M4 | top: a side equal to the rest together allowed | P1 204, P5 142, P6 204 |
| M5 | heap: three sides never enough | P1 169, P5 127, P6 169 |
| M6 | heap: the smallest popped first | P1 490, P4 2000, P5 490, P6 490 |
| M7 | counts: a length's other copies not counted with the rest | P1 346, P5 315, P6 346 |
| M8 | counts: each length added once, not once per copy | P1 801, P5 689, P6 801 |
| M9 | solution: a side equal to the rest together allowed | P1 233, P5 142, P6 233 |
| M10 | solution: no polygon answered 0, not -1 | P1 237, P6 237 |

## Benchmarks

The bench draws 2000 lists of 1000 numbers up to 10^9, all first, then
answers each 5 times by the ★ arm in all five languages, every
perimeter folded into the checksum. The work is the sort. Every
implementation prints `2000 lists of 1000 numbers, 5 rounds: checksum
388629569`.

BENCHTAB

## Verification

All five arms print the same output as `polygon.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`falling.sort_by(|a, b| b.cmp(a))`, `let mut sum: i64 =
falling.iter().sum();`, `heap.peek() ?? 0`, and the differential's
`longer.insert(c % (nums.len() + 1), all + 1)` putting the long side
at a different place in each case.

LeetCode's Rust template took 16 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the `mut
nums: Vec<i32>` parameter became `nums: own Vec[i32]` rebound by `let
mut nums = nums;`; `for &x in nums.iter()` lost its `&`, and the three
widening `x as i64`s went, an `i32` side adding to the `i64` sum as it
is; the `&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took
`.`, and `|&x|` lost its `&`.
