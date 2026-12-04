# 3349. Adjacent Increasing Subarrays Detection I

Given an array `nums` of `n` integers and an integer `k`, return true
if there are two adjacent subarrays of length `k`, each strictly
increasing: subarrays starting at some `a` and at `a + k`.

```
nums = [2,5,7,8,9,2,3,4,3,1], k = 3  ->  true   ([7,8,9] and [2,3,4])
nums = [1,2,3,4,4,4,4,5,6,7], k = 5  ->  false
```

**Constraints:** `2 <= n <= 100`, `1 < 2 * k <= n`, `-1000 <= nums[i]
<= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `adjacent.kara` ★ | run lengths: `up[i]` counts the values of the strictly increasing run ending at `i`, and the two subarrays, the first ending at `i`, are there when `up[i]` and `up[i + k]` both reach `k`. O(n) |
| `adjacent_windows.kara` | every start tried: the `2k` values from `a` as a slice `nums[a..a + 2 * k]`, split with `split_at(k)`, each half rising when every pair of its `windows(2)` does, under `(0..).any(..)`. O(n k) |
| `adjacent_runs.kara` | by maximal runs: the lengths of the increasing runs from `chunk_by(\|a, b\| a < b)`, and true when one run holds `2k` or two neighbouring runs, over `windows(2)`, hold `k` each. O(n) |
| `adjacent_streak.kara` | one pass with two counters, the current run's length and the one before it, weighed at each break and at the end. O(n) time, O(1) space |
| `adjacent_solution.kara` | a Rust solution as LeetCode's Rust users write it: `k as usize`, the starts over `0..=n - 2 * k`, and a labelled `'outer: for` left with `continue 'outer` on the first pair that does not rise; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's two examples and four
more (two values with `k` of 1, one run exactly `2k` long, a run of `2k
- 1`, and two halves split by an equal pair), on one line; then 100
values, the constraints' most, increasing throughout and in runs of 1
to 12, each with every `k` from 1 to 50, a line of 0s and 1s each; then
2000 random arrays of 2 to 100 values, starting from -1000 to 1000 and
stepping by up to 50, down 1 time in 1 to 6, each asked for every `k`
up to `n / 2`, folded into a count and a checksum. `adjacent.py`
mirrors the ★ arm, and its output is byte-identical.

```
[true, false, true, true, false, true]
11111111111111111111111111111111111111111111111111
11111111111000000000000000000000000000000000000000
2000 random arrays: 9754 true, checksum 236773801
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every start `a` with room for both, the subarray at `a`
and the one at `a + k` each checked value by value for a strict rise,
and true when some start has both. It draws 2000 random arrays of 2 to
30 values from -20 to 20, each with a random `k` from 1 to `n / 2`, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `k` of 1: true |
| P3 | true for `k` means true for every smaller `k` |
| P4 | the array reversed with every value negated: the same answer |
| P5 | every value raised by 100: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, 726 true: checksum 896431066, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, slicing each pair of subarrays, gives the same count
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a run grown on a value no higher than the last | P1 12, P6 12 |
| M2 | ★: the second subarray ending one early | P1 131, P4 34, P6 131 |
| M3 | windows: only the first half checked | P1 218, P4 108, P6 218 |
| M4 | windows: the last start left out | P1 98, P2 60, P4 50, P6 98 |
| M5 | runs: one run asked to hold only k | P1 284, P6 284 |
| M6 | runs: neighbouring runs needing only one to reach k | P1 284, P6 284 |
| M7 | streak: the run before kept across a break | P1 98, P6 98 |
| M8 | streak: the last run never weighed | P1 145, P2 107, P4 100, P6 145 |
| M9 | solution: the first rise of each half not checked | P1 243, P4 40, P6 243 |
| M10 | solution: the second subarray read one place late | P1 131, P4 34, P6 131 |

## Benchmarks

The bench runs the ★ arm on 14000 arrays of 100 values, the
constraints' most, all drawn before any is answered, rising in steps
and falling 1 time in 1 to 6, each asked for every `k` from 1 to 50, in
all five languages. Every implementation prints `14000 arrays of 100
values, every k: 91161 true, checksum 962661976`.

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

The ★ and streak arms checked clean as written: `Vec.filled(n, 1)`, `k
- 1..n - k` as a range, and `min(previous, current) >= k`. The other
two of my own each took one kind of machine fix: `part.windows(2).all(..)`
in the windows arm, and `nums.chunk_by(..).map(..)` and
`runs.windows(2).any(..)` in the runs arm, drew E0236, since `windows`
and `chunk_by` give a `Vec`, and `karac fix` added `.into_iter()` to
each. `nums[a..a + 2 * k].split_at(k)` bound to a tuple and a closure
body that is a block under `any` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 10 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `k as usize` became `k as
i64`; `||` became `or`; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&x|` lost its `&` and `Solution::` became `Solution.`.
The labelled `'outer: for i in 0..=n - 2 * k` with `continue 'outer`
from the inner loop, and a `.collect()` given straight as an argument,
passed as written.
