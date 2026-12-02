# 3113. Find the Number of Subarrays Where Boundary Elements Are Maximum

You are given an array of **positive** integers `nums`.

Return the number of subarrays of `nums` where the **first** and the
**last** elements of the subarray are *equal* to the **largest**
element in the subarray.

```
nums = [1,4,3,3,2]  ->  6
nums = [3,3,3]      ->  6
nums = [1]          ->  1
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

A subarray counts when its two ends are equal and nothing between them
is larger. Every single value counts on its own; two equal values pair
up exactly when no larger value lies between them.

| file | mechanism |
|---|---|
| `bound.kara` ★ | a stack of (value, copies) kept strictly falling: each value pops the smaller ones, joins an equal top or pushes its own entry, and ends as many subarrays as the top's copies. O(n) |
| `bound_chains.kara` | each value's positions grouped in a `Map`, and a sparse table of range maxima, queried through a closure: neighbouring positions stay in one chain while nothing between is larger, and a chain of k holds k (k + 1) / 2. O(n log n) |
| `bound_brute.kara` | from each start the subarray grows while no value passes the start's, every equal end counted. O(n^2) at worst |
| `bound_split.kara` | divide and conquer on the maximum: a range's c copies of its maximum make c (c + 1) / 2, and the pieces between copies recurse. O(n^2) at worst, O(n log n) expected |
| `bound_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `Vec<(i32, i64)>` stack read through `last()` and `last_mut()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
random values up to 10^9, and 3000 random values from 1 to 3; then
20000 random arrays of 1 to 30 values from 1 to 6, the counts summed
and a checksum. `bound.py` mirrors the ★ arm, and its output is
byte-identical.

```
6 6 1
100000 526171
20000 random arrays: subarray sum 478654, checksum 222249780
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray `nums[i..=j]` is formed, its maximum
taken, and it counts when its first and last values are both that
maximum. It draws 2000 random arrays of 1 to 10 values from 1 to 4,
all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | every value made `2v + 1`: the same count |
| P4 | a value larger than all put at the end: one more |
| P5 | a 0 put between every two neighbours: `n - 1` more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, subarray sum 16111: checksum
521401161, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, every `(i, j)`
against `max(a[i:j + 1])`, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M9 first started each piece on the copy it
follows, so a piece held its range's maximum again and the recursion
never shrank: both backends stopped on a stack overflow; it was replaced
by the one listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: equal values popped too | P1 1478, P6 1478 |
| M2 | ★: each value ends only the one-value subarray | P1 1478, P6 1478 |
| M3 | chains: every gap taken as broken | P1 1478, P6 1478 |
| M4 | chains: a chain of k counted as k | P1 354, P2 485, P6 354 |
| M5 | chains: only the left window of the range read | P1 12, P2 24, P5 89, P6 12 |
| M6 | brute: the start itself stops the walk | P1 2000, P4 2000, P5 1814, P6 2000 |
| M7 | brute: the one-value subarray never counted | P1 2000, P4 2000, P5 1814, P6 2000 |
| M8 | split: c copies counted as c (c - 1) / 2 | P1 2000, P4 2000, P5 1814, P6 2000 |
| M9 | split: the piece after the last copy never counted | P1 1377, P2 1460, P5 1757, P6 1377 |
| M10 | solution: an equal top's copies reset to one | P1 1478, P6 1478 |

## Benchmarks

The bench runs the ★ arm on 20 random arrays of 500000 values from 1
to 1000, so equal values meet often, built first, in all five
languages, every count folded into the checksum. Every implementation
prints `20 arrays of 500000 values: checksum 590029900`.

BENCHTAB

## Verification

All five arms print the same output as `bound.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The chains arm's range-maximum closure was first written with its
return type, `|low: i64, high: i64| -> i64 { .. }`, as Rust allows;
`karac check` names it E0001 (a closure's return type is inferred) and
`karac fix` removed the `-> i64`. The other three arms of my own and
the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run of
18 fixes; a second run found nothing left. `struct Solution {}` was
added; `Vec<..>` became `Vec[..]` and `Vec::new()` `Vec.new()`; the
`0i64` suffix was dropped; `for &x in nums.iter()` became `for x in
nums.iter()`; the `while let Some(&(v, _)) = st.last()` became `while
let Some((v, _)) = st.last().cloned()`; and the `match st.last_mut()`
with its guarded `Some(top) if top.0 == x => top.1 += 1` arm was
rewritten as an index test, `if st.len() > 0 and st[st.len() - 1].0 ==
x { st[st.len() - 1].1 += 1; } else { st.push((x, 1)); }`, left on one
line as `karac fix` wrote it. In the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&x|` became `|x|` and `Solution::` became `Solution.`.
