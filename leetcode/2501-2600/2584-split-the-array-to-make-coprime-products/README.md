# 2584. Split the Array to Make Coprime Products

You are given a 0-indexed integer array `nums` of length `n`. A split at
an index `i` where `0 <= i <= n - 2` is called valid if the product of
the first `i + 1` elements and the product of the remaining elements are
coprime. Return the smallest index `i` at which the array can be split
validly, or `-1` if there is no such split. Two values are coprime if
their greatest common divisor is 1.

```
nums = [4,7,8,15,3,5]  ->  2
nums = [4,7,15,8,3,5]  ->  -1
```

**Constraints:** `1 <= n <= 10^4`; `1 <= nums[i] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `split.kara` ★ | the two products are coprime exactly when no prime divides a number on each side: each number factored by trial division, the last place of each prime kept in a `Map`, and a sweep from the left carrying the furthest last place of any prime seen so far; the first cut the sweep stands on that place is the split. O(n sqrt(max)) |
| `split_sieve.kara` | the smallest prime factor of every value up to the largest sieved once, each number factored by it, and the first and last place of each prime kept; a prime rules out every cut from its first place to just before its last, marked on a difference array, and the first cut left unmarked is the split. O(max log log max + n log max) |
| `split_naive.kara` | every pair of numbers compared: a pair whose gcd is above 1 rules out every cut between them, marked on a difference array. O(n^2 log max) |
| `split_rec.kara` | recursion: a number's distinct primes found by a recursive trial division, and the sweep written as a recursion over the cut carrying the furthest last place so far. n deep |
| `split_iter.kara` | iterators: each number's primes `filter`ed from the divisors that `take_while` their square fits, the last places `fold`ed into a `Map`, and the split found with `position` over the cuts, its closure carrying the furthest last place. O(n sqrt(max)) |
| `split_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `i32` out; each number's primes found by trial division into a `vec![vec![]; n]`, the last places in a `HashMap<i32, usize>`, and the sweep over `usize` cuts; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more, then 2000 random arrays of 2 to 12 values to 30, and 20 arrays of
2 to 300 values in which the value at place j is the product of two
primes drawn from the three below 1000 that start at the (j / 3)-th, so
that only nearby values share a factor and valid cuts fall all along
the array; each set as a total of the answers and a checksum. The
arrays stop at 300 values, short of the constraint's 10^4, so that the
naive arm's comparison of every pair finishes under the MIR
interpreter. `split.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against the two products
multiplied out at every cut, on 3000 random arrays of 2 to 9 values to
40, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `use std::collections::HashMap;`, `Vec<i32>`,
`HashMap<i32, usize>`, `HashMap::new`, `vec![vec![]; n]`, `(i, &v)` and
`&p` patterns, `for &p in &fs[i]`, `last[&p]`, `struct Solution;` and a
`Solution::` call. `check` reports 13 errors and `karac fix` carries the
arm in one call, reporting 24 edits: the `use` line goes; `HashMap`
becomes `Map`, its `usize` value `i64`; the generic brackets and `::`
paths take Kāra's spelling; `vec![vec![]; n]` becomes
`Vec.filled(n, Vec.new())`; the `&` patterns go and `&fs[i]` becomes
`ref fs[i]`; the `&` on the map index goes; the divisor `d` is given
the type `i32` it had; the struct gets its braces; and the wrapper's
`as i64` widening goes. The `i as i32` return stands. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: at each cut from the left, the product of the values up to it
and the product of the rest multiplied out, and the first cut whose two
products have a gcd of 1. It checks 400 random arrays of 2 to 8 values
to 30, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every value squared: the same answer |
| P3 | a 1 put on at the end: the same answer, or the cut before the 1 when there was none |
| P4 | every value times 31: -1 |
| P5 | the values after the answer reversed, or all of them when there is none: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total -6: checksum 121939517,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: the first place of a prime kept | P1 250, P4 400, P6 250 |
| M4 | ★: the reach the latest prime's last place | P1 220, P5 11, P6 220 |
| M6 | ★: the reach starting at 1 | P1 150, P5 49, P6 150 |
| M8 | sieve: the cut at a prime's last place ruled out | P1 198, P3 359, P5 15, P6 198 |
| M10 | sieve: one open prime let through | P1 220, P4 210, P6 220 |
| M11 | sieve: the sweep starting at cut 1 | P1 350, P3 67, P4 248, P5 60, P6 350 |
| M12 | naive: a gcd of 2 let through | P1 101, P2 101, P6 101 |
| M13 | naive: neighbours never compared | P1 41, P4 57, P5 17, P6 41 |
| M15 | naive: a gcd with 1 read as the other number | P1 210, P3 400, P6 210 |
| M17 | rec: a prime's square taken as prime | P1 49, P2 62, P6 49 |
| M18 | rec: the trial divisor stepping by 2 | P1 78, P2 21, P4 272, P6 78 |
| M19 | rec: one power of a prime divided out | P1 12, P2 12, P4 46, P6 12 |
| M22 | iter: a prime's square kept whole | P1 49, P2 89, P6 49 |
| M23 | iter: the prime left over dropped | P1 80, P2 80, P4 210, P6 80 |
| M25 | iter: the reach not carried | P1 165, P5 7, P6 165 |
| M28 | solution: each last place one early | P1 250, P4 400, P5 74, P6 250 |
| M29 | solution: the cut after the answer returned | P1 210, P3 190, P6 210 |

P1 and P6 kill all seventeen, P4 eight, P5 seven, P2 six and P3 four.
P2 catches the factoring edits, since squaring a value changes which
trial divisors reach it, and P3 the edits that misplace the end of the
sweep or the cut returned.

All thirty-one first edits were killed, so none was replaced. None
crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Seven fail exactly as a kept
edit: a prime's square kept whole in the ★ and template arms (M1, M27,
as M17); the first place of a prime kept, or overwritten, in the ★,
sieve, rec and iter arms and the naive arm's first value never compared
(M9, M16, M21, M24, as M3); and the naive arm's pair rule ending a cut
early (M14, as M28). Seven fail alike in groups or alone, none as a
kept edit: the prime left over dropped in the ★ and template arms (M2,
M30); the last cut swept or tried too in the ★, rec and template arms
(M5, M20, M31); the sieve stopping short of a square (M7); and the iter
arm's no cut giving 0 (M26).

## Verification

Every arm prints the same output as `split.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 1.0 s, except the sieve arm at 1.9 s,
and the differential 1.3 s; under `karac __mir-llvm-asan` (compile
included) the arms take 0.5 to 0.8 s and the differential 0.9 s.

## Benchmarks

The bench builds 4 arrays of 10000 values to 10^6 once from its own
generator, then makes 20 passes. Each pass sets one value of every
array (picked by the generator) to a new one, then asks every array,
starting at an offset the checksum so far picks, and folds each answer
plus the pass into the checksum. Random values that large nearly always
share a small prime between the two ends, so the answers are -1 and the
work is the factoring and the map of last places. The bench uses the ★
arm in all five languages: Rust with a `HashMap`, Go with a `map`,
Python with a `dict`, and C, which has no map, with an open-addressed
table and each number's primes in a fixed row. Every implementation
prints `20 passes over 4 arrays of 10000 values to 10^6: checksum
944040686`.

BENCHTAB
