# 3194. Minimum Average of Smallest and Largest Elements

You have an array of floating point numbers `averages` which is
initially empty. You are given an array `nums` of `n` integers where
`n` is even. You repeat the following procedure `n / 2` times: remove
the smallest element, `minElement`, and the largest element,
`maxElement`, from `nums`, and add `(minElement + maxElement) / 2` to
`averages`. Return the minimum element in `averages`.

```
nums = [7, 8, 3, 4, 15, 13, 4, 1]  ->  5.5
nums = [1, 9, 8, 3, 10, 5]  ->  5.5
nums = [1, 2, 3, 7, 8, 9]  ->  5.0
```

**Constraints:** `2 <= n == nums.length <= 50`, `n` is even, `1 <=
nums[i] <= 50`.

## Approaches

Each round takes the smallest and the largest left, so in sorted order
round `i` pairs the `i`-th value with the `i`-th from the end, and the
answer is the least of those pairs' averages. The arms differ in how
they find the pairs.

| file | mechanism |
|---|---|
| `average.kara` ★ | a sorted copy, the `i`-th value paired with the `i`-th from the end, the least average kept as an `f64`. O(n log n) |
| `average_sums.kara` | the same pairs compared by their integer sums with `min`, and only the least sum halved. O(n log n) |
| `average_queues.kara` | the rounds as written, with one `PriorityQueue` popping the smallest and one, `max_first`, popping the largest. O(n log n) |
| `average_counts.kara` | a counting sort over 1 to 50, two cursors walking the counts in from either end, one value from each a round. O(n + 50) |
| `average_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` sorted in place and `ans.min(..)` from `f64::MAX`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples and two
more (two equal values, and the constraints' two ends, 1 and 50); then
3000 random arrays of 2 to 50 values (an even count) of 1 to 50, the
constraints' range, folded into a checksum, twice each average being
whole. `average.py` mirrors the ★ arm, and its output is byte-identical.

```
[5.5, 5.5, 5.0, 50.0, 25.5]
3000 random arrays: average sum 68702.5, checksum 635537520
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: rounds on a working copy, each finding the smallest and
the largest left by a scan, removing both with `remove` and recording
their average, until the copy is empty; the least recorded wins. It
draws 2000 random arrays of 2 to 12 values (an even count), alternately
of 1 to 25 and of 1 to 50, all before any arm answers. Every property
stays inside the constraints' 1 to 50, which the counts arm relies on.

| | property |
|---|---|
| P1 | the average is the literal reading's |
| P2 | the array reversed: the same average |
| P3 | every value raised until the largest is 50: the average raised as much |
| P4 | every value doubled, when none is over 25: the average doubled |
| P5 | at least the smallest value, at most the first round's average |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, average sum 34972.0: checksum
314121899, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the innermost pair never formed | P1 834, P5 327, P6 834 |
| M2 | ★: each value paired one in from its partner | P1 1913, P6 1913 |
| M3 | sums: the largest sum taken | P1 1653, P5 1079, P6 1653 |
| M4 | sums: the sum halved in whole numbers | P1 1018, P4 524, P6 1018 |
| M5 | queues: both values taken from the small end | P1 1672, P6 1672 |
| M6 | queues: only the first round played | P1 1025, P6 1025 |
| M7 | counts: the smallest value never used up | P1 1615, P6 1615 |
| M8 | counts: the least sum capped at 40 | P1 719, P3 1802, P4 754, P5 101, P6 719 |
| M9 | solution: the largest average kept | P1 2000, P4 1058, P5 2000, P6 2000 |
| M10 | solution: the array never sorted | P1 1461, P6 1461 |

## Benchmarks

The bench runs the ★ arm on 2000 arrays of 50 values of 1 to 50, the
constraints' largest, all drawn before any is answered, each answered
500 rounds over on a fresh sorted copy, in all five languages. Every
implementation prints `2000 arrays of 50 values, 500 rounds: average
sum 23262500.0, checksum 884762231`.

BENCHTAB

## Verification

All five arms print the same output as `average.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm checked clean as written. The differential's first draft
raised every value by 10 and doubled every value, which takes them past
the constraints' 50; the counts arm, sized for 1 to 50, stopped with an
index out of bounds there, as it should, and the two properties were
redrawn to stay inside the constraints.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 12 fixes; a second run found nothing left. `struct
Solution {}` was added; the `mut nums: Vec<i32>` parameter became `nums:
own Vec[i32]` with a `let mut nums = nums;` rebinding; each `Vec<..>`
became `Vec[..]`; `f64::MAX` became `f64.MAX`; and in the glue `|&x|`
lost its `&` and `Solution::` became `Solution.`. The `x as i32` cast
and the `as f64` on the `i32` sum were kept as written. The rebinding is
the shape of kara `B-2026-12-02-262` (an `-O2` build miscompile in kata
3132); here the `karac build` binary prints the right output.
