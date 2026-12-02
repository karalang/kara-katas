# 3074. Apple Redistribution into Boxes

You are given an array `apple` of size `n` and an array `capacity` of
size `m`. There are `n` packs where the `i`th pack contains `apple[i]`
apples, and `m` boxes where the `i`th box has a capacity of
`capacity[i]` apples.

Return *the **minimum** number of boxes you need to select to
redistribute these* `n` *packs of apples into boxes*. Apples from the
same pack can be distributed into different boxes.

```
apple = [1, 3, 2], capacity = [4, 3, 1, 5, 2]  ->  2
apple = [5, 5, 5], capacity = [2, 4, 2, 7]     ->  4
```

**Constraints:** `1 <= n == apple.length <= 50`; `1 <= m ==
capacity.length <= 50`; `1 <= apple[i], capacity[i] <= 50`; the input
is generated such that it is possible to redistribute the packs of
apples into boxes.

## Approaches

Since a pack may be split, only the total number of apples matters,
and the fewest boxes that hold it are the largest ones: every arm takes
boxes largest first until they hold the total.

| file | mechanism |
|---|---|
| `boxes.kara` ★ | the capacities sorted largest first by `sort_by(\|a, b\| b.cmp(a))`, taken in order until the apples fit. O(m log m) |
| `boxes_buckets.kara` | the boxes counted by capacity in `Vec.filled(largest + 1, 0)`, taken from the largest bucket down. O(n + m + largest) |
| `boxes_heap.kara` | the boxes in a `PriorityQueue.max_first()`, popped until the apples fit. O(m + k log m) for k boxes used |
| `boxes_scan.kara` | the capacities sorted and reversed, their running totals by `scan`, and the answer one past the `position` of the first total that holds every apple. O(m log m) |
| `boxes_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable_by` with a reversed compare and a count, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 50 packs of
50 apples into 50 boxes of 50, and packs of 1 to 50 into the same; then
20000 random cases of 1 to 50 packs and boxes, sizes from 1 up to 3, 10
or 50, a box of the shortfall added when the boxes cannot hold every
apple (it may hold more than 50, so the buckets arm sizes its counts by
the largest box). `boxes.py` mirrors the ★ arm with `sorted(...,
reverse=True)`, and its output is byte-identical.

```
2 4
50 26
20000 random cases: 305891 boxes, checksum 21959518
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of boxes, and the fewest whose capacities
hold every apple. It draws 2000 random cases of 1 to 6 packs and 1 to
10 boxes, sizes from 1 up to 3, 10 or 50, with a shortfall box as
above, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | every pack and box doubled: the same count |
| P3 | a box of every apple appended: one box |
| P4 | a box of 1 appended: the count or one fewer |
| P5 | the boxes given in reverse order: the same count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, box count sum 5804: checksum
234237820, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over every combination of boxes in
the same cases gives the same total and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 replaces a mutant that called
`PriorityQueue.min_first()`, which does not exist: `karac` refused it
and named `PriorityQueue.new()`, which pops the smallest first, and that
is the mutant now.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the boxes sorted smallest first | P1 1178, P3 1896, P4 1636, P6 1178 |
| M2 | ★: a box taken when the apples already fit exactly | P1 290, P3 1691, P4 646, P6 290 |
| M3 | buckets: a box taken but left in its bucket | P1 652, P6 652 |
| M4 | buckets: each box holding one apple more | P1 742, P2 471, P6 742 |
| M5 | heap: the smallest box popped first | P1 1178, P3 1896, P4 1636, P6 1178 |
| M6 | heap: the count started at 1 | P1 2000, P3 2000, P6 2000 |
| M7 | scan: the capacities left smallest first | P1 1178, P3 1896, P4 1636, P6 1178 |
| M8 | scan: the running total started at 1 | P1 461, P2 461, P6 461 |
| M9 | solution: the capacities never sorted | P1 804, P3 1744, P5 722, P6 804 |
| M10 | solution: a box taken when the apples already fit exactly | P1 290, P3 1691, P4 646, P6 290 |

## Benchmarks

The bench builds 40 cases of 100000 packs of up to 1000 apples and
100000 boxes of up to 10^6, all first, then answers each eight times by
the ★ arm in all five languages, every answer folded into the checksum:
a copy of the capacities sorted largest first by `sort_by` in Kāra and
Rust, `qsort` in C, `sort.Slice` in Go and `sorted(.., reverse=True)` in
Python. Every implementation prints `40 cases of 100000 packs and
boxes, 8 rounds: checksum 80508408`.

BENCHTAB

## Verification

All five arms print the same output as `boxes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The scan arm was first written with Rust's `scan`, a closure that
updates the state through a reference, `|sum, c| { *sum += *c;
Some(*sum) }`. Kāra's `scan` takes the state by value and returns
`Some((next_state, item))`; `karac check` refused the Rust form with
E0200 and named the Kāra form in its message, which is what the arm now
uses: `|sum, c| { let sum = sum + *c; Some((sum, sum)) }`. The other
three arms of my own checked clean as written.

LeetCode's Rust template took 18 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the parameter `mut capacity:
Vec<i32>` became `capacity: own Vec[i32]` with `let mut capacity =
capacity;` at the top of the body; `sort_unstable_by` became `sort_by`;
`Vec<i32>` became `Vec[i32]`, `&Vec<i64>` became `ref Vec[i64]`,
`|&x|` became `|x|`, `Solution::` became `Solution.` and the glue's
final `as i64` was dropped.
