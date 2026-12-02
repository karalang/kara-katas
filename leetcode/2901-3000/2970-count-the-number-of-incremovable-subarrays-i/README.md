# 2970. Count the Number of Incremovable Subarrays I

You are given a **0-indexed** array of **positive** integers `nums`.

A subarray of `nums` is called **incremovable** if `nums` becomes
**strictly increasing** on removing the subarray. For example, the
subarray `[3, 4]` is an incremovable subarray of `[5, 3, 4, 6, 7]`
because removing this subarray changes the array `[5, 3, 4, 6, 7]` to
`[5, 6, 7]` which is strictly increasing.

Return *the total number of **incremovable** subarrays of* `nums`.

**Note** that an empty array is considered strictly increasing.

A **subarray** is a contiguous non-empty sequence of elements within
an array.

```
nums = [1, 2, 3, 4]  ->  10
nums = [6, 5, 7, 8]  ->  7
nums = [8, 7, 6, 6]  ->  3
```

**Constraints:** `1 <= nums.length <= 50`; `1 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `removable.kara` ★ | every subarray i..=j tried, and the numbers left around it read once in order, skipping i..=j, to see that each is above the one before. O(n^3) |
| `removable_ends.kara` | two pointers: the longest rising prefix and the rising suffix found once, then for each kept prefix the first kept suffix start above its last number, which only moves right as the prefix grows. O(n) |
| `removable_flags.kara` | whether each prefix rises and each suffix rises, worked out once, and every subarray counted when the prefix before it and the suffix after it rise and meet rising. O(n^2) |
| `removable_search.kara` | the rising suffix found once, and for each kept prefix the first suffix place above its last number found by `partition_point` on that slice. O(n log n) |
| `removable_solution.kara` | a Rust solution as LeetCode's Rust users write it: what is left built by `nums[..i].iter().chain(nums[j + 1..].iter())` and checked with `windows(2).all(..)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
numbers, LeetCode's most, rising, falling, and drawn up to 50; then a
total and a checksum over 2000 random cases of 1 to 50 numbers, two
thirds drawn up to 5, 20 or 50 and a third rising by 1 or 2 with one
place pushed down, so that long prefixes and suffixes rise.
`removable.py` mirrors the ★ arm and its output is byte-identical.

```
10 7 3
1275 3 5
2000 random cases: 134243 subarrays, checksum 347270093
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every non-empty subarray taken out in turn, what is
left gathered into a new list, and the subarray counted when that list
rises strictly, an empty list rising. It draws 2000 random cases of 1
to 10 numbers up to 4, 10 or 30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed and each x made 100 - x: the same count |
| P3 | every number plus 7: the same count |
| P4 | every number doubled: the same count |
| P5 | from 1, the whole array, to n(n + 1)/2, reached whenever the numbers rise |
| P6 | each arm agrees with at least three of the other four |

P5 first said the top was reached exactly when the numbers rise, and
failed on `[7, 6]`: with two numbers, any one left alone rises, so all
three subarrays count. It now says whenever.

The differential prints `2000 cases, 8583 subarrays: checksum
158769186, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a level step counted as rising | P1 700, P6 700 |
| M2 | ★: the subarray's last number kept | P1 1682, P2 918, P6 1682 |
| M3 | ends: a suffix start level with the prefix's end allowed | P1 420, P5 29, P6 420 |
| M4 | ends: the empty suffix never counted | P1 1682, P2 918, P6 1682 |
| M5 | flags: a level step counted as rising in a prefix | P1 285, P2 471, P6 285 |
| M6 | flags: the two sides allowed to meet level | P1 356, P6 356 |
| M7 | search: a suffix start level with the prefix's end allowed | P1 356, P6 356 |
| M8 | search: a level step allowed in the kept prefix | P1 285, P2 471, P6 285 |
| M9 | solution: a level step counted as rising | P1 700, P6 700 |
| M10 | solution: the number after the subarray dropped too | P1 1682, P2 918, P6 1682 |

## Benchmarks

The bench draws 2000 lists of 50 numbers, LeetCode's most, rising by 1
or 2 with one place pushed down, all first, then answers each 3 times
by the ★ arm in all five languages, every count folded into the
checksum. Lists that nearly rise keep the inner scan from stopping
early. Every implementation prints `2000 lists of 50 numbers, 3
rounds: checksum 926557652`.

BENCHTAB

## Verification

All five arms print the same output as `removable.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`let suffix = nums[start..n];` held as a slice for `partition_point`,
`(1..n).all(|t| nums[t - 1] < nums[t])` over a range, and the flags
arm's `Vec[bool]`s filled with `and`.

LeetCode's Rust template took 14 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Vec<i32>` became `Vec[i32]`; `rest.windows(2).all(..)` took the
`.into_iter()` an adaptor on `windows` needs, as 2943 found; the
`&Vec<i64>` parameter became `ref Vec[i64]`; the widening `as i64` on
the call went; `Solution::` took `.`, and `|&x|` lost its `&`.
`nums[..i]` and `nums[j + 1..]` with an open end, `.chain(..)` and
`.cloned().collect()` passed as written. In the MIR interpreter this
arm is the slowest by far, about 50 s for the harness against about 2
s for ★, from the list it builds for every subarray.
