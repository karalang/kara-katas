# 3046. Split the Array

You are given an integer array `nums` of **even** length. You have to
split the array into two parts `nums1` and `nums2` such that:

- `nums1.length == nums2.length == nums.length / 2`.
- `nums1` should contain **distinct** elements.
- `nums2` should also contain **distinct** elements.

Return `true` *if it is possible to split the array, and* `false`
*otherwise*.

```
nums = [1, 1, 2, 2, 3, 4]  ->  true
nums = [1, 1, 1, 1]        ->  false
```

**Constraints:** `1 <= nums.length <= 100`; `nums.length % 2 == 0`;
`1 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `split.kara` ★ | a number can go once to each half and no more, so the array splits exactly when no number is counted more than twice: counts in a `Map[i64, i64]`, then `values().all(..)`. O(n) |
| `split_sorted.kara` | sorted, the copies of a number sit together, so a number three times over shows as a window of three whose ends are equal: `windows(3)` and `any`. O(n log n) |
| `split_tally.kara` | the numbers run from 1 to 100, so their counts fit in a fixed array of 101, each checked as it rises. O(n) |
| `split_halves.kara` | the split built in two `Set`s: each number to the first half if it is not there yet, else to the second, and false when both hold it. The halves built need not be the same size, but numbers in the first only can move over until they are. O(n) |
| `split_solution.kara` | a Rust solution as LeetCode's Rust users write it: `*cnt.entry(x).or_insert(0) += 1` into a `HashMap`, then `cnt.values().all(\|&v\| v <= 2)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100
numbers, LeetCode's most, 1 to 50 twice each, and the same with one 50
made a 1; then a count and a checksum over 20000 random arrays of 2 to
100 numbers, an even count, from 1 up to 10, 40 or 100. `split.py`
mirrors the ★ arm and its output is byte-identical.

```
true false
true false
20000 random arrays: 4416 can be split, checksum 520595716
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to choose n / 2 of the n places for `nums1`
by a bit mask, the rest `nums2`, tried until one leaves no number twice
on either side. It draws 2000 random arrays of 2 to 10 numbers, an even
count, from 1 up to 2, 4 or 8, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | every number doubled: the same answer |
| P4 | two 99s added at the end: the same answer |
| P5 | true when all the numbers differ, false when one fills more than n / 2 places of 4 or more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 926 can be split: checksum
526902566, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays, with
`itertools.combinations` for the splits, gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number three times over allowed | P1 452, P5 92, P6 452 |
| M2 | ★: the numbers counted by their remainder mod 4 | P1 171, P3 220, P4 380, P6 171 |
| M3 | sorted: two equal neighbours taken for three | P1 399, P4 161, P6 399 |
| M4 | sorted: the copy never sorted | P1 298, P5 7, P6 298 |
| M5 | tally: a number twice over refused | P1 560, P4 366, P6 560 |
| M6 | tally: each count set to one, not raised | P1 1074, P5 465, P6 1074 |
| M7 | halves: a repeat never put in the second half | P1 560, P4 366, P6 560 |
| M8 | halves: the first half never filled | P1 1074, P5 465, P6 1074 |
| M9 | solution: a number twice over refused | P1 560, P4 366, P6 560 |
| M10 | solution: one count within two enough | P1 768, P4 306, P5 291, P6 768 |

## Benchmarks

The bench draws 20000 arrays of 100 numbers, LeetCode's most, from 1
to 100, all first, then answers each 10 times by the ★ arm in all five
languages, every answer folded into the checksum. The C twin counts in
an open addressing table cleared for every array. Every implementation
prints `20000 arrays of 100 numbers, 10 rounds: checksum 336530744`.

BENCHTAB

## Verification

All five arms print the same output as `split.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written, `windows(3)` with the
`.into_iter()` an adaptor on its `Vec` needs, as 2951 learned. The
differential's first P5 claimed false whenever one number fills more
than half the places, and failed 505 checks on `[3, 3]`, which splits;
the property now holds only from 4 places up, where more than half is
three or more.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl` and the
`use std::collections::HashMap` went, `HashMap::new()` becoming
`Map.new()`; `Vec<..>` became `Vec[..]`; the `|&v|` and `|&x|` lost
their `&`; the `&Vec<i64>` parameter became `ref Vec[i64]`, and
`Solution::` took `.`. The `x as i32` passed as written.
