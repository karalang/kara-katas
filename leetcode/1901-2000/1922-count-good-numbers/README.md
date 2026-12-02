# 1922. Count Good Numbers

A digit string is good if the digits (0-indexed) at even indices are
even and the digits at odd indices are prime (`2`, `3`, `5`, or `7`).
For example, `"2582"` is good because the digits (`2` and `8`) at even
positions are even and the digits (`5` and `2`) at odd positions are
prime. However, `"3245"` is not good because `3` is at an even index but
is not even. Given an integer `n`, return the total number of good digit
strings of length `n`. Since the answer may be large, return it modulo
`10^9 + 7`. A digit string is a string consisting of digits `0` through
`9` that may contain leading zeros.

```
n = 1   ->  5          "0", "2", "4", "6", "8"
n = 4   ->  400
n = 50  ->  564908303
```

**Constraints:** `1 <= n <= 10^15`.

The arms are `fn count_good_numbers(n: i64) -> i64`. Each place is
independent of the others: an even place takes any of 5 digits and an
odd place any of 4, so the count is `5^ceil(n / 2) * 4^floor(n / 2)`.

## Approaches

| file | mechanism |
|---|---|
| `count_good_numbers.kara` ★ | the `(n + 1) / 2` even places take any of the 5 even digits and the `n / 2` odd places any of the 4 prime digits, the two powers by squaring. O(log n) |
| `count_good_numbers_twenty.kara` | the places in pairs, an even place and the odd one after it, 20 ways a pair, and 5 more for a last even place when `n` is odd. O(log n) |
| `count_good_numbers_recursive.kara` | the powers by halving the exponent recursively. O(log n) |
| `count_good_numbers_decimal.kara` | the powers with the exponent read a decimal digit at a time from the left, `x^(10q + d) = (x^q)^10 * x^d`. O(log n) |
| `count_good_numbers_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `const MOD` and a `fn pow` declared inside the method), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`5 400
564908303`); four edges, two, three and ten places, and 14, the first
length whose count passes the modulus (`20 100 3200000 279999993`); the
constraints' most, 10^15 places, one fewer, and 2^49 (`the most:
711414395 927853604 477248737`); and 3000 random lengths up to 10^15
(`3000 random cases: 1541 of an odd length, checksum 423232524`).
`count_good_numbers.py` mirrors the ★ arm, and its output is
byte-identical; Python's count of every digit string agrees with it for
1 to 6 places. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm checks clean as first written. The harness
first folded its checksum with the ★ arm's own `MOD`, so the solution's
harness, whose `MOD` lives inside the method, needed one of its own; it
folds with the literal `1000000007` instead. The Rust solution takes 9
fixes by `karac fix`'s count, and its diff is: the `const MOD` and `fn
pow(mut b: i64, mut e: i64)` declared inside the method moved above it,
as Kāra has no nested items, with `let mut b = b; let mut e = e;` at the
function's start, as a parameter's mode is written in its type; `struct
Solution {}` added; and in the harness, `Solution::` to `Solution.` and
the answer's `as i64` dropped. While the harness still had a top-level
`MOD`, `karac fix` left the nested `fn` where it was, as moving it out
would bind its `MOD` to that one. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: up to 4 places every digit string tried, and beyond, each
place's allowed digits counted, the evens at an even place and the
primes, found by trial division, at an odd one, and the counts
multiplied. It runs 2000 random cases, each a length from 1 to 3000,
read literally, and a length up to 10^15 - 2. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | two more places, an even and an odd one, give 20 times as many, at both lengths |
| P3 | an even number of places put ahead multiplies the counts, as every later place keeps its parity |
| P4 | twice the places give the square, with one even place's 5 traded for an odd place's 4 when `n` is odd |
| P5 | never 0 nor past the modulus, at both lengths, as the modulus is a prime and neither 4 nor 5 |
| P6 | the ★ arm's answer, at both lengths |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 501700499, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the 5 even digits given to the odd places and the 4 primes to the even ones | P1 1024, P4 1024, P6 6192 |
| M2 | ★: the squaring multiplying in on the exponent's 0 bits, not its 1 bits | P1 2000, P2 2000, P3 2000, P4 2000, P6 8000 |
| M3 | twenty: a last even place taking 4 digits, not 5 | P1 1024, P4 1024, P6 1548 |
| M4 | twenty: an odd length's last place counted as a whole pair | P1 1024, P4 1024, P6 1548 |
| M5 | recursive: a power of 0 answering the base, not 1 | P1 2000, P2 15, P3 2000, P4 3, P6 2000 |
| M6 | recursive: one even place fewer | P1 2000, P3 2000, P4 2000, P6 2000 |
| M7 | decimal: each digit of the exponent raising the power so far to the 9th, not the 10th | P1 1991, P2 549, P3 1683, P4 1680, P6 2000 |
| M8 | decimal: each digit of the exponent read one less | P1 2000, P2 874, P3 1994, P4 2000, P6 2000 |
| M9 | solution: the squaring testing the exponent's 2 bit, not its 1 bit | P1 2000, P2 1894, P3 757, P4 975, P6 2000 |
| M10 | solution: one odd place more | P1 2000, P3 2000, P4 2000, P6 2000 |

## Benchmarks

The bench makes 1000000 calls of the ★ arm, each length up to 10^15
drawn from the checksum so far, so every call raises two powers of about
50 squarings each. It checks clean as first written. Every
implementation prints `1000000 calls: checksum 219317526`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.53 s against Rust's 0.53 s (0.55 s with overflow checks
on), C's 0.56 s and Go's 0.73 s; Python takes 15.8 s.
