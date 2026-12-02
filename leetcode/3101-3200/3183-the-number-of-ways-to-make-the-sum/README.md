# 3183. The Number of Ways to Make the Sum

You have an infinite number of coins with values 1, 2 and 6, and only
2 coins with value 4. Given an integer `n`, return the number of ways to
make the sum of `n` with the coins you have, modulo 10^9 + 7. The order
of the coins doesn't matter: `[2, 2, 1]` is the same as `[2, 1, 2]`.

```
n = 4   ->  4
n = 12  ->  22
n = 5   ->  4
```

**Constraints:** `1 <= n <= 10^5`.

## Approaches

The two 4s are alike, so they add 0, 4 or 8 in one way each, and the
rest is the classic count of multisets of 1s, 2s and 6s.

| file | mechanism |
|---|---|
| `ways.kara` ★ | the coin-change table for 1, 2 and 6, the coins taken one after another so that order never matters; the 4s add the ways for `n - 4` and `n - 8`. O(n) |
| `ways_count.kara` | with `k` 6s, the rest `m - 6 k` is 1s and 2s in `(m - 6 k) / 2 + 1` ways, summed over `k` for `m = n`, `n - 4` and `n - 8`. O(n) |
| `ways_fours.kara` | the table started from the sums the 4s make on their own, 0, 4 and 8, and the coins 1, 2 and 6 passed over it in turn. O(n) |
| `ways_formula.kara` | the count arm's sum in closed form: with `q = m / 6` and `r = m mod 6`, `3 q (q + 1) / 2 + (q + 1) (r / 2 + 1)`. O(1) |
| `ways_solution.kara` | a Rust solution as LeetCode's Rust users write it: the ★'s table as `f` over `&[1usize, 2, 6]`, then `if n >= 4` and `if n >= 8`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples and four
more (`n = 1`; `n = 8`, where both 4s fit; `n = 10^5` and `10^5 - 1`,
the constraints' largest, which need the modulus); then every `n` from
1 to 3000, folded into a checksum. `ways.py` mirrors the ★ arm, and its
output is byte-identical.

```
[4, 22, 4, 1, 11, 250024994, 249974994]
n from 1 to 3000: ways sum 126128243, checksum 293459850
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every count of 4s (0 to 2), of 6s and of 2s whose total
does not pass `n` is tried, the 1s making up the rest, and the multisets
are counted. It takes every `n` from 1 to 300 rather than a random draw.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | `n` one more: at least as many ways (a 1 added to each) |
| P3 | at least the `n / 2 + 1` ways of 1s and 2s alone |
| P4 | `n` six more (from 7 on): six more counts by the ways with no 6, of 1s and 2s alone for `n`, `n - 4` and `n - 8` |
| P5 | above 0 and below the modulus |
| P6 | each arm agrees with at least three of the other four |

The differential prints `300 sums, ways sum 1136575: checksum
842171176, 9000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same sums, the same triple loop,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only one 4 allowed | P1 293, P4 293, P6 293 |
| M2 | ★: no 6s | P1 295, P4 294, P6 295 |
| M3 | count: the 6s stepped by 4 | P1 297, P4 294, P6 297 |
| M4 | count: the all-1s way left out | P1 300, P3 5, P4 294, P5 1, P6 300 |
| M5 | fours: the second 4 never used | P1 293, P4 293, P6 293 |
| M6 | fours: the 6 passed over twice | P1 295, P4 294, P6 295 |
| M7 | formula: the 6s series one term short | P1 295, P4 294, P6 295 |
| M8 | formula: only one 4 allowed | P1 293, P4 293, P6 293 |
| M9 | solution: both 4s only above 8 | P1 1, P4 2, P6 1 |
| M10 | solution: the sum n itself never filled | P1 300, P3 9, P4 294, P5 3, P6 300 |

## Benchmarks

The bench runs the ★ arm on 240 sums from 90000 to 100000, near the
constraints' largest, all drawn before any is answered, in all five
languages. Every implementation prints `240 sums from 90000 to 100000:
ways sum 965699026, checksum 691751158`.

BENCHTAB

## Verification

All five arms print the same output as `ways.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 9 fixes; a second run found nothing left. `struct
Solution {}` was added; `n as usize` became `n as i64`; `vec![0i64; n +
1]` became `Vec.filled(n + 1, 0)`; `for &c in &[1usize, 2, 6]` became
`for c in [1, 2, 6]`; and in the glue `Solution::` became `Solution.`
and the `as i64` on the result was dropped. The local `const MOD: i64 =
1_000_000_007;` and the `ans as i32` and `n as i32` casts were kept as
written.
