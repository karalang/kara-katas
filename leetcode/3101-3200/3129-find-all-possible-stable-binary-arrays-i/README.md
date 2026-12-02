# 3129. Find All Possible Stable Binary Arrays I

You are given 3 positive integers `zero`, `one`, and `limit`. A binary
array `arr` is called **stable** if the number of occurrences of 0 in
`arr` is exactly `zero`, the number of occurrences of 1 is exactly
`one`, and each subarray of `arr` with a size greater than `limit`
contains both 0 and 1. Return the total number of stable binary arrays,
modulo 10^9 + 7.

```
zero = 1, one = 1, limit = 2  ->  2
zero = 1, one = 2, limit = 1  ->  1
zero = 3, one = 3, limit = 2  ->  14
```

**Constraints:** `1 <= zero, one, limit <= 200`.

## Approaches

The condition says no run of one bit is longer than `limit`.

| file | mechanism |
|---|---|
| `stable.kara` ★ | `ends[i][j][b]`, the stable arrays of `i` zeros and `j` ones ending in bit `b`, in a `Vec` of `Vec` of `Array[i64, 2]`: a bit put after any shorter array is stable unless it makes a run of `limit + 1`, and those are exactly the arrays that ended in the other bit just before that run, so they are taken away. O(zero one) |
| `stable_runs.kara` | by runs: the zeros cut into `a` runs of 1 to `limit` and the ones into `b`, which interleave when `a` and `b` differ by at most one (two ways when equal); the cuts counted per number of runs with a sliding sum. O(n^2) for n the larger count |
| `stable_memo.kara` | top down: the ways to place what is left after a run of `last`, the next run of the other bit taken whole, memoized in a `Map` keyed by (zeros left, ones left, last). O(zero one limit) |
| `stable_length.kara` | no subtraction: the state carries the length of the run at the end, and a step either grows the run while it is under `limit` or starts one of the other bit. O(zero one limit) |
| `stable_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![vec![vec![0i64; 2]; one + 1]; zero + 1]` table with `usize` indices and a `MOD` const; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 200 zeros
and 200 ones with limits 1, 7 and 200; then 400 random cases of 1 to 30
zeros and ones and limits 1 to 30, folded into a checksum. `stable.py`
mirrors the ★ arm, and its output is byte-identical.

```
2 1 14
2 229932434 587893473
400 random cases: checksum 700228657
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every array of the given zeros and ones is built bit by
bit, and kept when no run of one bit is longer than `limit`. It draws
2000 random cases of 1 to 6 zeros and ones and limits 1 to 7, all
before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | zeros and ones swapped: the same count |
| P3 | a limit of `zero + one`: every arrangement, C(zero + one, zero) from Pascal's triangle |
| P4 | the limit one higher: no fewer |
| P5 | a limit of 1: 2 when the counts are equal, 1 when they differ by one, else 0 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, array sum 148272: checksum
510175053, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same cases, every
`combinations` of places for the ones, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the zero runs one too long never taken away | P1 638, P2 890, P5 1128, P6 638 |
| M2 | ★: the runs one too long taken from the wrong ending | P1 628, P2 856, P4 78, P5 1111, P6 628 |
| M3 | runs: the sliding sum keeps one length too many | P1 1031, P5 1947, P6 1031 |
| M4 | runs: equal run counts interleaved one way only | P1 1551, P3 2000, P5 345, P6 1551 |
| M5 | memo: the run may not reach the limit | P1 1813, P3 2000, P5 889, P6 1813 |
| M6 | memo: the memo keyed without the last bit | P1 1675, P2 1335, P3 1907, P5 544, P6 1675 |
| M7 | length: a run stopped one short of the limit | P1 974, P6 974 |
| M8 | length: a 0 after a 1 run never placed | P1 1813, P3 2000, P5 889, P6 1813 |
| M9 | solution: the ones-only start missed | P1 1684, P2 1468, P3 2000, P5 615, P6 1684 |
| M10 | solution: the run limit off by one | P1 592, P2 635, P5 1072, P6 592 |

## Benchmarks

The bench runs the ★ arm on 200 zeros and 200 ones, the constraints'
largest, at every limit from 1 to 200, in all five languages, every
answer folded into the checksum. Every implementation prints `200 zeros
and 200 ones at limits 1 to 200: checksum 784605316`.

BENCHTAB

## Verification

All five arms print the same output as `stable.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm first typed its table `Vec[Vec[[i64; 2]]]`; `karac check`
refuses Rust's array type with E0001 and names `Array[T, N]`, and
`karac fix` rewrote it as `Vec[Vec[Array[i64, 2]]]`. The runs arm, as
first written, walked the zeros' run counts up to `zero` and read the
ones' table at a row it does not have when `zero` is more than `one + 1`;
`karac run` stopped it with an index out of bounds, and the walk was cut
to `zero.min(one + 1)` runs by hand. The memo and length arms and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 10 fixes; a second run found nothing left. `struct
Solution {}` was added; the `as usize` casts became `as i64`;
`vec![vec![vec![0i64; 2]; one + 1]; zero + 1]` became `Vec.filled(zero +
1, Vec.filled(one + 1, Vec.filled(2, 0)))`; and in the glue
`Solution::` became `Solution.` and the `as i64` on the result was
dropped. The `MOD` const, `1_000_000_007` and the `as i32` on the
result were kept as written.
