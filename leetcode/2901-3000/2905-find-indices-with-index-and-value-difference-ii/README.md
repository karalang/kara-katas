# 2905. Find Indices With Index and Value Difference II

You are given a **0-indexed** integer array `nums` having length `n`,
an integer `indexDifference`, and an integer `valueDifference`.

Your task is to find **two** indices `i` and `j`, both in the range `[0,
n - 1]`, that satisfy the following conditions:

- `abs(i - j) >= indexDifference`, and
- `abs(nums[i] - nums[j]) >= valueDifference`

Return *an integer array* `answer`, *where* `answer = [i, j]` *if there
are two such indices*, *and* `answer = [-1, -1]` *otherwise*. If there
are multiple choices for the two indices, return *any of them*.

**Note:** `i` and `j` may be **equal**.

```
nums = [5, 1, 4, 1], indexDifference = 2, valueDifference = 4  ->  [0, 3]
nums = [2, 1],       indexDifference = 0, valueDifference = 0  ->  [0, 0]
nums = [1, 2, 3],    indexDifference = 2, valueDifference = 4  ->  [-1, -1]
```

**Constraints:** `1 <= n == nums.length <= 10^5`; `0 <= nums[i] <= 10^9`;
`0 <= indexDifference <= 10^5`; `0 <= valueDifference <= 10^9`.

This is #2903 with the limits raised from 100 numbers to 10^5, so the
O(n²) pair search of that kata is out and every arm here is O(n) or
O(n log n).

## Approaches

| file | mechanism |
|---|---|
| `extremes.kara` ★ | one sweep: the indices at least `indexDifference` before `j` are a prefix that only grows, so only its smallest and largest number can give the widest difference with `nums[j]`; their indices are kept as it grows. O(n) |
| `extremes_suffix.kara` | the smallest and largest number from each index to the end, with where they are, built from the back; then each `i` needs only the suffix starting `indexDifference` after it. O(n), two passes |
| `extremes_sorted.kara` | the prefix kept as a `SortedMap` from each number to an index holding it; its `first` and `last` keys are the prefix's smallest and largest. O(n log n) |
| `extremes_prefix.kara` | the prefix extremes as two arrays first, each built by `scan` carrying the index of the smallest (largest) so far; then each `j` reads the entry `indexDifference` before it. O(n), two passes |
| `extremes_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mn` and `mx` indices kept in one `usize` loop, the `i32` numbers compared directly, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The statement takes any pair that works, and the arms find different
ones: the sweeps the smallest `j`, the suffix arm the smallest `i`, the
sorted arm the first index of a repeated number. So the harness prints
what every right answer shares instead of the pair: it judges each
answer with the prefix extremes, `found` for a pair that works, `none`
for `[-1, -1]` when no pair exists, and `missed` or `wrong` otherwise,
and tallies the verdicts.

Every arm prints the same 3 lines: LeetCode's three examples; 100000
numbers, LeetCode's most, rising by 10000 from 0, with the widest
differences asked; then the tally over 3005 random cases, 3000 of 1 to
1000 numbers and 5 of 100000, below a random bound up to 10^9 with
random differences. `extremes.py` mirrors the ★ arm and its output is
byte-identical.

```
found found none
found none none none
3005 random cases: found 2867, none 138
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of indices, `i` equal to `j` too, tried for
being far enough apart in both index and value. Each arm is judged on
whether it found a pair when one exists and on the pair it gives. It
draws 3000 random cases of 1 to 100 numbers below a random bound up to
10^9 with random differences up to that bound, all before any arm
answers; the literal reading is O(n²), so the cases stay small.

| | property |
|---|---|
| P1 | a pair is given exactly when the literal reading finds one |
| P2 | a pair given is within the array and far enough apart in both |
| P3 | the numbers reversed: a pair found exactly when it was before |
| P4 | 7 added to every number: a pair found exactly when it was before |
| P5 | the value difference one larger: no pair found where none was |
| P6 | each arm agrees with at least three of the other four on whether a pair exists |

The differential prints `3000 cases, 2424 with a pair: checksum
57341335, 90000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the prefix one index short | P1 28, P3 16, P6 28 |
| M2 | ★: the largest never moved | P1 102, P3 185, P6 102 |
| M3 | suffix: the smallest kept as the largest | P1 135, P3 248, P6 135 |
| M4 | suffix: the last i never tried | P1 46, P3 16, P6 46 |
| M5 | sorted: each number filed under j, not i | P2 2331 |
| M6 | sorted: the largest read from the front | P1 136, P3 251, P6 136 |
| M7 | prefix: the largest scan keeps the smallest | P1 136, P3 251, P6 136 |
| M8 | prefix: the largest read halfway back | P1 39, P3 65, P6 39 |
| M9 | solution: the smallest moved to j | P1 74, P2 144, P3 170, P6 74 |
| M10 | solution: the index difference one short | P1 101, P2 1445, P6 101 |

## Benchmarks

The bench draws 200 cases of 100000 numbers below 10^9, LeetCode's
most, with random index differences and value differences between
999980000 and 10^9, so most sweeps run to the end, all first, then
answers each 5 times by the ★ arm in all five languages, the pair
folded into the checksum. Every implementation prints `200 cases of
100000, 5 rounds: 340 pairs found, checksum 610857023`.

BENCHTAB

## Verification

All five arms print the same output as `extremes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The prefix arm was first written as Rust writes a `scan`: the state
through a reference and `*at = k` inside the closure.
The check refused it (E0200): Kāra's `scan` takes the state by value
and returns `Some((state, item))`. It said so, and its fix rewrote the
closure in that shape on one line; the arm keeps the same closure
spread over lines. The other arms checked clean as written.

LeetCode's Rust template took 21 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `index_difference as usize` became `as i64`, Kāra's
index type; `let (mut mn, mut mx) = (0usize, 0usize)` became `let mut
(mn, mx) = (0, 0)`; the `vec![..]`s became list literals; `Solution::`
took `.`, and the `|&x|`s lost their `&`.
