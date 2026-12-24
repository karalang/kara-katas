# 3463. Check If Digits Are Equal in String After Operations II

Given a string `s` consisting of digits, perform the
following operation repeatedly until the string has
exactly two digits: for each pair of consecutive digits
in `s`, starting from the first digit, calculate a new
digit as the sum of the two digits modulo 10, and replace
`s` with the sequence of newly calculated digits,
maintaining the order in which they are computed. Return
`true` if the final two digits in `s` are the same, and
`false` otherwise.

```
s = "3902"   ->  true     ("3902" -> "292" -> "11")
s = "34789"  ->  false    ("34789" -> "7157" -> "862" -> "48")
```

**Constraints:** `3 <= s.length <= 10^5`; `s` consists
only of digits. This is the large-`n` twin of 3461
(`n <= 100`): the operation and the examples are the
same, but simulating round by round is quadratic, about
`5 * 10^9` digit operations at the constraint maximum,
so both fast arms below work with the binomial
coefficients of the reduction instead of simulating it.
Each arm is `fn has_same_digits(s: String) -> bool`
(the solution arm as `Solution.has_same_digits`; the
brute arm as `has_same_digits_brute`, taking
`s: own String` -- see the probing notes), keeping
LeetCode's own method name for the question.

## Approaches

| file | mechanism |
|---|---|
| `check_digits_equal_after_operations_ii.kara` ★ | binomial coefficients modulo 10 via Lucas's theorem and CRT: after `n - 2` rounds the survivors are `sum_i C(n - 2, i) * d[i]` and `sum_i C(n - 2, i) * d[i + 1]` modulo 10 (each round is Pascal's rule on the coefficients); a coefficient mod 10 is pinned by its residues mod 2 and mod 5, Lucas giving the first from the binary digits (`(i & m) == i`) and the second from the base-5 digits (a product of small binomials, or 0 when a base-5 digit of `i` exceeds that of `m`), and the CRT lift is `b` or `b + 5`, whichever has the right parity -- `O(n log n)`, no round is ever simulated |
| `check_digits_equal_after_operations_ii_solution.kara` | the Solution template's arm: a single left-to-right pass walking the coefficient recurrence `C(m, i + 1) = C(m, i) * (m - i) / (i + 1)` for `m = n - 2`, tracking only what a coefficient modulo 10 needs -- the exponents of 2 and of 5 in `C(m, i)` (each step adds the exponent in the numerator factor and subtracts the one in the denominator factor) and the 5-free unit part modulo 5, updated with modular inverses mod 5; the coefficient is odd exactly when the 2-exponent is 0 and 0 mod 5 exactly when the 5-exponent is positive, and the same CRT lift gives it mod 10 -- `O(n)` with no Lucas digit decomposition |
| `check_digits_equal_after_operations_ii_brute.kara` | literal string simulation as the statement words it: the current string is re-read digit by digit each round, a fresh string is built by pushing `char.from_digit(d as u32, 10).unwrap()` for each adjacent pair sum modulo 10, and that string replaces the old one until exactly two digits remain, compared as bytes -- quadratic, so it is the ground truth for the harness and differential at small sizes only |
| `differential.kara` | the three arms against a literal round-by-round oracle, nine more properties |

Idiomatic probing notes. The idiomatic forms all worked
as written: the star arm's
`s.bytes().iter().map(|b| (b - b'0') as i64).collect()`,
`coeffs.iter().zip(digits.iter())` and
`.zip(digits.iter().skip(1))` with
`.map(|(c, d)| c * d).sum()`, the solution arm's
`exp2 += prime_exponent(num, 2) - prime_exponent(den, 2)`
accumulation and its `if / else if / else` inverse table,
the brute arm's `next.push(char.from_digit(d as u32, 10)
.unwrap())`, and the big case's `"0123456789".repeat(200)`.
The brute arm takes `s: own String` so its `cur` binding
can be rebound to each round's freshly built string, and
the differential's consuming call correspondingly passes
`s.clone()`. No feature gap found -- nothing here needs a
ledger row, and no workaround was needed in any arm.

All three arms print the same 3 lines: the examples above
plus `"000"`, `"001"`, `"123"`, `"121"`, `"999"`,
`"1000"`, `"1313"`, `"5678"`, `"12345"`, `"11111"`,
`"9009"`, `"0123456789"` and `"9876543210"`
(`true false true false false true true false true false false true true false false`);
a big case, `"0123456789"` repeated 200 times (2000
digits), answering `big case: false` -- sized so the
brute arm's quadratic simulation still finishes in the
shared harness, since at the `10^5`-digit constraint
maximum that simulation would need about `5 * 10^9`
digit operations, so the full-size case lives in the
bench instead; and 2000 random cases from the LCG
(3..80 digits drawn from `0..dmod - 1` with `dmod` in
2..10) (`2000 random cases: checksum 33380347`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007` with `got` 1
for `true` and 0 for `false`.
`check_digits_equal_after_operations_ii.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal oracle: the statement simulated round by round on
a plain digit vector, each next round pushed one adjacent
sum at a time -- no coefficients, no string rebuilding.
1500 random cases from the LCG (3..40 digits drawn from
`0..dmod - 1` with `dmod` in 2..10), small enough for the
oracle and the brute arm while still crossing the powers
of 2 and 5 (25, 32) where the two coefficient mechanisms
change behaviour.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | reversing the string swaps the final pair, so the answer is preserved |
| P3 | complementing every digit (`d` to `9 - d`) shifts both final digits by the same `9 * 2^(n - 2)` modulo 10, so the answer is preserved |
| P4 | a constant string stays constant every round, so it always answers `true` |
| P5 | incrementing every digit modulo 10 shifts both final digits by the same `2^(n - 2)` modulo 10, so the answer is preserved |
| P6 | tripling every digit modulo 10 triples both final digits, and 3 is invertible modulo 10, so the answer is preserved |
| P7 | three digits `a, b, c` answer `true` exactly when `a == c`; in particular `a, b, a` always answers `true` |
| P8 | a palindrome (`s` + reversed `s`) stays a palindrome every round, so it always answers `true` |
| P9 | one round first changes nothing: the answer for `s` is the answer for its first reduction |
| P10 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 947941133,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random digit strings from
the LCG, each exactly 100,000 digits -- the constraint
maximum, where the quadratic simulation is hopeless --
folding each case's answer into the checksum. Every
implementation prints `20 random cases: checksum
532564117`, and `bench.sh` asserts that sink matches
across the Kara, Rust, C and Go mirrors (and Python when
`KARA_BENCH_INCLUDE_PY=1`). Generation is inside the
timed region for every implementation: 2M digits are
generated and scored, and each case recomputes its
coefficients from scratch, so the compiled medians
compare generation plus the Lucas loops. The Go mirror
is written but untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.8
at the start and 2.7 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 92 ms, Rust 103 ms (116 ms with overflow checks on),
C 101 ms, and Python 7.30 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
