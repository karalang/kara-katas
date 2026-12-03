# 3229. Minimum Operations to Make Array Equal to Target

You are given two positive integer arrays `nums` and `target`, of the
same length. In a single operation, you can select any subarray of
`nums` and increment each element within that subarray by 1 or
decrement each element within that subarray by 1. Return the
**minimum** number of operations required to make `nums` equal to the
array `target`.

```
nums = [3, 5, 1, 2], target = [4, 6, 2, 4]  ->  2
nums = [1, 3, 2],    target = [2, 1, 4]     ->  5
```

**Constraints:** `1 <= nums.length == target.length <= 10^5`,
`1 <= nums[i], target[i] <= 10^8`.

## Approaches

Everything turns on the differences `d = target - nums`: an operation
moves one stretch of `d` by 1, and the work is to bring every `d` to 0.
Where `d` keeps its sign a place rides its left neighbour's operations
and pays only what it rises above it; where the sign turns it starts
afresh.

| file | mechanism |
|---|---|
| `ops.kara` ★ | one pass with the previous difference: the same sign pays the rise in size, a new sign pays the whole size. O(n) |
| `ops_split.kara` | the differences split into what goes up and what comes down, two arrays of heights, each levelled by a shared `rises` that pays what a height rises above the one before. O(n) |
| `ops_stack.kara` | each run of one sign levelled with a stack of the heights of the operations still open: a fall closes those above it and keeps the rest, a rise opens new ones. O(n) |
| `ops_variation.kara` | in closed form: every operation starts and ends one stretch, so twice the count is the total change of `d` along the array with a 0 added at both ends. O(n) |
| `ops_solution.kara` | a Rust solution as LeetCode's Rust users write it: `x * y > 0` testing the sign of neighbouring differences, `as i64` on each; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (equal arrays, one value, differences turning sign at every place,
and a valley); 100000 values, the constraints' most, up to 10^8
(random arrays, a ramp against a flat line, differences of 10^8 turning
sign at every place, and one difference held over the whole array);
then 3000 random pairs of 1 to 20 values of 1 to 10, folded into a
checksum. `ops.py` mirrors the ★ arm, and its output is byte-identical.

```
[2, 5, 0, 99999999, 4, 16]
[2309818094793, 99999000, 9999999900000, 49999999]
3000 random pairs: operation sum 75712, checksum 545796285
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: an operation adds 1 to, or takes 1 from, every value of
one stretch of `nums`, so it moves the differences the same way, and a
breadth-first search from the all-zero differences over every array of
up to 4 differences within -6 to 6 gives the fewest operations to each;
one search per length serves every case. It draws 2000 random pairs of
1 to 4 values of 1 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | both arrays reversed: the same count |
| P3 | `nums` and `target` swapped: the same count |
| P4 | 7 added to every value of both: the same count |
| P5 | at least the largest difference and at most the sum of them, and 0 exactly when the arrays are equal |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, operation sum 6600: checksum
368369896, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same pairs, with the same
breadth-first search, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a fall into the negatives taken as the same sign | P1 704, P2 610, P3 1006, P6 704 |
| M2 | ★: a drop in size paid as well | P1 319, P2 541, P5 78, P6 319 |
| M3 | split: every height paid from 0 | P1 722, P6 722 |
| M4 | split: the heights to come down left at 0 | P1 840, P2 878, P3 1615, P5 532, P6 840 |
| M5 | stack: the open operations kept across a change of sign | P1 724, P6 724 |
| M6 | stack: a rise paid only after a fall | P1 1862, P2 512, P5 1854, P6 1862 |
| M7 | variation: the last difference's close left out | P1 1615, P2 877, P5 857, P6 1615 |
| M8 | variation: the change measured in sizes, signs dropped | P1 724, P6 724 |
| M9 | solution: a change of sign taken as the same sign | P1 1017, P6 1017 |
| M10 | solution: a change of sign paying the jump | P1 1042, P2 958, P5 834, P6 1042 |

## Benchmarks

The bench runs the ★ arm on 10 pairs of arrays of 100000 values, the
constraints' most, the values near 5 * 10^7 so the differences keep
their sign over stretches, all drawn before any is answered, each
answered 25 rounds over, in all five languages. Every implementation
prints `10 pairs of 100000 values, 25 rounds: operation sum 983651225,
checksum 733456843`.

BENCHTAB

## Verification

All five arms print the same output as `ops.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean. The stack arm was wrong as I first
wrote it, not for any compiler reason: it paid again for the operations
still open under a fall, and printed 19 for the valley where the others
print 16. Pushing the lower height after a fall without paying for it
put it right.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; and in the glue `&Vec<i64>`
became `ref Vec[i64]`, `|&x|` lost its `&` and `Solution::` became
`Solution.`. The `as i64` casts on each difference, `x * y > 0` and
`(target[0] - nums[0]).abs() as i64` passed as written.
