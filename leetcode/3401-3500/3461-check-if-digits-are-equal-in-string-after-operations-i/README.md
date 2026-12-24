# 3461. Check If Digits Are Equal in String After Operations I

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

**Constraints:** `3 <= s.length <= 100`; `s` consists only
of digits. Each arm is `fn has_same_digits(s: String) ->
bool` (the solution arm as `Solution.has_same_digits`;
the brute arm as `has_same_digits_brute`, taking
`s: own String` -- see the probing notes), keeping
LeetCode's own method name for the question.

## Approaches

| file | mechanism |
|---|---|
| `check_digits_equal_after_operations_i.kara` ★ | binomial coefficients modulo 10 via Lucas's theorem and CRT: after `n - 2` rounds the survivors are `sum_i C(n - 2, i) * d[i]` and `sum_i C(n - 2, i) * d[i + 1]` modulo 10 (each round is Pascal's rule on the coefficients); a coefficient mod 10 is pinned by its residues mod 2 and mod 5, Lucas giving the first from the binary digits (`(i & m) == i`) and the second from the base-5 digits (a product of small binomials, or 0 when a base-5 digit of `i` exceeds that of `m`), and the CRT lift is `b` or `b + 5`, whichever has the right parity -- no round is ever simulated |
| `check_digits_equal_after_operations_i_solution.kara` | the Solution template's arm: simulation on a `Vec` of digits, parsed once with `chars().map(\|c\| c.to_digit(10).unwrap() as i64)`, each round replacing the vector by a range map of adjacent sums modulo 10 until exactly two digits remain |
| `check_digits_equal_after_operations_i_brute.kara` | literal string simulation as the statement words it: the current string is re-read digit by digit each round, a fresh string is built by pushing `char.from_digit(d as u32, 10).unwrap()` for each adjacent pair sum modulo 10, and that string replaces the old one until exactly two digits remain, compared as bytes |
| `differential.kara` | the three arms against a literal round-by-round oracle, nine more properties |

Idiomatic probing notes. `s.chars().map(|c|
c.to_digit(10).unwrap() as i64).collect()`,
`s.bytes().iter().map(|b| (b - b'0') as i64).collect()`,
the star arm's `coeffs.iter().zip(digits.iter())` and
`.zip(digits.iter().skip(1))` with `.map(|(c, d)| c *
d).sum()`, the brute arm's `next.push(char.from_digit(d
as u32, 10).unwrap())`, and the big case's
`"0123456789".repeat(10)` all work as written. The
rejected forms, with their exact diagnostics: `(c - '0')`
on a `char` gives `error[E0208]: type 'char' does not
implement trait Sub`; indexing the string, `s[0]`, gives
`error[E0268]: String does not support indexing with []`
with the help `use s.char_at(i) for the i-th character
(O(n)) ... or s.bytes()[i] for raw byte access (O(1))`;
and collecting without the widening cast, `s.chars().map(|c|
c.to_digit(10).unwrap()).collect()` into a `Vec[i64]`,
gives `error[E0200]: trait bound 'C: FromIterator[u32]'
is not satisfied; 'Vec[i64]' implements
'FromIterator[i64]', not 'FromIterator[u32]'; 'collect'
does not convert its items: widen each in the 'map',
'(c.to_digit(10).unwrap()) as i64'` (likewise `u8` for
the bytes form). Ownership bit the brute arm twice: first
written with a plain `s: String` parameter and `let mut
cur = s; ... cur = next;`, it was rejected with
`error[E0200]: 'cur' is a 'ref String' (it was bound to a
borrow), so it cannot take 'next' by value: take 's' as
'own'`; writing that as `(own s: String)` was then
rejected with `error[E0002]: a parameter's mode is
written in its type, not before its name (only a receiver
writes it first, as in 'own self'): write 's: own T'`, so
the arm takes `s: own String`. In `differential.kara`
that consuming call then needs `a2_has_same_digits(s.clone())`,
since plain `s` there gives `error[E0500]: value 's'
moved here, used again here` with the help to clone at
the move site. No feature gap found -- every rejection
above points at the intended form; nothing here needs a
ledger row.

All three arms print the same 3 lines: the examples above
plus `"000"`, `"001"`, `"123"`, `"121"`, `"999"`,
`"1000"`, `"1313"`, `"5678"`, `"12345"`, `"11111"`,
`"9009"`, `"0123456789"` and `"9876543210"`
(`true false true false false true true false true false false true true false false`);
a big case, `"0123456789"` repeated 10 times (100 digits,
the constraint maximum), reducing to `"60"`
(`big case: false`); and 2000 random cases from the LCG
(3..40 digits drawn from `0..dmod - 1` with `dmod` in
2..10) (`2000 random cases: checksum 412824219`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007` with `got` 1
for `true` and 0 for `false`.
`check_digits_equal_after_operations_i.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal oracle: the statement simulated round by round on
a plain digit vector, each next round pushed one adjacent
sum at a time -- no coefficients, no string rebuilding.
1500 random cases from the same LCG generation as the
harness.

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

All 21,000 checks pass: `1500 cases: checksum 357785301,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random digit strings
from the LCG, each 800..1600 digits -- far past the
stated 100-digit constraint, which is where skipping the
quadratic simulation pays -- folding each case's answer
into the checksum. Every implementation prints
`2000 random cases: checksum 164861850`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation and is the same order of magnitude as the
coefficient work (about 2.4M digits generated and scored),
so the compiled medians mostly compare generation plus
the Lucas loops.

BENCHTAB

Measured by hand under the build lock (1-minute load
average about 3.8 at the start and 3.1 at the end, with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 whole-process
runs: Kara 58 ms, Rust 43 ms (50 ms with overflow checks
on), C 42 ms, and Python 4.0 s (median of 3). The Go
mirror is written but untested -- no Go toolchain on this
machine.
