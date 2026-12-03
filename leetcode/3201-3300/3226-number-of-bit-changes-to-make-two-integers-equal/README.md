# 3226. Number of Bit Changes to Make Two Integers Equal

You are given two positive integers `n` and `k`. You can choose **any**
bit in the **binary representation** of `n` that is equal to 1 and
change it to 0. Return the **number of changes** needed to make `n`
equal to `k`. If it is impossible, return -1.

```
n = 13, k = 4   ->  2
n = 21, k = 21  ->  0
n = 14, k = 13  ->  -1
```

**Constraints:** `1 <= n, k <= 10^6`.

## Approaches

A change can only clear a bit, so `k` is reachable exactly when every
bit of `k` is already in `n`, and then each bit of `n` that `k` lacks
is one change.

| file | mechanism |
|---|---|
| `bits.kara` ★ | `n & k == k` decides, and `(n ^ k).count_ones()` counts. O(1) |
| `bits_walk.kara` | the two numbers walked bit by bit from the bottom with `% 2` and `/ 2`: a bit of `k` over a clear bit of `n` refuses, a bit of `n` over a clear bit of `k` counts. O(log n) |
| `bits_kernighan.kara` | the differing bits `n ^ k`: refused if any is in `k`, else counted by clearing the lowest, `d & (d - 1)`, until none is left. O(changes) |
| `bits_text.kara` | both numbers written as 32 binary digits with `f"{n:032b}"` and zipped, the digit pairs matched as `('0', '1')` and `('1', '0')`. O(log n) |
| `bits_solution.kara` | a Rust solution as LeetCode's Rust users write it: an early `return -1` when `n & k != k`, then `(n ^ k).count_ones() as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one bit, the constraints' most against 1, and every bit of 2^19 -
1 but the lowest cleared); every `n` and `k` from 1 to 300, with how
many pairs cannot be made, the changes over the rest, and every answer
folded into a checksum; then 3000 random pairs up to 10^6, `k` drawn
inside `n` half of the time, folded into a checksum. `bits.py` mirrors
the ★ arm, and its output is byte-identical.

```
[2, 0, -1, 0, -1, 18]
n and k of 1 to 300: 83058 cannot be made, 17769 changes, checksum 408543890
3000 random pairs: answer sum 6016, checksum 886551879
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of `n`'s 1 bits is tried as the set of
changes, each bit in it cleared one at a time, and the answer is the
smallest set that leaves `n` equal to `k`, or -1 when none does. It
draws 2000 random pairs with `n` and `k` of 1 to 255, `k` drawn inside
`n` half of the time, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | 2^20 added to both: the same answer |
| P3 | both doubled: the same answer |
| P4 | `n` given a bit 2^19 that `k` lacks: one more change, or still -1 |
| P5 | -1, or 0 to the count of `n`'s bits, 0 exactly when `n == k` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, answer sum 1107: checksum
87202123, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same pairs gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the shared bits counted, not the differing ones | P1 830, P2 1038, P4 1038, P5 95, P6 830 |
| M2 | ★: n asked to sit inside k | P1 1033, P4 185, P5 44, P6 1033 |
| M3 | walk: a bit set in both refused | P1 1190, P2 152, P6 1190 |
| M4 | walk: the walk stopped when either number runs out | P1 574, P2 574, P4 1142, P5 201, P6 574 |
| M5 | kernighan: a differing bit of n refused | P1 1033, P4 185, P5 44, P6 1033 |
| M6 | kernighan: the last differing bit 1 left uncounted | P1 43, P3 43, P4 43, P5 43, P6 43 |
| M7 | text: a bit k wants counted as a change | P1 962, P5 457, P6 962 |
| M8 | text: k written without padding | P1 1038, P6 1038 |
| M9 | solution: only disjoint numbers refused | P1 810, P2 152, P5 305, P6 810 |
| M10 | solution: the bits of either number counted | P1 1038, P2 1038, P5 95, P6 1038 |

## Benchmarks

The bench runs the ★ arm on 100000 pairs with `n` and `k` of 1 to
10^6, the constraints' range, `k` drawn inside `n` half of the time,
all drawn before any is answered, each answered 200 rounds over, in all
five languages. Every implementation prints `100000 pairs, 200 rounds:
answer sum 39947800, checksum 172898318`.

BENCHTAB

## Verification

All five arms print the same output as `bits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: `(n ^ k).count_ones()` returned as
the `i64` answer with no cast, `let (x, y) = (a % 2, b % 2)`, `d &= d -
1`, and `f"{n:032b}"` zipped and matched on character-pair tuples, with
`return -1` as a match arm.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 3 fixes; a second run found nothing left. `struct Solution {}`
was added, and in the glue `Solution::` became `Solution.` and the `as
i64` on the result was dropped. The early `return -1`, `(n ^
k).count_ones() as i32` and the `as i32` casts passed as written.
