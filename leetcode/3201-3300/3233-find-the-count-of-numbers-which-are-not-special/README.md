# 3233. Find the Count of Numbers Which Are Not Special

You are given 2 **positive** integers `l` and `r`. For any number `x`,
all positive divisors of `x` except `x` are called the proper divisors
of `x`. A number is called **special** if it has exactly 2 proper
divisors. For example, the number 4 is special because it has proper
divisors 1 and 2, and the number 6 is not special because it has proper
divisors 1, 2, and 3. Return the count of numbers in the range
`[l, r]` that are **not** special.

```
l = 5, r = 7   ->  3
l = 4, r = 16  ->  11
```

**Constraints:** `1 <= l <= r <= 10^9`.

## Approaches

A number with exactly two proper divisors is the square of a prime: 1
and the prime. So the answer is the size of the range less the primes
`p` with `l <= p * p <= r`, which all lie at or below the square root
of `r`, at most 31622.

| file | mechanism |
|---|---|
| `special.kara` ★ | a sieve of Eratosthenes up to the root of `r`, found through `(x as f64).sqrt()` and then nudged to the exact integer root; each prime whose square reaches `l` counts. O(sqrt(r) log log r) |
| `special_linear.kara` | a linear sieve, each composite crossed out once by its smallest prime factor, the root found bit by bit; the primes in range are the tail of the list from `partition_point`. O(sqrt(r)) |
| `special_trial.kara` | every root from that of `l`, rounded up, to that of `r` tested by trial division by 2 and the odd numbers. O(r^(3/4)) |
| `special_segment.kara` | a segmented sieve: only the window of roots is sieved, by the primes up to its own root from a small sieve. O(sqrt(r) log log r) |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(r as f64).sqrt() as usize`, a `vec![true; m + 1]` sieve, and `.ceil()` for the lower root; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (the single number 1, a prime's square alone, the square of 31607,
the largest prime below the root of 10^9, alone, and the whole range of
the constraints); three ranges at the top of the constraints (the last
million below 10^9, and the ranges ending at 10^9 from 10^8 and from 9
* 10^8); then 3000 random ranges with `l` up to 10^6 and lengths up to
10^6, folded into a checksum. `special.py` mirrors the ★ arm, with
`math.isqrt` for the root, and its output is byte-identical.

```
[3, 11, 1, 0, 0, 999996599]
[1000000, 899997829, 99999845]
3000 random ranges: 137268 special numbers, checksum 627190073
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every number in the range has its proper divisors
counted by trying every `d` from 1 to `x - 1`, and it is special when
there are exactly two. It draws 2000 random ranges with `r` up to 200
and up to 30 numbers long, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the range cut in two at its middle: the two counts add up |
| P3 | one more number at the top: the count grows by 0 or 1, and by 0 exactly when that number is special |
| P4 | the count from 1 to `r` less the count from 1 to `l - 1`: the same |
| P5 | between 0 and the size of the range, and the whole range when it holds no square |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 ranges, count sum 30755: checksum
986626163, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same ranges gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a prime square at l itself left out | P1 61, P2 65, P4 61, P6 61 |
| M2 | ★: the root itself never crossed out | P1 809, P2 203, P3 81, P4 845, P6 809 |
| M3 | linear: a composite skipped at its smallest factor | P1 310, P3 18, P6 310 |
| M4 | linear: the first root taken from l, not l - 1 | P1 61, P2 65, P4 61, P6 61 |
| M5 | trial: a square of a prime taken for a prime | P1 181, P3 9, P6 181 |
| M6 | trial: the first root one too far | P1 61, P2 65, P4 61, P6 61 |
| M7 | segment: a base prime crossed out of the window | P1 28, P2 24, P3 2, P4 282, P6 28 |
| M8 | segment: 1 taken for a prime | P1 12, P6 12 |
| M9 | solution: the first root rounded down | P1 740, P2 744, P4 740, P5 237, P6 740 |
| M10 | solution: 1 left marked prime | P1 12, P6 12 |

## Benchmarks

The bench runs the ★ arm on 40 ranges with both ends drawn up to 10^9,
the constraints' most, all drawn before any is answered, each answered
70 rounds over, in all five languages. Every implementation prints `40
ranges, 70 rounds: count sum 815741577140, checksum 754467317`. The C
mirror finds the root bit by bit rather than through `sqrt`, since
`bench.sh` compiles it with `clang -O3` alone and that does not link
libm on Linux; the root is found once per range and the sieve is the
work.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: `(x as f64).sqrt() as i64`, a
`Vec[bool]` sieve, `partition_point` with a closure, a `break` out of a
`for` over `primes.iter()`, and a `filter` and `count` over an inclusive
range. One was wrong as I first wrote it, not for any compiler reason:
the linear arm returned the count of special numbers instead of the
rest, and was put right before anything else ran.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 7 fixes; a second run found nothing left. `struct Solution {}`
was added; `vec![true; m + 1]` became `Vec.filled(m + 1, true)`; the two
`as usize` on the float roots became `as i64`; `let mut cnt = 0` was
given its type, `cnt: i32`; and in the glue `Solution::` became
`Solution.` and the `as i64` on the result was dropped.
`.sqrt().ceil()`, `while j <= m` and `r - l + 1 - cnt` passed as
written.
