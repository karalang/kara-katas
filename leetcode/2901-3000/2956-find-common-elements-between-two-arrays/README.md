# 2956. Find Common Elements Between Two Arrays

You are given two integer arrays `nums1` and `nums2` of sizes `n` and
`m`, respectively. Calculate the following values:

- `answer1` : the number of indices `i` such that `nums1[i]` exists in
  `nums2`.
- `answer2` : the number of indices `i` such that `nums2[i]` exists in
  `nums1`.

Return `[answer1, answer2]`.

```
nums1 = [2, 3, 2], nums2 = [1, 2]                       ->  [2, 1]
nums1 = [4, 3, 2, 3, 1], nums2 = [2, 2, 5, 2, 3, 6]     ->  [3, 4]
nums1 = [3, 4, 2, 3], nums2 = [1, 5]                    ->  [0, 0]
```

**Constraints:** `n == nums1.length`; `m == nums2.length`; `1 <= n, m
<= 100`; `1 <= nums1[i], nums2[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `common.kara` ★ | each array collected into a `Set[i64]`, and the other's numbers counted by `filter(\|x\| set.contains(x)).count()`. O(n + m) |
| `common_flags.kara` | the numbers are 1 to 100, so a 101-slot `Vec[bool]` per array marks which occur, and plain loops count the other side's marked ones. O(n + m) |
| `common_sorted.kara` | each number looked up by `binary_search` in a sorted copy of the other array. O((n + m) log(n + m)) |
| `common_scan.kara` | for each number, `any` over the other array, both sides from one `[(nums1, nums2), (nums2, nums1)]` mapped. O(n m) |
| `common_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `HashSet<i32>`s from `iter().cloned().collect()`, and `vec![..]` of the two `filter(..).count() as i32`s, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
numbers a side, LeetCode's most, 1 to 100 against 51 to 150 capped at
100, then the second against itself; then a total and a checksum over
20000 random cases of 1 to 100 numbers a side up to 5, 30 or 100.
`common.py` mirrors the ★ arm and its output is byte-identical.

```
[2, 1] [3, 4] [0, 0]
[50, 100] [100, 100]
20000 random cases: 1385146 found, checksum 290435782
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every index of each array asked, by a loop over every
index of the other, whether the same number is there. It draws 2000
random cases of 1 to 8 numbers a side up to 3, 10 or 100, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the arrays swapped: the two counts swapped |
| P3 | `nums1` reversed: the same counts |
| P4 | `nums2` written twice over: the first count the same, the second doubled |
| P5 | each count within its array's length, and 0 on one side exactly when 0 on the other |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 6964 found: checksum 626901048,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: nums1 looked up in its own set | P1 1565, P2 1818, P5 782, P6 1565 |
| M2 | ★: nums2's numbers missing from nums1 counted | P1 1863, P2 1982, P5 1210, P6 1863 |
| M3 | flags: nums1's numbers never marked | P1 1218, P2 1218, P5 1218, P6 1218 |
| M4 | flags: each common number in nums1 counted twice | P1 1218, P2 1218, P5 677, P6 1218 |
| M5 | sorted: the copy searched unsorted | P1 932, P3 701, P5 419, P6 932 |
| M6 | sorted: the first count given for both | P1 677, P2 677, P4 1218, P5 207, P6 677 |
| M7 | scan: every number of the other array must match | P1 1212, P5 256, P6 1212 |
| M8 | scan: nums2 scanned against itself | P1 1572, P2 1818, P5 782, P6 1572 |
| M9 | solution: nums1 looked up in its own set | P1 1565, P2 1818, P5 782, P6 1565 |
| M10 | solution: nums2's first number left out of its set | P1 395, P2 648, P4 395, P5 179, P6 395 |

## Benchmarks

The bench draws 100000 pairs of 100 numbers up to 100, LeetCode's
most, all first, then answers each twice by the ★ arm in all five
languages, both counts folded into the checksum. Rust takes
`HashSet`, Go a `map[int64]bool` and Python `set`; C, with no set in
its library, marks a 101-slot table of flags, the flags arm's
mechanism, so its row is a lower bound rather than the same work.
Every implementation prints `100000 pairs of 100 numbers, 2 rounds:
checksum 38469707`.

BENCHTAB

## Verification

All five arms print the same output as `common.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The sorted arm first tested `sorted.binary_search(x).is_ok()`, as
Rust's `Result` would; Kāra's `binary_search` gives an `Option`, and
the check warned that `is_ok()` on an `Option` is deprecated and means
`is_some()`. `karac fix` rewrote it to `is_some()`. The other three
arms and the differential checked clean as written.

LeetCode's Rust template took 31 `karac fix` edits in one run, the
wrapper included: the `use std::collections::HashSet;` line went, and
`HashSet<i32>` became `Set[i32]`; `struct Solution {}` came for the
`impl`; `Vec<i32>` became `Vec[i32]`; `vec![..]` became a list
literal; the `&Vec<i64>` parameters became `ref Vec[i64]`;
`Solution::` took `.`, and the `|&x|`s lost their `&`. The `.count()
as i32`s passed as written.
