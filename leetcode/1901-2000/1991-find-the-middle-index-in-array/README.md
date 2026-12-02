# 1991. Find the Middle Index in Array

Given a 0-indexed integer array `nums`, find the leftmost `middleIndex`
(i.e., the smallest amongst all the possible ones). A `middleIndex` is
an index where `nums[0] + nums[1] + ... + nums[middleIndex-1] ==
nums[middleIndex+1] + nums[middleIndex+2] + ... + nums[nums.length-1]`.
If `middleIndex == 0`, the left side sum is considered to be 0.
Similarly, if `middleIndex == nums.length - 1`, the right side sum is
considered to be 0. Return the leftmost `middleIndex` that satisfies the
condition, or -1 if there is no such index.

```
nums = [2,3,-1,8,4]  ->  3
nums = [1,-1,4]      ->  2
nums = [2,5]         ->  -1
```

**Constraints:** `1 <= nums.length <= 100`; `-1000 <= nums[i] <= 1000`.

The arms are `fn find_middle_index(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `find_middle_index.kara` ★ | the sum to the left of each place kept as the walk goes, and the sum to its right the total less that and the place's own value; the first place where the two agree. O(n) |
| `find_middle_index_prefix.kara` | a list of prefix sums, `prefix[i]` the sum of the first `i` values; the sum left of `i` is `prefix[i]` and right of it `prefix[n] - prefix[i + 1]`. O(n) |
| `find_middle_index_slices.kara` | each place tried in turn, its two sides summed afresh from the slices `nums[0..i]` and `nums[i + 1..]`. O(n^2) |
| `find_middle_index_scan.kara` | the sums to the left of each place made by `scan`, then `position` over the places for the first whose left sum, doubled, is the total less its own value. O(n) |
| `find_middle_index_solution.kara` | a Rust solution as LeetCode's Rust users write it (`for (i, &x) in nums.iter().enumerate()`, and `left * 2 + x == total`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 2 -1`);
six edges, one value, zero and not, all zeros, where the first place
wins, a 0 after a 1 with nothing right of it, a left side that cancels
to zero, and no middle at all (`0 0 0 0 0 -1`); the constraints' most,
100 values, all zeros, all 1000 but the middle-most, which is -1000, 99
values that cancel and then the last, and random values from -1000 to
1000 (`the most: 0 -1 99 -1`); and 3000 random cases of 1 to 8 values
from -3 to 3 (`3000 random cases: 1598 with no middle, checksum
732523765`). `find_middle_index.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, each place's sides summed
afresh, agrees with it on 3000 random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, prefix and slices arms and the harness check clean
as first written. The scan arm's first version wrote its closure as
Rust's `scan` takes one, `|acc, v| { let before = *acc; *acc += v;
Some(before) }`, the state lent to be written in place; check refuses it
with E0200 and says why, as Kāra's `scan` hands the closure its state by
value and takes the next state back in `Some((next, item))`, and `karac
fix` rewrites it to `|acc, v| { let before = acc; let acc = acc + v;
Some((acc, before)) }`, 1 fix, which the arm keeps as written, on one
line. The Rust solution takes 9 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `for (i,
&x) in` to `for (i, x) in`; and in the adapter, `|&x|` to `|x|`,
`Solution::` to `Solution.`, and an `as i64` on the `i32` answer, which
widens itself, dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each place's two sides summed afresh by loops, and the
leftmost place where they agree. It runs 2000 random cases of 1 to 10
values, from -3 to 3 in every other case, so that middles are common,
and from -1000 to 1000 in the rest. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every value negated, or doubled, gives the same |
| P3 | reversed, a middle at `i` is one at `n - 1 - i`, so the reversed list's first middle is there or before it, and there is none only if there was none |
| P4 | a 0 after the last value keeps every side's sum, so the same middle, or the new last place when there was none and the total is 0 |
| P5 | a 0 before the first value is itself a middle when the total is 0, and otherwise moves the middle one place along |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 608327165,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each place's own value left in the right side | P1 716, P3 150, P6 2864 |
| M2 | ★: the left sum made only the last value | P1 283, P3 334, P4 91, P6 1132 |
| M3 | prefix: each prefix sum only its last value | P1 538, P3 429, P4 856, P5 179, P6 538 |
| M4 | prefix: the right side taken as the total less the left, the place's own value in it | P1 716, P3 150, P6 716 |
| M5 | slices: the place's own value summed into its right side | P1 716, P3 150, P6 716 |
| M6 | slices: the place's own value summed into its left side | P1 732, P3 36, P6 732 |
| M7 | scan: each left sum taken after its place's value | P1 657, P3 303, P6 657 |
| M8 | scan: each place's own value left in the right side | P1 716, P3 150, P6 716 |
| M9 | solution: each place's own value left in the right side | P1 716, P3 150, P6 716 |
| M10 | solution: the left sum built by taking each value away | P1 235, P3 115, P6 235 |

## Benchmarks

The bench draws ten arrays of 100 values from -1000 to 1000 once, the
last value of each set where it can be so that a middle falls at a
random place, and makes 10^6 calls of the ★ arm, each on an array the
checksum so far picks with one value punched to one the checksum picks
and put back after. Every implementation prints `1000000 calls: checksum
951398598`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.18 s against Rust's 0.09 s (0.15 s with overflow checks
on), C's 0.08 s and Go's 0.13 s; Python takes 11.1 s.
