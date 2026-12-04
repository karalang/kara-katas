# 3375. Minimum Operations to Make Array Values Equal to K

You are given an integer array `nums` and an integer `k`. An integer
`h` is valid if every value in `nums` greater than `h` is the same. One
operation picks a valid `h` and sets every value greater than `h` to
`h`. Return the least number of operations that makes every value equal
to `k`, or -1 if it cannot be done.

```
nums = [5,2,5,4,5], k = 2  ->  2
nums = [2,1,2],     k = 2  ->  -1
nums = [9,7,5,3],   k = 1  ->  4
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`, `1
<= k <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `ops.kara` ★ | an operation only brings values down, so a value below `k` means it cannot be done; otherwise each operation can take the largest value down to the next one, and every distinct value above `k` needs exactly one, so the answer is how many there are, counted in a `Set` collected from a filter. O(n) |
| `ops_sorted.kara` | the values sorted and their repeats removed with `dedup`; a `match` on `values.first()` with a guarded arm for one below `k`, and otherwise the count of what is above it. O(n log n) |
| `ops_tally.kara` | the values, 1 to 100, marked in an `Array[bool, 101]`; a mark in `1..k` means it cannot be done, and the answer is the marks in `k + 1..101`. O(n + 100) |
| `ops_simulate.kara` | the operations carried out: while the largest value is above `k`, the next value down (or `k`, if none is between) taken as `h`, every value above it set to it through `iter_mut`, and one more operation counted. O(n^2) |
| `ops_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.iter().any(\|&x\| x < k)`, then a `HashSet<i32>` of the values above `k` and its `len() as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one value equal to `k`, every value `k`, and one value above `k`
twice), on one line; then 100 values, the constraints' most (100 down to
1 with `k` of 1, every value 100 with `k` of 100, and 1 to 100 with `k`
of 50), on one line; then 2000 random arrays of 1 to 100 values from `k`
up to `k` plus a top of 0 to 30, `k` from 1 to 70, one array in three
with one value set to 1 to `k`, folded into a sum and a checksum.
`ops.py` mirrors the ★ arm, and its output is byte-identical.

```
[2, -1, 4, 0, 0, 1]
[99, 0, -1]
2000 random arrays: sum 16092, checksum 102705086
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a breadth-first search over the arrays the operations
can make, from the one given, each step trying every `h` from 0 up to
the largest value, kept when the values above `h` are all the same and
setting them to `h`, the arrays already reached kept in a
`Set[Vec[i64]]`; the answer the first step at which every value is `k`,
or -1 when the search runs out. It draws 2000 random arrays of 1 to 6
values from 1 to 9, `k` from 1 to 6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1 exactly when some value is below `k`; otherwise from 0 to `n` |
| P3 | the array reversed: the same answer |
| P4 | every value and `k` each 5 more: the same answer |
| P5 | a copy of the first value added: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 925: checksum 90566059, 60000 checks over 5
arms: 0 failures` under every lane in Verification. A Python reading of
the same arrays, the same search, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a value equal to k taken as one that cannot be reached | P1 329, P2 329, P6 329 |
| M2 | ★: the values equal to k counted too | P1 329, P6 329 |
| M3 | sorted: the largest value checked against k, not the smallest | P1 929, P2 929, P6 929 |
| M4 | sorted: the repeats kept | P1 315, P5 791, P6 315 |
| M5 | tally: a value just below k missed | P1 284, P2 284, P6 284 |
| M6 | tally: k itself counted as needing an operation | P1 329, P6 329 |
| M7 | simulate: every value above k brought straight to k | P1 597, P6 597 |
| M8 | simulate: the operation count not started at 0 | P1 924, P2 382, P6 924 |
| M9 | solution: the check for a value below k left out | P1 1076, P2 1076, P6 1076 |
| M10 | solution: the set built from every value, not those above k | P1 329, P6 329 |

## Benchmarks

The bench runs the ★ arm on 100 values from 51 to 100, the
constraints' most, drawn once; then `10^6` rounds, the r-th setting one
value anew and answering with `k = 1 + r % 50`, or 50 more than that
half the time, when most rounds answer -1, in all five languages. Every
implementation prints `1000000 rounds over 100 values: sum 21694431,
checksum 123984692`. Kāra, Rust and Go collect the values above `k`
into a hash set of their own, made each call, as the ★ arm does; C into
a hash set of its own, open addressing, grown at half full, made and
freed each call.

BENCHTAB

## Verification

All five arms print the same output as `ops.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `let above: Set[i64] =
nums.iter().filter(|x| x > k).collect();` returned by its `len()`,
`values.dedup()` after `sort()`, a `match values.first()` with the arm
`Some(low) if low < k => -1`, an `Array[bool, 101]` from `[false;
101]`, and `(1..k).any(|v| seen[v])`. The simulating arm, written
`let high = values.iter().max().unwrap();` and `let h =
values.iter().filter(|x| x < high).max().unwrap_or(k);` before a loop
over `values.iter_mut()`, drew E0516: the maximum is a reference into
`values`, held while the loop writes it, as in Rust. One `karac fix`
run reported 2 fixes, writing `*` before both: the error names `h`'s
borrow as taken at `high`'s `iter()`, so the first edit lands on `high`,
which does not need it (the arm checks clean without it), and the
second on `h`. Both are kept as `karac fix` wrote them; that is noted
for review.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 16 fixes; a second run found nothing left. `use
std::collections::HashSet;` became `struct Solution {}`; `nums:
Vec<i32>` became `nums: own Vec[i32]`, the method consuming it with
`into_iter()`; `HashSet<i32>` became `Set[i32]`; both `|&x|` lost their
`&`; and in the glue `&Vec<i64>` became `ref`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`s.len() as i32` and `k as i32` passed as written.
