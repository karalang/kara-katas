# 1952. Three Divisors

Given an integer `n`, return `true` if `n` has exactly three positive
divisors. Otherwise, return `false`. An integer `m` is a divisor of `n`
if there exists an integer `k` such that `n = k * m`.

```
n = 2  ->  false
n = 4  ->  true
```

**Constraints:** `1 <= n <= 10^4`.

The arms are `fn is_three(n: i64) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `is_three.kara` ★ | three divisors, `1`, `p` and `p^2`, make `n` the square of a prime: the root found by stepping up while its square fits, then tested prime by trial division. O(n^(1/2)) |
| `is_three_pairs.kara` | the divisors counted in pairs `d` and `n / d` up to the square root, a square's root counted once, the count stopping early past three. O(n^(1/2)) |
| `is_three_filter.kara` | every number from 1 to `n` tried as a divisor with `filter` and `count`, the statement's definition as it stands. O(n) |
| `is_three_sieve.kara` | the primes up to 100, the root of the largest `n`, sieved into an `Array[bool, 101]`, and `n` the square of one of them. O(1) for the bounded `n` |
| `is_three_solution.kara` | a Rust solution as LeetCode's Rust users write it (the divisors counted in pairs up to the square root), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`false
true`); seven edges, 1, with one divisor, 8, a cube, 9 and 49, squares
of primes, 36, the square of a composite, 9409, the square of 97, the
largest prime below 100, and 10^4, the square of 100 (`false false true
true false true false`); the constraints' most, every `n` from 1 to
10^4, the 25 with three divisors folded to a checksum (`the most: 25 of
1 to 10^4, checksum 354212360`); and 3000 random cases, half of them the
square of a number from 1 to 100 and half any `n` from 1 to 10^4 (`3000
random cases: checksum 437004655`). `is_three.py` mirrors the ★ arm, and
its output is byte-identical; Python's literal reading, every number up
to `n` tried as a divisor, agrees with it on every `n` from 1 to 10^4.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 2 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added, and the adapter's
`Solution::is_three` to `Solution.is_three`. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every number from 1 to `n` tried as a divisor, and a count of
three is `true`. It runs 2000 random cases drawn as the harness's random
ones are. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a `true` answer is the square of a number above 1 |
| P3 | no two numbers within 4 of each other both have three divisors, as the squares of primes are 4, 9, 25 and on |
| P4 | the numbers from 1 to `n`, at most 50, with three divisors are as many as the primes whose squares are among them |
| P5 | a `true` answer's root has no divisor between 1 and itself |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 465570452,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: 1 let through as the square of a prime | P1 18, P2 18, P3 18, P4 2000, P6 72 |
| M2 | ★: a root's own square root left untried as a divisor | P1 29, P4 1956, P5 29, P6 116 |
| M3 | pairs: a square's root counted twice | P1 254, P4 1982, P6 254 |
| M4 | pairs: the count started past 1 | P1 283, P4 1982, P5 29, P6 283 |
| M5 | filter: `n` itself not tried | P1 511, P2 257, P3 190, P4 1972, P6 511 |
| M6 | filter: three or more divisors taken as three | P1 1601, P2 855, P3 1843, P4 1967, P5 746, P6 1601 |
| M7 | sieve: the sieve stopped below 5 | P1 68, P5 68, P6 68 |
| M8 | sieve: each prime marked composite itself | P1 49, P4 1982, P6 49 |
| M9 | solution: two divisors taken as three | P1 381, P2 127, P3 49, P4 1982, P6 381 |
| M10 | solution: each pair of divisors counted once | P1 370, P2 87, P3 42, P4 1970, P5 29, P6 370 |

## Benchmarks

The bench makes 3 · 10^6 calls of the ★ arm, each on the `n` the
checksum so far picks, half of them the square of a number from 1 to 100
and half any `n` from 1 to 10^4. Every implementation steps the root up
and tries divisors the same way. Every implementation prints `3000000
calls: checksum 361072820`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.18 s against Rust's 0.19 s (0.23 s with
overflow checks on), C's 0.17 s and Go's 0.20 s; Python takes 10.9 s.
