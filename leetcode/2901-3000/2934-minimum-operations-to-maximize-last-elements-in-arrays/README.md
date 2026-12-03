# 2934. Minimum Operations to Maximize Last Elements in Arrays

You are given two **0-indexed** integer arrays, `nums1` and `nums2`,
both having length `n`. In an operation, you select an index `i` and
swap the values of `nums1[i]` and `nums2[i]`.

Find the **minimum** number of operations needed so that `nums1[n - 1]`
is the maximum of `nums1` and `nums2[n - 1]` is the maximum of `nums2`,
or return `-1` if it is impossible.

```
nums1 = [1, 2, 7],       nums2 = [4, 5, 3]        ->  1   (swap index 2)
nums1 = [2, 3, 4, 5, 9], nums2 = [8, 8, 4, 4, 4]  ->  2   (swap 4, then 3)
nums1 = [1, 5, 4],       nums2 = [2, 5, 3]        -> -1
```

**Constraints:** `1 <= n <= 1000`; `1 <= nums1[i], nums2[i] <= 10^9`.

Swapping an index twice undoes it, so an answer is a set of indices.
The last pair is either kept or swapped, and either way it fixes the
two maxima every other index must fit under, as it stands or swapped.

## Approaches

| file | mechanism |
|---|---|
| `ops.kara` ★ | the two cases for the last pair, each a pass that counts the indices that fit only swapped and returns `None` at one that fits neither way; the two `Option`s matched as a tuple, a swapped last pair counting one. O(n) |
| `ops_classes.kara` | one pass of classes: under the kept last pair each index fits as it is, swapped, both or neither; swapping the last pair reads every index the other way round, so the two cases' costs are the two "only" counts, the second plus one. O(n) |
| `ops_dp.kara` | a table over the prefix for each case: the fewest swaps with index `i` swapped or not, `const NONE` where that cannot be, each index adding its own choice to the cheaper reachable state. O(n) |
| `ops_chain.kara` | each case as an iterator chain: every index mapped to `Some(0)`, `Some(1)` or `None`, collected into one `Option[Vec[i64]]` that is `None` when any is, and summed; the cases compared after `??`. O(n) |
| `ops_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `fn count` nested in the method over `&[i32]` slices returning `i32::MAX` for an impossible case, called for the kept and the swapped last pair, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; two pairs
of 1000 numbers near 10^9, LeetCode's most; then the count with no way
and a checksum over 20003 random pairs, 20000 of 1 to 30 numbers and 3
of 1000, each number up to a bound of 5, 100 or 10^9 and each array's
last raised to the bound half the time. `ops.py` mirrors the ★ arm and
its output is byte-identical.

```
1 2 -1
0 -1
20003 random pairs: 11191 with no way, checksum 221577250
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of indices to swap tried, kept when both
arrays then end in their largest number, and the smallest set's size
kept, `-1` when none works. It draws 1800 random pairs of 1 to 10
numbers up to 6, each array's last raised to 6 half the time, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the two arrays exchanged: the same answer |
| P3 | every index but the last in reverse order: the same answer |
| P4 | every number doubled: the same answer |
| P5 | the answer is `-1`, or from 0 to half the length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 pairs, 750 with no way: checksum
691299611, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same pairs gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a number equal to its target does not fit | P1 462, P2 520, P5 50, P6 462 |
| M2 | ★: swapping the last pair costs nothing | P1 86, P6 86 |
| M3 | classes: the last pair's swap not counted | P1 86, P6 86 |
| M4 | classes: an index that fits one way only rules both out | P1 231, P6 231 |
| M5 | dp: a swap costs nothing | P1 149, P6 149 |
| M6 | dp: the last pair's swap not added | P1 86, P6 86 |
| M7 | chain: a swap costs nothing | P1 149, P6 149 |
| M8 | chain: every index costs one | P1 840, P5 742, P6 840 |
| M9 | solution: the last pair's swap not counted | P1 86, P6 86 |
| M10 | solution: a swapped index checked on one side | P1 574, P2 513, P5 355, P6 574 |

## Benchmarks

The bench draws 4000 pairs of arrays of 1000 numbers, LeetCode's most,
each number up to 10^9 and each array's last at least as large as every
other number in either array, so that both cases scan the whole length;
all first, then answers each 8 times by the ★ arm in all five
languages. Every implementation prints `4000 pairs of 1000, 8 rounds:
checksum 492108629`.

BENCHTAB

## Verification

All five arms print the same output as `ops.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The chain arm first read the swapped case as `(case_cost(..) ??
none - 1) + 1`, which leans on `??` binding looser than `-`; it was
rewritten as `.map(|s| s + 1) ?? none` before it ran. The four arms of
my own checked clean as written.

LeetCode's Rust template took 32 `karac fix` edits in one run, the
wrapper included. The `fn count` nested in the method was moved out to
the top level, above `struct Solution {}`; its `&[i32]` parameters
became `Slice[i32]`, the calls' `&nums1, &nums2` lost their `&`, `&&`
became `and`, and `i32::MAX` became `i32.MAX`. `Vec<..>` became
`Vec[..]`, the `as i64` on the `i32` result was dropped as a lossless
widening, `Solution::` took `.`, and the `|&x|`s lost their `&`.
