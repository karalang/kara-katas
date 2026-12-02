# 3002. Maximum Size of a Set After Removals

You are given two **0-indexed** integer arrays `nums1` and `nums2` of
even length `n`.

You must remove `n / 2` elements from `nums1` and `n / 2` elements from
`nums2`. After the removals, you insert the remaining elements of
`nums1` and `nums2` into a set `s`.

Return *the **maximum** possible size of the set* `s`.

```
nums1 = [1, 2, 1, 2],          nums2 = [1, 1, 1, 1]           ->  2
nums1 = [1, 2, 3, 4, 5, 6],    nums2 = [2, 3, 2, 3, 2, 3]     ->  5
nums1 = [1, 1, 2, 2, 3, 3],    nums2 = [4, 4, 5, 5, 6, 6]     ->  6
```

**Constraints:** `n == nums1.length == nums2.length`; `1 <= n <= 2 *
10^4`; `n` is even; `1 <= nums1[i], nums2[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `removals.kara` ★ | each array keeps n / 2 numbers; a value only one side holds can come only from that side, so each keeps as many of its own as fit, the values both hold fill the room left, and the set never passes n. Two `Set`s and a `filter(..).count()` of the shared values. O(n) |
| `removals_merge.kara` | both arrays sorted and deduplicated, then merged with two indices, a value in one alone counting to that side and one in both to the shared pool; the same bound follows. O(n log n) |
| `removals_masks.kara` | each value's owners as a mask in a `Map[i64, i64]`, bit 1 for nums1 and bit 2 for nums2, set by `*entry(..).or_insert(0) \|= ..`, and the values counted by mask. O(n) |
| `removals_fill.kara` | the kept set built for real: each side's n / 2 slots filled first with values the other side lacks, then the shared values put in whichever side still has room. O(n) |
| `removals_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `HashSet<i32>`s, the values in one alone and in both counted in two loops with `!contains(x)`, each side's own capped at `n / 2`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 2 * 10^4
numbers a side, LeetCode's most, all different on both sides, the same
on both, and all one value; then the sizes' sum and a checksum over
2000 random pairs of 2 to 200 numbers up to 10, 100 or 10^9.
`removals.py` mirrors the ★ arm and its output is byte-identical.

```
2 5 6
20000 20000 1
2000 random pairs: sizes 124949, checksum 877753932
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of n / 2 places to keep in nums1 and every
choice of n / 2 in nums2, as bit masks, the kept numbers put in one
`Set`, and the largest. It draws 2000 random pairs of 2, 4 or 6 numbers
up to 2, 4 or 9, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | nums1 and nums2 swapped: the same size |
| P3 | both arrays reversed: the same size |
| P4 | every number x made 3x + 1: the same size |
| P5 | min(n / 2, the values nums1 holds) <= size <= min(n, the values the two hold together) |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, sizes 6166: checksum 882558121,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same pairs gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the cap at n dropped | P1 451, P5 451, P6 451 |
| M2 | ★: nums1's own values left uncapped | P1 2, P2 6, P6 2 |
| M3 | merge: nums2 never deduplicated | P1 783, P2 112, P5 781, P6 783 |
| M4 | merge: a shared value counted to nums2 alone | P1 577, P2 578, P6 577 |
| M5 | masks: nums2 marked with nums1's bit | P1 1511, P6 1511 |
| M6 | masks: the shared values left out | P1 1413, P5 828, P6 1413 |
| M7 | fill: nums2 given one slot too many | P1 637, P2 108, P5 633, P6 637 |
| M8 | fill: a shared value never put in nums2's slots | P1 607, P2 578, P6 607 |
| M9 | solution: each shared value counted twice | P1 782, P5 779, P6 782 |
| M10 | solution: nums2's own values capped at n | P1 4, P2 6, P6 4 |

## Benchmarks

The bench draws 50 pairs of 2 * 10^4 numbers, LeetCode's most, up to
10^4 for half of them and 10^9 for the rest, all first, then answers
each 50 times by the ★ arm in all five languages, every size folded
into the checksum. Rust and Go build their standard hash sets; C, which
has none, fills an open-addressing table of 65536 slots for each side.
Every implementation prints `50 pairs of 20000 numbers, 50 rounds:
checksum 267888460`.

BENCHTAB

## Verification

All five arms print the same output as `removals.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own and the differential checked clean as
written: `Set[i64]` collected from `iter().cloned()`, `*owners
.entry(x).or_insert(0) |= 1` as a compound OR through the entry,
`owners.values()` indexing an array literal, and `nums1.iter()
.chain(nums2.iter()).cloned().collect()` into a `Set`. The merge arm
was written `let (mut i, mut j) = (0, 0)`, as Rust takes it; the check
refused `mut` inside a pattern (E0001), and `karac fix` moved it before
the pattern, `let mut (i, j) = (0, 0)`, in 7 edits over its two such
lines.

LeetCode's Rust template took 28 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashSet` went and `struct
Solution {}` came for the `impl`; `Vec<i32>` became `Vec[i32]` and
`HashSet<i32>` `Set[i32]`; `!` became `not`; the `&Vec<i64>`
parameters became `ref Vec[i64]`; the `|&x|`s lost their `&`;
`Solution::` took `.`, and the final `as i64` went. `s2.contains(x)`
on a borrowed item, `a.min(n / 2)` and `(a + b + c).min(n)
as i32` passed as written.
