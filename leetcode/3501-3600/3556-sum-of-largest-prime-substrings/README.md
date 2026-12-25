# 3556. Sum of Largest Prime Substrings

You are given a string `s` of digits.
Consider every substring of `s`,
interpreted as an integer with any
leading zeros ignored. Return the sum
of the three largest distinct prime
numbers that occur this way; if fewer
than three distinct primes occur, sum
all of them, and if none occur,
return 0.

```
s = "12234" -> 1469
s = "111" -> 11
```

In the first example the distinct
prime substring values are 1223, 223,
23, 3 and 2, and the three largest
sum to 1223 + 223 + 23 = 1469. In the
second the substrings are 1, 1, 1 and
11 (three times), so the only prime
is 11.

**Constraints:** `1 <= s.length <=
10`, `s` consists of digits. Each arm
is `fn sum_of_largest_primes(s: ref
String) -> i64` (the solution arm as
`Solution.sum_of_largest_primes`; the
brute arm as
`sum_of_largest_primes_brute`),
keeping LeetCode's own method name
(`sumOfLargestPrimes`) for the
question. There are at most 55
substrings, each value below 10^10,
so the answer is below 3 * 10^10 and
fits comfortably in an `i64`.

## Approaches

There are only 55 substrings, so the
whole problem is enumerating their
values, deduplicating, testing
primality, and summing the three
largest primes. The arms differ in
how each of those steps is done --
growing values into a `Set` with odd
trial division, collecting and sorting
with a sieve, and parsing literal
substring strings with a full divisor
scan -- so the differential can check
them against a Miller-Rabin oracle
that shares none of those mechanisms.
The one real trap is scale: a prime
substring can be near 10^10, so trial
division must stop at the square root
(10^5) and a sieve table up to the
largest substring value itself (up to
10^10 entries) is out of the question;
the sieve arm sieves the primes up to
the square root instead.

| file | mechanism |
|---|---|
| `sum_of_largest_primes.kara` ★ | enumerate substrings by growing the value digit by digit from each start (leading zeros contribute nothing), odd trial division up to the square root, distinct primes in a `Set[i64]`, then sort and sum the three largest via `iter().rev().take(3).sum()` |
| `sum_of_largest_primes_solution.kara` | the Solution template's arm: collect every substring value into a `Vec`, sort it, deduplicate by hand, sieve the primes up to the square root of the largest odd distinct value (an even candidate needs only the factor 2, so an all-even-digit string sieves nothing), then scan distinct values from largest down summing the first three that no sieved prime divides |
| `sum_of_largest_primes_brute.kara` | the statement literally: every substring is sliced out as a string and parsed with `i64.parse` (which ignores leading zeros), duplicates kept, then the largest distinct value is repeatedly extracted (every copy removed) and tested by trying every divisor from 2 to `x - 1`, stopping after three primes; a prime of value `x` costs `x - 2` divisor tests, so this arm is deliberately the slowest |
| `differential.kara` | the three arms against an independent oracle (substring strings parsed, values sorted and scanned largest-first with duplicates skipped, primality by deterministic Miller-Rabin with bases 2, 3, 5, 7, 11 and `i128` modular multiplication), fourteen more properties, and an exhaustive sweep of every string of length at most 4 over the digits {0, 1, 2, 3} |

Idiomatic probing notes. Probed and
working as written: `ch.to_digit(10)`
for digit conversion (it returns an
`Option[u32]`, so the star arm widens
with `as i64` after `unwrap_or(0)`);
`ch.is_ascii_digit()`; `Set[i64]` with
`insert`, `contains`, `len` and
`iter().collect()` into a `Vec` that
then `sort()`s; `Vec.dedup()` after
sorting (the solution arm still
deduplicates by hand, as its
mechanism); string slicing `s[i..j]`
and `s.substring(i, j)`, both giving
the same text; `i64.parse(s)` for
parsing a substring, including one
with leading zeros; `String.from_utf8`
over a `Vec[u8]` of digit bytes;
`(3..limit + 1).step_by(2)`; and
`i128` arithmetic for the oracle's
modular multiplication. Two gaps were
found exactly as probed: there is no
char subtraction, so `ch - '0'` fails
with `error[E0208]: type 'char' does
not implement trait Sub` (use
`to_digit(10)` or `ch as i64 - 48`
instead); and a string slice `s[i..j]`
has type `Str`, not `String`, so
passing it where a `ref String` is
expected fails with `error[E0200]:
expected 'ref String', found 'Str'`
until `.to_string()` copies it (the
harness prefixes need this, while
`i64.parse` accepts the slice
directly). The Rust-style
`s.parse::<i64>()` is also rejected:
Kāra names the target type first, as
`i64.parse(s)`.

