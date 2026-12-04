# 3301. Maximize the Total Height of Unique Towers

You are given an array `maximumHeight`, where `maximumHeight[i]` is the
most the `i`th tower may be. Give every tower a positive integer
height no greater than its limit, with no two towers the same height.
Return the largest possible total of the heights, or `-1` if no such
assignment exists.

```
maximumHeight = [2,3,4,3]  ->  10
maximumHeight = [15,10]    ->  25
maximumHeight = [2,2,1]    ->  -1
```

**Constraints:** `1 <= maximumHeight.length <= 10^5`,
`1 <= maximumHeight[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `towers.kara` ★ | the limits sorted and reversed, each tower taking `min(cap - 1, h)` below the one before it from `i64.MAX`, and `-1` once that reaches 0. O(n log n) |
| `towers_rising.kara` | the limits sorted rising and walked from the end with `while i >= 0`, the next free height carried down as `next`. O(n log n) |
| `towers_heap.kara` | the limits pushed negated into a `PriorityQueue`, which pops the smallest, so the tallest limit comes out first. O(n log n) |
| `towers_groups.kara` | a `SortedMap` from a limit to how many towers have it, walked with `.iter().rev()`; a group of `c` towers takes the `c` heights below `min(limit, ceiling - 1) + 1` at once, an arithmetic series. O(n log n) |
| `towers_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable_by(\|a, b\| b.cmp(a))`, then `h.min(prev - 1)` from `i32::MAX`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (one tower, and two at the largest limit), on one line; then
100000 towers, the constraints' most, with limits up to 10^9, all at
10^9, and up to 100000, where so many repeat that no assignment
exists; then 2000 random arrays of 1 to 8 limits from 1 to 8, folded
into a sum and a checksum. `towers.py` mirrors the ★ arm, and its
output is byte-identical.

```
[10, 25, -1, 1, 1999999999]
[46838296864106, 99995000050000, -1]
2000 random arrays: best sum 25683, checksum 133058070
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to give each tower a height from 1 to its
limit with no two the same, searched by recursion with a table of the
heights in use, and the largest total, or `-1` when there is none. It
draws 2000 random arrays of 1 to 5 limits from 1 to 7, and one more
limit for each, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `-1`, or from `1 + 2 + ... + n` to the sum of the limits |
| P3 | the limits reversed: the same answer |
| P4 | one more tower appended: `-1`, or more than before |
| P5 | every limit one higher: a total that existed grows |
| P6 | each arm agrees with at least three of the other four |

It prints `DIFFOUT` under every lane in Verification. A Python reading
of the same arrays, by `itertools.product` over every height and a
check that the heights are distinct, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the heights left rising, not reversed | P1 1305, P4 127, P6 1305 |
| M2 | ★: a tower at height 0 allowed | P1 168, P2 109, P4 160, P6 168 |
| M3 | rising: the next tower allowed the same height | P1 774, P2 86, P6 774 |
| M4 | rising: the first ceiling the lowest limit, not the highest | P1 1305, P4 127, P6 1305 |
| M5 | heap: the limits pushed unnegated, the lowest popped first | P1 1805, P6 1805 |
| M6 | heap: a tower at height 0 allowed | P1 168, P2 109, P4 160, P6 168 |
| M7 | groups: a group of c towers given c + 1 heights | P1 1805, P6 1805 |
| M8 | groups: the next group's ceiling the top of this one | P1 218, P2 42, P6 218 |
| M9 | solution: each tower allowed the height before it | P1 774, P2 86, P6 774 |
| M10 | solution: each limit added, not the height given | P1 579, P6 579 |

## Benchmarks

The bench runs the ★ arm on 60 arrays of 100000 limits, the
constraints' most, from 1 to 10^9, all drawn before any is answered, in
all five languages. Every implementation prints `60 arrays of 100000
towers: best sum 2809650628564357, checksum 893591679`.

BENCHTAB

## Verification

All five arms print the same output as `towers.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The groups arm waited on the compiler. `min(limit, ceiling - 1)`, with
`limit` the `ref i64` a `SortedMap`'s `.iter().rev()` gives, passed
`karac check` and then stopped `karac run` and `karac build` alike with
"invalid MIR: assigning i64 to _35 of type ref i64". The free `min`
takes `own T`, and the borrowed first argument had solved `T` as `ref
i64`. Over a `Vec[i64]`'s `.iter()` the same order, `min(x, 4)`, was
refused E0200 with no fix, while `min(4, x)` passed. That was filed as
kara B-2026-12-04-44 and fixed at `FIXSHA`: a borrowed `Copy` value
now solves a bare type parameter as the value, as `Vec.filled(2, k)`
takes its element. The arm keeps the line as first written.

The other three arms of my own checked clean as written: `min(cap - 1,
h)` with `h` a `ref i64` second, a `while i >= 0` walk down a sorted
`Vec`, and `while let Some(top) = queue.pop()` over a `PriorityQueue`
of negated limits.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 13 fixes; a second run found nothing left. `struct Solution {}`
was added; `mut maximum_height: Vec<i32>` became `maximum_height: own
Vec[i32]` with `let mut maximum_height = maximum_height;` at the top;
`sort_unstable_by` became `sort_by`; `i32::MAX` became `i32.MAX`; `cur
as i64` lost its cast; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&v|` lost its `&` and `Solution::` became `Solution.`.
`h.min(prev - 1)` on an `i32` and `for h in maximum_height` over the
owned vector passed as written.
