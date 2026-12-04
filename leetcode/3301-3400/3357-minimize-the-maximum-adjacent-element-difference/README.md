# 3357. Minimize the Maximum Adjacent Element Difference

You are given an array `nums` of positive integers in which some values
are missing, written -1. Choose one pair of positive integers `(x, y)`
and put either `x` or `y` in each missing place. Return the least
possible value of the largest difference between neighbours.

```
nums = [1,2,-1,10,8]  ->  4   ((6, 7): [1,2,6,10,8])
nums = [-1,-1,-1]     ->  0
nums = [-1,10,-1,8]   ->  1   ((11, 9): [11,10,9,8])
```

**Constraints:** `2 <= nums.length <= 10^5`, `nums[i]` is -1 or from 1
to `10^9`.

## Approaches

| file | mechanism |
|---|---|
| `gap.kara` ★ | a binary search on the answer `d`. For a guess, the fill-in values are as close to the ends as `d` allows, `x = lo + d` and `y = hi - d` (no lower than `x`), `lo` and `hi` the least and greatest known values beside a missing one; each run of missing values needs one of them within `d` of both its ends, or, when two or more long, `x` at one end and `y` at the other with the two within `d`. O(n log M) |
| `gap_dp.kara` | the same search and the same `x` and `y`, each guess checked by a walk keeping whether the array can be filled up to here ending in `x`, and ending in `y`, the value before held in an `Option` and read with `match` arms that carry a guard. O(n log M) |
| `gap_runs.kara` | the array first cut into its runs of missing values, each a `struct Run` with the known value on either side as an `Option`, then a recursive binary search over them, the known neighbours' largest difference from `windows(2)`. O(n log M) |
| `gap_states.kara` | the binary search with each guess checked by carrying a `SortedSet` of the values the place before may hold: a known value keeps itself if any of them is within `d`, a missing one keeps `x` and `y` where any of them is. O(n log M) |
| `gap_solution.kara` | a Rust solution as LeetCode's Rust users write it: the bounds from `i32::MAX` and `0`, a `check` closure over the runs holding a second closure `ok` built from `Option::map_or`, `if let (Some(a), Some(b)) = (l, r)`, and a binary search from the largest known difference; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one missing value between 1 and 100, two missing between equal
ends, and two missing between 1 and 10), on one line; then 10^5 values,
the constraints' most (all missing; known values up to 10^9 at random
with every other one missing; and values up to 10^9 with about one in
three missing), on one line; then 2000 random arrays of 2 to 30 values
from 1 to a top of 1 to 50, about one in three missing, folded into a
sum and a checksum. `gap.py` mirrors the ★ arm, and its output is
byte-identical.

```
[4, 0, 1, 50, 0, 3]
[0, 498182224, 998100198]
2000 random arrays: sum 30767, checksum 579646908
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair `x <= y` from 1 to the largest known value,
every way of putting `x` or `y` in each missing place, chosen by the
bits of a mask, and the least largest difference between neighbours
over all of them. It draws 2000 random arrays of 2 to 6 values from 1
to a top of 1 to 8, about two in five missing, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no less than the largest difference between two known neighbours, no more than the largest known value less the least |
| P3 | the array reversed: the same answer |
| P4 | every known value raised by 10: the same answer |
| P5 | every known value doubled: twice the answer, or one less |
| P6 | each arm agrees with at least three of the other four |

P5 allows one less because the doubled array can use the odd values
between the doubled ones; halving its fill-ins, rounded up, gives the
original array a filling at most half its answer, rounded up. It prints
`2000 arrays, sum 2391: checksum 447069261, 60000 checks over 5 arms: 0
failures` under every lane in Verification. A Python reading of the same
arrays, the same pairs and fillings, gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the high fill-in value set at the high end, not d below it | P1 21, P6 21 |
| M2 | ★: a run two long let take x and y even when they are more than d apart | P1 58, P6 58 |
| M3 | dp: two known neighbours never compared | P1 818, P2 818, P6 818 |
| M4 | dp: a missing place after a missing one free of the one before | P1 58, P6 58 |
| M5 | runs: a run one long let take x and y | P1 33, P6 33 |
| M6 | runs: the search starting below the known differences | P1 554, P2 554, P6 554 |
| M7 | states: a value kept with the place before's values when one further than d | P1 999, P2 870, P5 999, P6 999 |
| M8 | states: the low fill-in value at the low end itself | P1 23, P6 23 |
| M9 | solution: the binary search starting at 0 with no regard to known differences | P1 264, P2 264, P6 264 |
| M10 | solution: a run's right end never checked against one value | P1 218, P3 5, P6 218 |

## Benchmarks

The bench runs the ★ arm on 4 arrays of 10^5 values, the constraints'
most, all drawn before any is answered: a walk that steps by up to 1000
either way from 5 * 10^8, with about one in three missing, in all five
languages. Every implementation prints `4 arrays of 100000 values: sum
1522843, checksum 979056250`. Kāra, Rust and Go gather each run's ends
in a growable vector, as the ★ arm does; C uses an array of two.

BENCHTAB

## Verification

All five arms print the same output as `gap.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `i64.MAX` and `i64.MIN`
as starting bounds, `[x, y].iter().any(|c| ends.iter().all(..))`, `let
(a, b) = (ends[0], ends[1]);`, a closure `|a: i64, b: i64| (a - b).abs()
<= d` called from `match` arms, a `match` on an `Option[i64]` with a
`None if i == 0` arm returning a tuple, `SortedSet`s swapped each step,
and `(0..n).filter(..).map(..).collect()` with `unwrap_or(1)` on the
`min`. The runs arm, written with `flat_map(|run| [run.left,
run.right].to_vec())`, drew E0200, since a `Vec` is a collection and
not an `Iterator`; `karac fix` appended `.into_iter()`. Its recursive
search, a `struct` of two `Option` fields matched in a helper, and
`windows(2).into_iter()` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 28 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `i32::MAX` became `i32.MAX`;
`let mut mx = 0;` and `let mut base = 0;` were given `: i32`; the
`check` closure lost its `-> bool`; `let (mut lo, mut hi) = (..)` became
`let mut (lo, hi) = (..)`; `&&` and `||` became `and` and `or`; and in
the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`l.map_or(true, |v| (v - c).abs() <= d)`, the closure `ok` defined
inside the `while` loop of the closure `check`, and `if let (Some(a),
Some(b)) = (l, r)` passed as written.
