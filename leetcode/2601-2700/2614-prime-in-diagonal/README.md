# 2614. Prime In Diagonal

You are given a 0-indexed two-dimensional integer array `nums`. Return
the largest prime number that lies on at least one of the diagonals of
`nums`, or 0 if no prime is on either diagonal. A number is prime if
it is greater than 1 and has no positive integer divisors other than 1
and itself. The diagonals are the cells `nums[i][i]` and
`nums[i][nums.length - i - 1]`.

```
nums = [[1,2,3],[5,6,7],[9,10,11]]   ->  11
nums = [[1,2,3],[5,17,7],[9,11,10]]  ->  17
```

**Constraints:** `1 <= nums.length <= 300`; `nums` is square;
`1 <= nums[i][j] <= 4 * 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `prime.kara` ★ | each number on either diagonal is tested by trial division up to its square root, and the largest prime is kept. O(n sqrt(m)) for numbers up to m |
| `prime_sieve.kara` | the largest diagonal number bounds a sieve of Eratosthenes, and the diagonals are read against it. O(m log log m) |
| `prime_naive.kara` | a number is prime when it has exactly two divisors, counted over every number from 1 to itself, and every cell is visited and kept when it lies on a diagonal. O(n^2 + n m) |
| `prime_rec.kara` | recursion: trial division is a recursion over the divisors while d * d <= x, and the diagonals are walked by a recursion over the rows. Depth: sqrt(m), and n |
| `prime_iter.kara` | iterators: `flat_map` reads both diagonals, `filter` keeps the primes, tested with `take_while` and `all` over the divisors, and `max` takes the largest |
| `prime_solution.kara` | LeetCode's Rust template: `Vec<Vec<i32>>` in, `i32` out, a nested `fn is_prime(x: i32)` with a `while i * i <= x` loop, `usize` rows and `std::cmp::max`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one 1, one prime, a prime off both diagonals, and a 4 by 4 grid
whose primes sit on the anti-diagonal), then 2000 random grids of 1 to
6 rows of numbers up to 100 and 3 of 300 rows of numbers up to 20000,
as a total of the answers and a checksum. `prime.py` mirrors the ★ arm
and its output is byte-identical. The mirror was checked against a
brute force that counts every number's divisors and visits every cell,
on 5000 random grids of 1 to 7 rows of numbers up to 300, and the two
agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<Vec<i32>>` twice, a nested `fn is_prime` in
the method's body, `std::cmp::max` twice, `struct Solution;`, a
`|&x|` closure and a `Solution::` call. `check` reports 8 errors and
`karac fix` carries the arm in one call, reporting 14 edits. The nested
`fn` moves to the top level, as Kāra has no nested items and it
captures nothing; `std::cmp::max` loses its path; the generic brackets,
the struct and the `::` path take Kāra's spelling; the `&` leaves the
closure, and the adapter's `as i64` goes, as the `i32` result widens.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every cell, kept when it lies on a diagonal and its number is
greater than 1 with no divisor but 1 and itself, tried from 2 to one
less than the number, and the largest kept, or 0. It checks 400 random
grids of 1 to 6 rows of numbers up to 60, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the grid transposed: the same answer |
| P3 | the rows in reverse order: the same answer |
| P4 | every cell off both diagonals set to 61, a prime above them all: the same answer |
| P5 | every prime on a diagonal replaced by 1: 0 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 grids, total 11068: checksum 875839670,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python mirror. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: the anti-diagonal never read | P1 137, P3 261, P6 137 |
| M5 | ★: the first prime kept, not the largest | P1 130, P2 108, P3 202, P6 130 |
| M6 | ★: trial division by odd numbers only | P1 179, P5 307, P6 179 |
| M7 | sieve: every other multiple struck | P1 190, P5 286, P6 190 |
| M8 | sieve: the first diagonal number skipped | P1 30, P3 65, P6 30 |
| M9 | sieve: primes up to the root only struck | P1 19, P5 26, P6 19 |
| M12 | naive: the number itself not counted a divisor | P1 330, P5 140, P6 330 |
| M14 | naive: the anti-diagonal one column off | P1 167, P3 271, P4 263, P5 160, P6 167 |
| M15 | naive: every cell read | P1 139, P4 263, P5 248, P6 139 |
| M17 | rec: the first row never read | P1 100, P2 96, P3 151, P6 100 |
| M19 | rec: 2 not counted a prime | P1 6, P6 6 |
| M20 | rec: the rows below ignored | P1 205, P2 150, P3 232, P6 205 |
| M23 | iter: the divisors stopped one early | P1 59, P5 140, P6 59 |
| M25 | iter: the last row never read | P1 93, P2 96, P3 151, P6 93 |
| M26 | iter: the composites kept | P1 400, P5 400, P6 400 |
| M29 | solution: the last prime found kept | P1 68, P2 56, P3 134, P6 68 |
| M31 | solution: the main diagonal tested, the anti-diagonal kept | P1 178, P2 130, P3 232, P6 178 |

P1 and P6 kill all seventeen, P3 nine, P5 eight, P2 six and P4 two.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as another edit, because the same
slip fails alike in every arm: 1 counted a prime, in five ways (M1,
M10, M13, M22, M27, which no kept edit matches); squares left prime or
the divisors stopped one early (M2, M21, as M23); the anti-diagonal one
column off (M4, as M14); the anti-diagonal never read (M11, M28, as
M3); the smallest prime kept (M16, M24); and divisors tried from 3
(M18, M30), which leaves every power of 2 prime.

Two edits to the sieve arm were replaced before the final run because
they survived it by changing nothing: the multiples struck from 2p
rather than p * p (the ones below p * p are struck by smaller primes
already), and a sieve one longer than the largest number. Their places
went to M7 and M8.

## Verification

Every arm prints the same output as `prime.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing
on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.31 to 0.93 s under every lane (compile included where there is one),
and the differential 0.59 to 0.76 s.

## Benchmarks

The bench builds a 300 by 300 grid of numbers up to 4000000 once from
its own generator, then makes 5000 passes, each giving a diagonal cell
of 10 rows the generator picks a new number and asking for the largest
diagonal prime, and folds every answer plus the pass into the checksum.
It uses the ★ arm's trial division in all five languages, the grid one
array in C and nested vectors or lists in the rest. Every implementation
prints `5000 passes over a 300 by 300 grid: checksum 727456805`, under
both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
