# 2903. Find Indices With Index and Value Difference I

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

**Constraints:** `1 <= n == nums.length <= 100`; `0 <= nums[i] <= 50`;
`0 <= indexDifference <= 100`; `0 <= valueDifference <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `indices.kara` ★ | every pair tried, `i` first and then `j` from `i + indexDifference` on, and the first pair far enough apart in value returned. With at most 100 numbers, O(n²) is all the problem asks |
| `indices_extremes.kara` | one sweep: the indices at least `indexDifference` before `j` are a prefix that only grows, so only its smallest and largest number can give the widest difference with `nums[j]`; their indices are kept as it grows. O(n) |
| `indices_suffix.kara` | the smallest and largest number from each index to the end, with where they are, built from the back; then each `i` needs only the suffix starting `indexDifference` after it. O(n), two passes |
| `indices_search.kara` | the pairs as one iterator, `flat_map` over `i` and `find` the first that works, `map_or` turning a miss into `[-1, -1]`. O(n²) |
| `indices_solution.kara` | a Rust solution as LeetCode's Rust users write it: two loops over `0..n` with `i32` casts for the `abs`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The statement takes any pair that works, and the arms find different
ones: the ★ arm the smallest `i`, the sweep the smallest `j`, the
solution a pair with `i` after `j` when that comes first. So the
harness prints what every right answer shares instead of the pair: for
each case it judges the answer against every pair of indices, `found`
for a pair that works, `none` for `[-1, -1]` when no pair exists, and
`missed` or `wrong` otherwise, and tallies the verdicts.

Every arm prints the same 3 lines: LeetCode's three examples; 100
numbers, LeetCode's most, rising by one from 0, with the widest
differences asked; then the tally over 20000 random cases of 1 to 100
numbers from 0 to 50 with random differences. `indices.py` mirrors the
★ arm and its output is byte-identical.

```
found found none
found none none found
20000 random cases: found 16643, none 3357
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of indices, `i` equal to `j` too, tried for
being far enough apart in both index and value. Each arm is judged on
whether it found a pair when one exists and on the pair it gives. It
draws 3000 random cases of 1 to 100 numbers from 0 to 50 with random
differences, all before any arm answers.

| | property |
|---|---|
| P1 | a pair is given exactly when the literal reading finds one |
| P2 | a pair given is within the array and far enough apart in both |
| P3 | the numbers reversed: a pair found exactly when it was before |
| P4 | 7 added to every number: a pair found exactly when it was before |
| P5 | the value difference one larger: no pair found where none was |
| P6 | each arm agrees with at least three of the other four on whether a pair exists |

The differential prints `3000 cases, 2496 with a pair: checksum
792171196, 90000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M10 was first the inner loop started at i + 1,
which survived: the search tries both orders of every pair, so starting
j after i loses only i equal to j, which no case needed; it was
replaced.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: j starts one too far | P1 90, P6 90 |
| M2 | ★: the value difference must be passed, not met | P1 49, P6 49 |
| M3 | extremes: the largest never looked at | P1 201, P3 386, P6 201 |
| M4 | extremes: the prefix one index short | P1 39, P3 28, P6 39 |
| M5 | suffix: the smallest kept as the later index | P1 138, P3 268, P6 138 |
| M6 | suffix: the last i never tried | P1 52, P3 26, P6 52 |
| M7 | search: the pairs start one past | P1 90, P6 90 |
| M8 | search: the value difference halved | P1 283, P2 1520, P6 283 |
| M9 | solution: the index difference must be passed, not met | P1 90, P6 90 |
| M10 | solution: either difference enough | P1 465, P2 2898, P6 465 |

## Benchmarks

The bench draws 100000 cases of 100 numbers from 0 to 50, LeetCode's
most, with random differences, all first, then answers each 20 times by
the ★ arm in all five languages, the pair folded into the checksum.
Every implementation prints `100000 cases of 100, 20 rounds: 1879120
pairs found, checksum 73679893`.

BENCHTAB

## Verification

All five arms print the same output as `indices.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The harness tallied the verdicts with `tally[verdict] =
(tally.get(verdict) ?? 0) + 1` over a `SortedMap[String, i64]`. The
check refused it: an index assignment moves its key before the value
runs (core semantics §8.2), so the `get` read a moved `String`. It said
so, and its fix computes the value into a `let` first. The search arm
was first written with Rust's `.map(move |j| (i, j))`; the check said
`move` is not used in Kāra, a closure's captures being inferred, and
the fix deleted it. The other arms checked clean as written.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `&&` became `and`; `vec![i as i32, j as i32]` and
`vec![-1, -1]` became list literals; `Solution::` took `.`, and the
`|&x|`s lost their `&`.