All three arms print the same 3 lines:
the two examples above plus a lone 0
and a lone 1 (0, 0), a lone 2, `02`
(leading zero ignored, 2), `20` (2),
`101` (101, counted once), `222`
(only 2), `2357` (2357 + 23 + 7),
`0002` (2), `100` (0), ten 9s (0),
ten 1s (only 11), `1010101010` (only
101) and `9876543210` (76543 + 43 +
7), in order: `1469 11 0 0 2 2 2 101
2 2387 2 0 0 11 101 76593`; a big
case of every repeated digit and
every alternating digit-and-zero
pattern at length 10, every prefix of
`3141592653` and of `9876543210`, and
`2357` with up to six leading and up
to six trailing zeros, folding every
answer (`big case: checksum
555058427`); and 1000 random cases
from the LCG (seed `3556`: eight in
ten are length-10 strings of even
digits only, whose substrings are all
even so the only possible prime is 2,
keeping the brute arm's literal
divisor scan feasible at length 10,
and two in ten are uniform digit
strings of length 1..6) (`1000 random
cases: checksum 936349570`). Every
checksum folds as `check = (check *
131 + got % 1000000007 + 1) %
1000000007`. `sum_of_largest_primes.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: every substring string is
parsed, the values are sorted and
scanned from largest down with each
distinct value kept once, and
primality is deterministic
Miller-Rabin (bases 2, 3, 5, 7, 11,
exact below 2.15 * 10^12, so exact
for every substring of a length-10
string) with `i128` modular
multiplication. No `Set` and odd trial
division (the star arm), no sieve
(the Solution arm), no literal
divisor scan or repeated max
extraction (the brute arm). 1000
random cases from the LCG (seed
`3556`, the same generation as the
harness), plus an exhaustive sweep of
every string of length at most 4 over
the digits {0, 1, 2, 3} and the
structured harness cases with
`3141592653`, each checked against
the oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the Miller-Rabin oracle |
| P2 | the answer is non-negative and below 3 * 10^10 |
| P3 | the answer is 0 exactly when there is no prime substring |
| P4 | the answer is the sum of the first min(3, count) oracle primes |
| P5 | the oracle primes are strictly descending (each distinct prime once) |
| P6 | the two examples, on every arm |
| P7 | appending a zero changes nothing (new substrings are 0 or multiples of 10) |
| P8 | prepending a zero changes nothing (new substrings repeat prefix values) |
| P9 | appending an 8 changes nothing (new substrings are even and at least 8) |
| P10 | the answer is at least the largest prime substring and at most three times it |
| P11 | every oracle prime really occurs as a substring value and passes Miller-Rabin |
| P12 | each generated case is in the constraint domain: length 1..10, digits only |
| P13 | the arms agree with each other |
| P14 | appending any digit never decreases the answer |
| P15 | every string of length at most 4 over {0, 1, 2, 3}, plus the structured cases, all arms against the oracle |

All 23,071 checks pass: `1000 cases:
checksum 936349570, 23071 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 10000
digit strings of length 10 generated
in the loop from the LCG (seed
`3556`), each digit uniform in 0..9,
so unlike the harness the bench does
exercise large prime substrings and
trial division up to 10^5. Generation
is inside the timed region for every
implementation: 100000 digits per
run. Every implementation prints
`10000 cases: checksum 179450174`;
that sink was verified on the Rust
mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror,
and `bench.sh` checks the compiled
Kara sink against the Rust, C and Go
mirrors before timing.

BENCHTAB

Measured by hand under the build lock (load about 1.9-2.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 169 ms, Rust 168 ms (169 ms overflow-checks), C 161 ms, Python 4106 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
