# 3133. Minimum Array End

You are given two integers `n` and `x`. You have to construct an array
of positive integers `nums` of size `n` where for every `0 <= i < n -
1`, `nums[i + 1]` is greater than `nums[i]`, and the result of the
bitwise AND operation between all elements of `nums` is `x`. Return the
minimum possible value of `nums[n - 1]`.

```
n = 3, x = 4  ->  6     [4, 5, 6]
n = 2, x = 7  ->  15    [7, 15]
```

**Constraints:** `1 <= n, x <= 10^8`.

## Approaches

Every element must keep all of `x`'s bits, so the elements are `x` with
some of its zero bits set, and they rise in the order of the number
those free bits spell; the smallest is `x` itself.

| file | mechanism |
|---|---|
| `end.kara` ★ | the last element is `x` with `n - 1` written into its zero bits, lowest first, in one `while` walk up the bits of `x`. O(log x + log n) |
| `end_positions.kara` | the zero bits of `x` below bit 62 listed first with `filter`, and bit `k` of `n - 1` set at the `k`-th of them through `enumerate`. O(64) |
| `end_lowbit.kara` | the free bits are `~x`; the lowest is split off with `free & (0 - free)` and taken away with `^=`, one per bit of `n - 1`, so no set bit of `x` is visited. O(log n) |
| `end_search.kara` | binary search for the least `v` with `n` numbers in `[x, v]` that keep all of `x`'s bits, those below a bound counted from the top bit down: where the bound has a 1 and `x` a 0, every number with a 0 there and anything free below counts. O(log^2 of the answer) |
| `end_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i32` parameters widened to `i64`, `n - 1` written into `x`'s zero bits in a `while` loop with a bit index; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the
constraints' corners (both `10^8`, `n` at `10^8` with `x` 1, `n` 1 with
`x` at `10^8`, both 1); then 3000 random pairs with `n` and `x` up to
`10^8` and 3000 with both up to 64, folded into a checksum. `end.py`
mirrors the ★ arm, and its output is byte-identical.

```
6 15
409632367103 199999999 100000000 1
6000 random pairs: checksum 285199613
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the array is built one element at a time, `x` first and
then each time the least number above the last whose AND with `x` is
`x`, so the AND of all of them is `x`. It draws 3000 random pairs of
`n` from 1 to 40 and `x` from 1 to 64, all before any arm answers.

| | property |
|---|---|
| P1 | the last element is the literal reading's |
| P2 | the last element keeps every bit of `x` |
| P3 | one element more: a larger last element |
| P4 | the last element has as many set bits as `x` and `n - 1` together |
| P5 | `x` with bit 29 set too: the same answer with bit 29 set |
| P6 | each arm agrees with at least three of the other four |

The differential prints `3000 pairs, last elements sum 732024: checksum
561568333, 90000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same pairs, the first `n`
numbers from `x` up that keep `x`'s bits, their AND asserted to be `x`,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each bit of n - 1 written one place too high | P1 2933, P3 1173, P4 1567, P6 2933 |
| M2 | ★: n written in place of n - 1 | P1 3000, P4 2245, P6 3000 |
| M3 | positions: bit 0 never listed as free | P1 1481, P6 1481 |
| M4 | positions: the zero bits of n - 1 written | P1 3000, P3 3000, P4 3000, P6 3000 |
| M5 | lowbit: a free bit never taken away | P1 2853, P3 2933, P4 2481, P6 2853 |
| M6 | lowbit: every other bit of n - 1 dropped | P1 2853, P3 1046, P4 2405, P6 2853 |
| M7 | search: each free bit below counted twice over | P1 2933, P3 1472, P4 1528, P6 2933 |
| M8 | search: the bound itself left out of the count | P1 3000, P2 1956, P4 2452, P6 3000 |
| M9 | solution: all of what is left of n - 1 written at once | P1 2682, P3 390, P4 2682, P6 2682 |
| M10 | solution: every other bit position skipped | P1 2835, P6 2835 |

## Benchmarks

The bench runs the ★ arm on 1200000 pairs with `n` and `x` up to
`10^8`, spread by multiplicative hashing of the index, every answer
folded into the checksum, in all five languages. Every implementation
prints `1200000 pairs up to 10^8: checksum 147561733`.

BENCHTAB

## Verification

All five arms print the same output as `end.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written. P5 first set
bit 40 of `x`; the solution arm takes `x` as LeetCode's `i32`, so the
glue's `x as i32` cut that bit off and P5 failed for that arm alone in
every case. That is the template's range, not a compiler fault, and P5
was moved to bit 29, inside `i32`.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 2 fixes; a second run found nothing left. `struct
Solution {}` was added and `Solution::` became `Solution.`; the
`as i64` and `as i32` casts were kept as written.
