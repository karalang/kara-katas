# 2544. Alternating Digit Sum

You are given a positive integer `n`. Each digit of `n` has a sign
according to the following rules:

- The **most significant digit** is assigned a **positive** sign.
- Each other digit has an opposite sign to its adjacent digits.

Return the sum of all digits with their corresponding sign.

```
n = 521      ->  4      (+5) + (-2) + (+1)
n = 111      ->  1      (+1) + (-1) + (+1)
n = 886996   ->  0
```

**Constraints:** `1 <= n <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `digits.kara` ★ | the digits from the right with signs alternating from +, so the last digit is +; the leading digit is + only for an odd count, so an even count negates the whole. O(log n) |
| `digits_text.kara` | by the decimal text: `to_string().chars().enumerate()`, each `to_digit(10)` added at an even position and taken away at an odd one. O(log n) |
| `digits_naive.kara` | the statement as written: the digits collected from the right, `reverse`d so the most significant comes first, and each signed by its position. O(log n) |
| `digits_rec.kara` | recursion: the sum with the last digit + is the last digit less that sum for the rest, `n % 10 - from_last(n / 10)`, and a second recursion counts the digits to fix the sign |
| `digits_iter.kara` | iterators: the digits from `successors` dividing by 10, `collect`ed, read back `rev`ersed with `enumerate`, signed and `sum`med |
| `digits_solution.kara` | LeetCode's Rust template: an `i32` in and out; the decimal text's `bytes()`, each less `b'0'`, signed by position in a `map` and summed; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 11 lines: LeetCode's three examples and six
more (1, 10, 10^9, the constraint's top, 909090909, 123456789 and 99);
then 2000 random numbers to 1000 and 2000 to 10^9, as a total and a
checksum. `digits.py` mirrors the ★ arm and its output is
byte-identical, and the mirror was checked on every number to 200000
against the decimal text's digits signed by their positions, and the two
agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written.

The template wrote `struct Solution;` and a `Solution::alternate_digit_sum`
call. `check` reports those 2 errors and `karac fix` carries the arm in
one call, reporting 4 edits: past the two, `.bytes()` takes an
`.iter()` (Kāra's `bytes` gives the bytes, not an iterator over them)
and the adapter's `as i64` is dropped, since the `i32` widens on its
own. The `b'0'` byte literal and the `(b - b'0') as i32` cast stand as
written. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the digits read from the most significant down by powers of
ten, + first and then alternating. It checks 300 random numbers to 9999,
50 of 1 to 4 digits of 1s and 0s led by a 1, and 50 single digits; all
are drawn before any arm answers. The properties' numbers stay within
the constraint's 10^9: the largest, a four-digit number written twice,
has eight digits.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | two 0s written after the number: the same answer |
| P3 | a 7 written after it: 7 more when its count of digits is even, 7 less when odd |
| P4 | a 3 written before it: 3 less the answer |
| P5 | the number written twice: twice the answer when its count of digits is even, 0 when odd |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 513: checksum 750502248,
14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
checked against a Python reading of the statement. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: never negated | P1 268, P3 366, P4 364, P6 268 |
| M3 | ★: the sign kept | P1 329, P3 400, P4 103, P5 103, P6 329 |
| M5 | ★: the last digit skipped | P1 387, P2 356, P3 370, P4 400, P5 356, P6 387 |
| M7 | text: every digit added | P1 314, P3 103, P4 400, P5 103, P6 314 |
| M8 | text: the first character skipped | P1 392, P3 400, P4 363, P5 400, P6 392 |
| M9 | text: a digit read in base 16, a 0 as 1 | P1 92, P6 92 |
| M11 | naive: a 9 counted as 0 | P1 96, P6 96 |
| M12 | naive: the loop to the second last digit | P1 356, P2 356, P3 400, P5 356, P6 356 |
| M14 | naive: the total without its sign | P1 127, P3 205, P4 261, P6 127 |
| M17 | rec: the count one more | P1 367, P3 400, P4 400, P6 367 |
| M18 | rec: the recursion stops at one digit | P1 400, P4 400, P5 400, P6 400 |
| M19 | rec: the count by hundreds | P1 292, P2 367, P3 316, P4 316, P5 13, P6 292 |
| M21 | iter: the digits above 5 taken as 5 | P1 251, P3 400, P6 251 |
| M22 | iter: the successors stop above 99 | P1 330, P2 62, P3 400, P4 369, P5 400, P6 330 |
| M23 | iter: the digits by hundreds | P1 308, P3 377, P4 349, P5 113, P6 308 |
| M26 | solution: the bytes counted from `b'1'` | P1 103, P3 400, P4 400, P6 103 |
| M30 | solution: the number cut to 16 bits | P2 277, P3 83, P5 311 |

P1 and P6 kill sixteen of the seventeen, P3 fourteen, P4 twelve, P5
ten and P2 five. M30 is killed only by the properties' larger numbers:
every case is below 2^16, and only a number with two 0s written after
it, a 7 after it or itself twice can pass it.

Every one of the thirty-one first edits was killed, but they fell into
only fourteen ways of failing, too few for seventeen kept: so many
edits flip a sign or drop a digit, and each of those fails exactly as
the others of its kind. Three were replaced by edits that fail in ways
of their own: the naive arm's digits not turned around and its odd
positions doubled, and the iter arm's digits not reversed. They became
the edits listed above as M11, M14 and M21.

Fourteen are not kept, and none survives. All fourteen fail exactly as a
kept one: the ★ arm's count kept at 1, the text arm's characters
reversed, and the rec arm's result never negated (M4, M10, M20) as the ★
arm's never negated (M1); the ★, text and template arms' signs from the
minus and the template's positions counted from 1 (M2, M6, M27, M31) as
the rec arm's count one more (M17); the rec arm's rest added (M16) as
the ★ arm's sign kept (M3); the iter arm's odd signs dropped and the
template's every digit added (M24, M29) as the text arm's every digit
added (M7); the naive arm's digits collected while above 9 (M13) as the
text arm's first character skipped (M8); the naive arm's 0 counted as 1
(M15) as the text arm's base 16 (M9); and the iter arm's last digit a 0
and the template's last byte skipped (M25, M28) as the naive arm's loop
to the second last digit (M12).

## Verification

Every arm prints the same output as `digits.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.4 s and the differential 0.4 s; under
`karac __mir-llvm-asan` the arms take 0.3 to 0.4 s and the differential
0.6 s.

## Benchmarks

The bench builds 10^6 numbers to 10^9 once from its own generator, then
makes 10 passes. Each pass asks every number, starting at an offset the
checksum so far picks, and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages. Every
implementation prints `10 passes over 1000000 numbers: checksum
789327012`.

BENCHTAB
