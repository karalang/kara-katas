# 2579. Count Total Number of Colored Cells

There is an infinite grid of uncolored unit cells. Given a positive
integer `n`, run this routine for `n` minutes: in the first minute,
color any one cell; every minute after that, color every uncolored cell
that touches a colored cell. Return the number of colored cells at the
end of the `n`-th minute.

```
n = 1  ->  1
n = 2  ->  5
```

**Constraints:** `1 <= n <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `cells.kara` ★ | after n minutes the colored cells are those within n - 1 steps of the first, a diamond whose rows hold 1, 3, ..., 2n - 1, ..., 3, 1 cells: n^2 + (n - 1)^2, or 2n(n - 1) + 1. O(1) |
| `cells_sum.kara` | minute by minute: the k-th minute after the first colors the 4k cells at distance k, so 4k is added for each k from 1 to n - 1. O(n) |
| `cells_naive.kara` | every cell of the square around the first one looked at: a cell is colored when its row and column offsets sum, in absolute value, to less than n. O(n^2) |
| `cells_rec.kara` | recursion: the cells after n minutes are those after n - 1 and the ring of 4(n - 1) the last minute adds, down to the one cell after the first minute. n deep |
| `cells_iter.kara` | iterators: the diamond's rows, `1..=n` and back down, each `map`ped to its width `2k - 1` and `sum`med, the middle row counted once. O(n) |
| `cells_solution.kara` | LeetCode's Rust template: `n` widened with `as i64` before the product, which overflows an `i32` from n = 32769, and the closed form; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, then 2000 random values of n to 100 and 20 to 1000, each set as a
total of the counts and a checksum. The values stop at 1000, well short
of the constraint's 10^5, so that the naive arm's O(n^2) count finishes
under the MIR interpreter. `cells.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against a simulation of the
coloring, minute by minute, for every n from 1 to 79, and the two
agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `struct Solution;` and a `Solution::` call. `check`
reports 2 errors and `karac fix` carries the arm in one call, reporting
2 edits: the struct gets its braces and the path is written with `.`.
The `n as i64` widening stands, since it changes the type the product
is taken in. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a grid of 2n - 1 by 2n - 1 with the middle cell colored, then
n - 1 minutes, each coloring every uncolored cell next to a colored
one, and the colored cells counted. It checks 400 random values of n
from 1 to 25, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | one more minute: 4n more cells |
| P3 | the count is odd |
| P4 | the count is n^2 + (n - 1)^2 |
| P5 | the count lies between the two crossing diagonals, 4n - 3, and the square around them, (2n - 1)^2 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 values of n, total 171344: checksum
668470410, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
checked against a Python simulation of the coloring. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: twice the square of n | P1 400, P2 400, P4 400, P5 16, P6 400 |
| M5 | ★: an odd n one short | P1 210, P2 400, P3 210, P4 210, P5 16, P6 210 |
| M6 | ★: an even n two over | P1 190, P2 400, P4 190, P6 190 |
| M7 | sum: the last ring left out | P1 384, P2 400, P4 384, P5 33, P6 384 |
| M8 | sum: each ring one cell more | P1 384, P2 400, P3 190, P4 384, P6 384 |
| M11 | sum: one ring too many | P1 400, P2 400, P4 400, P5 25, P6 400 |
| M14 | naive: the last column left out | P1 400, P3 400, P4 400, P5 25, P6 400 |
| M15 | naive: only the upper half | P1 384, P2 400, P3 190, P4 384, P5 9, P6 384 |
| M16 | naive: the four corners counted | P1 384, P2 16, P4 384, P6 384 |
| M18 | rec: each ring one step wider | P1 384, P2 400, P4 384, P6 384 |
| M19 | rec: two minutes taken as one | P1 384, P2 16, P4 384, P5 9, P6 384 |
| M21 | rec: the rings growing as squares | P1 375, P2 384, P4 375, P5 351, P6 375 |
| M22 | iter: the middle row left out | P1 400, P2 400, P3 400, P4 400, P5 49, P6 400 |
| M23 | iter: the middle row counted twice | P1 400, P2 400, P3 400, P4 400, P5 16, P6 400 |
| M26 | iter: the lower rows half as wide | P1 375, P2 384, P3 208, P4 375, P6 375 |
| M28 | solution: a minute too few | P1 400, P2 400, P3 16, P4 400, P5 49, P6 400 |
| M31 | solution: the rings from one step in | P1 384, P2 400, P4 384, P5 9, P6 384 |

P1, P4 and P6 kill all seventeen, P2 sixteen, P5 twelve and P3 eight.
P4 is the closed form itself, so every wrong count fails it; the other
properties say how it is wrong.

All thirty-one first edits were killed. Two were replaced only so that
the kept set could be distinct: the ★ arm's whole square and the naive
arm's left half measured unsigned failed exactly as the rec arm's each
ring one step wider, and between them the naive and rec arms had too
few distinct failures to keep three each. The ★ arm's even n two over
and the naive arm's four corners counted took their places. None
crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. All fourteen fail exactly as
a kept edit: the first cell not counted in the ★, sum and template arms
and the rec arm's base case empty (M1, M9, M27, M17, as M14); the ★
arm's minute too many and the template's n widened one high (M2, M30,
as M11); half the rings in the ★ and template arms and the sum arm's
half of each ring (M4, M29, M10, as M7); the naive arm's edge of the
diamond taken in and its square instead of the diamond (M12, M13, as
M18); the rec arm's ring one cell short (M20, as M15); the iter arm's
upper rows two wider (M24, as M3); and its upper half twice (M25, as
M23).

## Verification

Every arm prints the same output as `cells.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.3 s, except the naive arm at 25 s,
and the differential 16 s, most of it the literal simulation and the
naive arm; under `karac __mir-llvm-asan` (compile included) the arms
take 0.3 to 0.4 s, the naive arm 1.8 s and the differential 2.4 s.

## Benchmarks

The bench draws 20,000,000 values of n from 1 to 10^5 from its own
generator and answers each as it is drawn, folding each answer into the
checksum. The bench uses the ★ arm in all five languages, so it
measures the generator and the checked arithmetic around an O(1)
answer more than the answer itself. Every implementation prints
`20000000 values of n to 10^5: checksum 272444086`.

BENCHTAB
