# 2927. Distribute Candies Among Children III

You are given two positive integers `n` and `limit`.

Return *the **total number** of ways to distribute* `n` *candies among*
`3` *children such that no child gets more than* `limit` *candies.*

```
n = 5, limit = 2  ->  3    ((1, 2, 2), (2, 1, 2), (2, 2, 1))
n = 3, limit = 3  ->  10
```

**Constraints:** `1 <= n <= 10^8`; `1 <= limit <= 10^8`.

At these sizes even one pass over the first child's share is 10^8
steps, so every arm here counts in closed form. Katas 2928 and 2929 are
the same problem at `n <= 50` and `n <= 10^6`, and there the loops get
their turn.

## Approaches

| file | mechanism |
|---|---|
| `candies.kara` ★ | inclusion and exclusion: with no limit the candies go in `C(n + 2, 2)` ways, a child over the limit holds `limit + 1` plus a free share, so `k` named children over it leave `C(n - k(limit + 1) + 2, 2)`; the answer is the alternating sum over `k` with `C(3, k)`. O(1) |
| `candies_pieces.kara` | the first child's share swept as a sum: the other two split `s` candies in `min(s, 2 limit - s) + 1` ways, which rises to `limit` and falls after, so the sum is two arithmetic series in closed form. O(1) |
| `candies_regions.kara` | by region of `n`, an `enum` with a payload: giving each child `limit - x` in place of `x` maps `n` onto `3 limit - n`, so a count past the middle recurses on its mirror; up to `limit` it is `C(n + 2, 2)`, from there to the middle at most one child can go over. O(1) |
| `candies_general.kara` | the inclusion and exclusion for any number of children, called with 3, its binomials built one factor at a time, each partial product a binomial and so divided exactly. O(k^2) |
| `candies_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i32` arguments widened to `i64`, a closure for `C(x + 2, 2)` that is 0 below zero, the four terms written out, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^8
candies with a limit of 10^8, LeetCode's most, of 1 and of 33333334;
then a count of the cases with no way and a checksum over 20000 random
cases with candies and a limit each up to a bound of 10, 1000 or 10^8.
`candies.py` mirrors the ★ arm and its output is byte-identical.

```
3 10
5000000150000001 0 6
20000 random cases: 2987 with no way, checksum 46399835
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every share of the first two children tried, the third
taking the rest, counted where all three are within the limit. It draws
1800 random cases of 1 to 40 candies with a limit of 1 to 20, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | a limit of at least `n`: `C(n + 2, 2)`, the count with no limit |
| P3 | `n` and `3 limit - n` give the same answer |
| P4 | the limit raised by one: no fewer ways |
| P5 | the answers for every `n` from 0 to `3 limit` add up to `(limit + 1)^3` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases, 565 with no way: checksum
815383632, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python count over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: three children over the limit never counted | P1 512, P4 478, P6 512 |
| M2 | ★: C(rest + 1, 2) for the free ways | P1 1236, P2 1800, P3 1211, P5 1800, P6 1236 |
| M3 | pieces: the other two's least share one short | P1 757, P3 1211, P5 1800, P6 757 |
| M4 | pieces: the falling series ends one early | P1 735, P3 826, P5 1800, P6 735 |
| M5 | regions: the mirror one place off | P1 539, P3 1211, P5 1800, P6 539 |
| M6 | regions: two children over the limit, not three | P1 409, P5 1697, P6 409 |
| M7 | general: the binomial one factor short | P1 1789, P2 1800, P3 750, P4 372, P5 1800, P6 1789 |
| M8 | general: a free share among k children, not k - 1 | P1 1768, P2 1763, P3 1211, P5 1800, P6 1768 |
| M9 | solution: the last term added | P1 512, P4 512, P6 512 |
| M10 | solution: no candies left counted as no way | P1 124, P3 193, P4 1, P5 1800, P6 124 |

## Benchmarks

The answer takes a handful of operations, so the bench asks many
times: 200000 cases of candies and a limit each up to 10^8, half with
the limit within 500 of a third of the candies so that every term
counts, all drawn first, then each answered 50 times by the ★ arm in all
five languages. Every implementation prints `200000 cases, 50 rounds:
checksum 550613927`.

BENCHTAB

## Verification

All five arms print the same output as `candies.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written.

LeetCode's Rust template took 3 `karac fix` edits, the wrapper
included: `struct Solution {}` came for the `impl`, the closure's `->
i64` return type was dropped, and `Solution::` took `.`. The
`(n as i64, limit as i64)` widening in a tuple stayed: unlike the
widenings in katas 2926 and 2921, the check did not call it lossless.
