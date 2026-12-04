# 3350. Adjacent Increasing Subarrays Detection II

Given an array `nums` of `n` integers, return the largest `k` for which
there are two adjacent subarrays of length `k`, each strictly
increasing: subarrays starting at some `a` and at `a + k`.

```
nums = [2,5,7,8,9,2,3,4,3,1]  ->  3   ([7,8,9] and [2,3,4])
nums = [1,2,3,4,4,4,4,5,6,7]  ->  2   ([1,2] and [3,4])
```

**Constraints:** `2 <= n <= 2 * 10^5`, `-10^9 <= nums[i] <= 10^9`.

Two such subarrays lie either inside one maximal increasing run, which
must then hold `2k` values, or across the boundary of two neighbouring
runs, each holding `k`; so every run offers half its length, and every
pair of neighbouring runs the shorter of the two.

## Approaches

| file | mechanism |
|---|---|
| `adjacent.kara` ★ | one pass over the runs: `current`, the run so far, and `previous`, the run before it, each step offering `current / 2` and `min(previous, current)`. O(n) |
| `adjacent_bisect.kara` | binary search on `k`, since a pair for `k` gives a pair for every smaller `k`: the check reads a table of the run lengths ending at each index for some `i` with `k` or more ending at `i` and at `i + k`, with `any` over a range. O(n log n) |
| `adjacent_meet.kara` | two run tables that meet: the run ending at each index, filled from the left, and the run starting there, filled from the right, each boundary offering the smaller, the best by `map(..).max()`. O(n) |
| `adjacent_lengths.kara` | the run lengths first, from `chunk_by(\|a, b\| a < b)`, then two `fold`s, one for the halves and one for the neighbouring pairs. O(n) |
| `adjacent_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for w in nums.windows(2)` with a `cnt` and a `pre_cnt` over `i32`, bound by `let (mut cnt, mut pre_cnt, mut ans) = (1, 0, 0)`, and the answer by `ans.max(cnt / 2).max(pre_cnt.min(cnt))`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (two values rising, two falling, one run of 7, and runs of 3 and 5
side by side), on one line; then 2 * 10^5 values, the constraints'
most (rising throughout, falling throughout, rising and falling by
turns, and two random walks); then 2000 random walks of 2 to 300 values
from a start in -10^9 to 10^9, each step a rise of 1 to 50 or, 1 time
in 1 to 30, a fall of up to 49, folded into a sum and a checksum.
`adjacent.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 2, 1, 1, 3, 3]
[100000, 1, 2, 412, 11552]
2000 random walks: sum 41764, checksum 159441285
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every `k` from 1 to `n / 2`, and for each every start
`a` with room for both, the subarrays at `a` and at `a + k` checked
value by value for a strict rise; the answer the largest `k` that some
start passes. It draws 2000 random arrays of 2 to 30 values from -20 to
20, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 1 to `n / 2` |
| P3 | the array reversed with every value negated: the same answer |
| P4 | every value raised by 10^9 - 20: the same answer |
| P5 | the array written twice over: at least the answer, and at most `n` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 4057: checksum 892721432, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, slicing each pair of subarrays, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a run's own half never offered | P1 110, P2 46, P6 110 |
| M2 | ★: the run before kept across every break | P1 730, P6 730 |
| M3 | bisect: the second run read one place early | P1 724, P3 135, P6 724 |
| M4 | bisect: the search's top one short | P1 62, P6 62 |
| M5 | meet: a run starting at i grown on an equal pair | P1 70, P3 100, P6 70 |
| M6 | meet: the boundary offering the larger of the two | P1 1531, P2 122, P6 1531 |
| M7 | lengths: a run offering all of itself | P1 1566, P2 157, P6 1566 |
| M8 | lengths: the first pair of neighbouring runs passed over | P1 157, P2 38, P3 185, P6 157 |
| M9 | solution: the earlier run's length not reset | P1 1717, P2 47, P3 247, P6 1717 |
| M10 | solution: the pair across a boundary not weighed | P1 1255, P2 50, P6 1255 |

## Benchmarks

The bench runs the ★ arm on 48 arrays of 200000 values, the
constraints' most, all drawn before any is answered, each a walk that
falls 1 time in 2 to 2^13, in all five languages. Every implementation
prints `48 arrays of 200000 values: sum 139919, checksum 376145293`.
The answer is one pass over each array, so drawing the arrays is a
large share of every language's time.

BENCHTAB

## Verification

All five arms print the same output as `adjacent.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★, meet and lengths arms checked clean as written: `max(current /
2, min(previous, current))`, a table filled over `(0..n - 1).rev()`,
`(0..n - 1).map(..).max().unwrap()`, `chunk_by(..).into_iter()` (the
`into_iter()` written in from 3349's fix), and `fold` with a range as
its receiver. The bisect arm took one machine fix: `let (mut low, mut
high) = (1, n / 2 + 1);` drew E0001 twice, and `karac fix` made it `let
mut (low, high) = ..`; a helper whose body is one `any` over `k -
1..up.len() - k` passed.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 16 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `let (mut cnt, mut
pre_cnt, mut ans) = (1, 0, 0);` became `let mut (cnt, pre_cnt, ans) =
(1i32, 0i32, 0i32);`, the literals given the `i32` the method returns;
and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`for w in nums.windows(2)` and `ans.max(cnt / 2).max(pre_cnt.min(cnt))`
passed as written.
