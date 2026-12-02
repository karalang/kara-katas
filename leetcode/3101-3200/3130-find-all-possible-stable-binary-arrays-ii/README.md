# 3130. Find All Possible Stable Binary Arrays II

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

**Constraints:** `1 <= zero, one, limit <= 1000`.

## Approaches

The problem is #3129 with bounds five times larger, so the O(zero one
limit) arms of #3129 no longer fit; every arm here is O(zero one) or
better. The condition says no run of one bit is longer than `limit`.

| file | mechanism |
|---|---|
| `stable.kara` ★ | `ends[i][j][b]`, the stable arrays of `i` zeros and `j` ones ending in bit `b`, in a `Vec` of `Vec` of `Array[i64, 2]`: a bit put after any shorter array is stable unless it makes a run of `limit + 1`, and those are exactly the arrays that ended in the other bit just before that run, so they are taken away (#3129's ★ arm). O(zero one) |
| `stable_runs.kara` | by runs, with binomials: the zeros cut into `a` runs of 1 to `limit` number the sum over `j` of (-1)^j C(a, j) C(zero - j limit - 1, a - 1), by inclusion and exclusion over the runs that are too long; the ones likewise into `a - 1`, `a` or `a + 1` runs, two ways when equal. Factorials and inverse factorials in a `Binomials` struct. O(n^2 / limit) after O(n) set-up |
| `stable_prefix.kara` | the recurrence written as sums: an array ending in a run of `r` zeros follows one of `i - r` zeros ending in a 1, read from running column sums of that table, the ones likewise along rows; the empty array seeded as ending in either bit. O(zero one) |
| `stable_ring.kara` | the ★ recurrence keeping only `limit + 1` rows in a ring: the row a new row overwrites is the one the subtraction reads, so each cell is read before it is written. O(zero one) time, O(limit one) space |
| `stable_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `vec![vec![0i64; one + 1]; zero + 1]` tables, one per last bit, with `usize` indices, a local `MOD` const and `rem_euclid`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
zeros and 1000 ones, the constraints' largest, with limits 1, 37 and
1000; then 400 random cases of 1 to 30 zeros and ones and limits 1 to
30, folded into a checksum. `stable.py` mirrors the ★ arm, and its
output is byte-identical.

```
2 1 14
2 741234220 72475738
400 random cases: checksum 841631563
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

The differential prints `2000 cases, array sum 139493: checksum
576340060, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same cases, a search that
places one bit at a time and never lets a run pass `limit`, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the zero runs one too long never taken away | P1 607, P2 888, P5 1083, P6 607 |
| M2 | ★: the longest ones-only start never seeded | P1 1518, P2 692, P3 2000, P5 628, P6 1518 |
| M3 | runs: the too-long runs added back, not taken away | P1 1018, P4 1018, P5 1943, P6 1018 |
| M4 | runs: equal run counts interleaved one way only | P1 1554, P3 2000, P5 330, P6 1554 |
| M5 | prefix: a zero run of limit + 1 allowed | P1 591, P2 856, P5 988, P6 591 |
| M6 | prefix: the empty array never ends in a 0 | P1 1684, P2 1474, P3 2000, P5 628, P6 1684 |
| M7 | ring: the stale row never taken away | P1 607, P2 888, P5 1083, P6 607 |
| M8 | ring: the stale row read from the previous slot | P1 583, P2 707, P5 1048, P6 583 |
| M9 | solution: the ones-only start missed | P1 1684, P2 1474, P3 2000, P5 628, P6 1684 |
| M10 | solution: the one run limit off by one | P1 583, P2 625, P5 1062, P6 583 |

## Benchmarks

The bench runs the ★ arm on 1000 zeros and 1000 ones, the constraints'
largest, at the eight limits 1, 126, ..., 876, in all five languages,
every answer folded into the checksum. Every implementation prints
`1000 zeros and 1000 ones at 8 limits: checksum 877643120`.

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

The ★ arm is #3129's, unchanged. The ring arm and the differential
checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 12 fixes; a second run found nothing left. `struct
Solution {}` was added; the three `as usize` casts became `as i64`;
each `vec![vec![0i64; one + 1]; zero + 1]` became `Vec.filled(zero + 1,
Vec.filled(one + 1, 0))`; and in the glue `Solution::` became
`Solution.` and the `as i64` on the result was dropped. The local
`const MOD`, `1_000_000_007`, `rem_euclid` and the `as i32` on the
result were kept as written.
