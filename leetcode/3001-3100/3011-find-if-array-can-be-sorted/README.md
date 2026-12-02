# 3011. Find if Array Can Be Sorted

You are given a **0-indexed** array of **positive** integers `nums`.

In one **operation**, you can swap any two **adjacent** elements if
they have the **same** number of set bits. You are allowed to do this
operation **any** number of times (**including zero**).

Return `true` *if you can sort the array in ascending order, else
return* `false`.

```
nums = [8, 4, 2, 30, 15]  ->  true
nums = [1, 2, 3, 4, 5]    ->  true
nums = [3, 16, 8, 4, 2]   ->  false
```

**Constraints:** `1 <= nums.length <= 100`; `1 <= nums[i] <= 2^8`.

## Approaches

| file | mechanism |
|---|---|
| `sortable.kara` ★ | a swap only moves a value within its run of neighbours sharing a set-bit count, so each run can be put in any order but never left; the array sorts when every run's largest value is at most the next run's smallest. One pass keeps the run's largest and smallest and the previous run's largest. O(n) |
| `sortable_bubble.kara` | bubble sort doing only the swaps allowed: neighbours out of order are swapped when their set-bit counts agree, passes repeated until one swaps nothing, then the array checked for order with `windows(2)`. O(n^2) |
| `sortable_runs.kara` | each run of neighbours sharing a set-bit count sorted in place through `v[start..end].sort()`, since swaps put a run in any order; the array sorts when the result is in order. O(n log n) |
| `sortable_pairs.kara` | every pair out of order, i < j with nums[i] > nums[j], must pass each other, which needs every value from i to j to share one set-bit count; the array sorts when no such pair is split by a different count. O(n^3) at most, n <= 100 |
| `sortable_solution.kara` | a Rust solution as LeetCode's Rust users write it: `chunk_by` splitting the slice into runs of equal `count_ones()`, each run's `min` and `max` dereferenced out of the iterator, and the runs checked in order against the previous run's largest, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
values, LeetCode's most: every power of two falling, then 1 to 100
rising, then 100 to 1 falling; then the sortable count and a checksum
over 20000 random arrays of 1 to 100 values drawn from the powers of
two, from 1 to 3, from 1 to 8, or from 1 to 2^8 - 1 held rising but
for up to two swaps. `sortable.py` mirrors the ★ arm and its output is
byte-identical.

```
true true false
true true false
20000 random arrays: 7213 sortable, checksum 623317616
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every array reachable from nums by swapping two
neighbours with the same number of set bits, found breadth first with
a `Set[Vec[i64]]` of the arrays seen, and whether any of them is
sorted. It draws 2000 random arrays of 1 to 6 values from the powers
of two up to 8, from 1 to 3, from 1 to 8 or from 1 to 16, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every value doubled, which keeps its set bits: the same answer |
| P3 | the array sorted first: true |
| P4 | the array's largest value put at the end: the same answer |
| P5 | true when every value has one set-bit count, or the array already rises |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 1136 sortable: checksum
879690012, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a run's largest, not its smallest, held against the run before | P1 5, P6 5 |
| M2 | ★: the last run never checked | P1 404, P4 373, P6 404 |
| M3 | bubble: any neighbours out of order swapped | P1 864, P6 864 |
| M4 | bubble: the first two never swapped | P1 343, P5 312, P6 343 |
| M5 | runs: a run's last value left out of its sort | P1 360, P4 323, P5 318, P6 360 |
| M6 | runs: a run going on while the set bits grow | P1 372, P6 372 |
| M7 | pairs: the far end of a pair's stretch not checked | P1 253, P6 253 |
| M8 | pairs: only neighbours out of order checked | P1 37, P6 37 |
| M9 | solution: a run's largest held against the run before | P1 36, P6 36 |
| M10 | solution: a run's smallest kept for the next | P1 27, P6 27 |

## Benchmarks

The bench draws 100000 arrays of 100 values, LeetCode's longest, a
quarter each from the four kinds the harness uses, the last kind with
one swap, all first, then answers each twice by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `100000 arrays of 100 values, 2 rounds: checksum 535598257`.

BENCHTAB

## Verification

All five arms print the same output as `sortable.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `count_ones()`
compared on two `i64`s, `v[start..end].sort()` sorting a range in
place, `v.windows(2).into_iter().all(..)`, and
`nums[i..j + 1].iter().any(..)`. The harness's `(0..n).map(|_| match
kind { .. })`, a `match` drawing from the generator in each arm, also
passed, as did the differential's `Set[Vec[i64]]` with
`seen.contains(next)` and a `VecDeque[Vec[i64]]`.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `i32::MIN` became `i32.MIN`; the `&Vec<i64>`
parameter became `ref Vec[i64]`, the `|&x|` lost its `&`, and
`Solution::` took `.`. `nums.chunk_by(|a, b| a.count_ones() ==
b.count_ones())`, Rust 1.77's slice grouping, and `*chunk.iter().min().unwrap()`
passed as written.
