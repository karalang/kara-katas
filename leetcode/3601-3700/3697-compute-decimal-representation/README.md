# 3697. Compute Decimal Representation

You are given a positive integer `n`. A
positive integer is a **base-10 component**
if it is the product of a single digit
from `1` to `9` and a non-negative power
of `10` -- in other words, it has exactly
one non-zero digit, so `500`, `30` and `7`
are components while `537`, `102` and `11`
are not. Express `n` as a sum of only
base-10 components, using the fewest
components possible, and return them in
descending order.

Constraints: `1 <= n <= 10^9`.

```
n = 537 -> [500, 30, 7]
n = 102 -> [100, 2]
n = 6   -> [6]
```

In the first example `537 = 500 + 30 + 7`
and no representation with fewer than
three components exists. In the second
`102 = 100 + 2`: the zero digit
contributes no component, and `102` is not
itself a component, so two are needed. In
the third `6` is already a component.

Each arm is
`fn decimal_representation(n: i64) -> Vec[i64]`
(the solution arm as
`Solution.decimal_representation`; the
brute arm as
`decimal_representation_brute`). The arms
also answer `0`, outside the constraints,
with the empty array -- the empty sum --
and values past the ceiling by the same
digit rules; negative `n` is outside the
domain. Values are `i64`, so components
are exact far past `10^9`, the ceiling
itself being the single component
`1000000000`.

The fewest possible is forced by the
digits. A number with `k` non-zero digits
needs at least `k` components: each
component has one non-zero digit, and
carries when components are added can only
merge contributions, never let one
component account for two non-zero digit
positions of the sum. The place-value
expansion achieves exactly `k`, one
component per non-zero digit, so it is the
unique fewest representation, and
descending order is largest place first.
Two traps follow. Zero digits must be
skipped, never emitted as a `0` component
(`102` is `[100, 2]`, not `[100, 0, 2]`,
and `0` is not a component at all). And
digits peeled from the right arrive in
ascending place order, so that collection
must be reversed -- or the number walked
left to right in the first place.

## Approaches

The star arm peels digits from the right
with `% 10` and `/ 10`, tracking the place
value, pushes `digit * place` for each
non-zero digit, and reverses the ascending
collection into descending order. The
Solution arm formats `n` as a string and
walks its bytes left to right: the byte at
index `i` is the digit `bytes[i] - 48`,
its place is `10` raised to the distance
from the right end, and components are
born in descending order with no reversal,
at the cost of the string allocation and a
`pow` per non-zero digit. The brute arm
transcribes the definition: while a
remainder is left it scans every base-10
component `d * place` and subtracts the
largest one that fits, which is always the
leading digit's contribution, so the
components come out strictly descending
and the count is the number of non-zero
digits. The differential checks all three
against an independent oracle that scans a
fixed table of places from `10^9` down to
`10^0` and reads the digit at each place
as `(n / place) % 10`.

| file | mechanism |
|---|---|
| `decimal_representation.kara` ★ | right-to-left digit peel with a running place value, non-zero digits pushed, then `reverse()`; `O(d)` time and space for `d` digits |
| `decimal_representation_solution.kara` | the Solution template's arm: `f"{n}"` formatted, bytes walked left to right, `digit * 10.pow(distance from the right)`; `O(d)` time and space plus the string |
| `decimal_representation_brute.kara` | greedy largest-component subtraction, rescanning every `d * place` candidate per component; `O(d^2)` candidate checks, `O(d)` space |
| `differential.kara` | the three arms against an independent oracle (fixed place table `10^9` down to `10^0`, digit read as `(n / place) % 10` -- no peel-and-reverse, no string, no greedy subtraction), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. The natural
star arm -- `while m > 0` peel, `ans.push`,
in-place `ans.reverse()` -- was written
first and checked and ran as written.
`f"{n}"` formatting, `s.bytes()` with byte
arithmetic `bytes[i] - 48`, `s.chars()`,
`s.char_at(i).unwrap()`, `iter().rev()`
with a typed `collect`, `"5".parse()` into
an `Option[i64]`, and `10.pow(k as u32)`
were all probed with `karac check` and
runs and work as written. Two diagnostics
steered the probing, both by design rather
than gaps: indexing a `String` with `s[i]`
is error `E0268`, since it would hide an
`O(n)` UTF-8 scan, and the help names
`char_at` and `bytes()`; and `pow` wants a
`u32` exponent, error `E0200` with the
cast spelled out. No gaps (classification:
none; nothing filed).

All three arms print the same 3 lines. The
first line is the three examples plus
extras, each case space-separated with
cases separated by ` | ` (the empty case
as `[]`): the examples `537`, `102` and
`6`; `0`, outside the constraints; the
single digits `1` and `9`; the powers of
ten `10` and `100`; `101` and `110`; `20`
and `700`; `4062`; `1002003`; `123456789`
and `999999999`, nine components each;
`1000000000`, the ceiling;
`100000001`; `909090909`; `500000000`;
`900000009`; and `111111111`:
`500 30 7 | 100 2 | 6 | [] | 1 | 9 | 10 |
100 | 100 1 | 100 10 | 20 | 700 | 4000 60
2 | 1000000 2000 3 | 100000000 20000000
3000000 400000 50000 6000 700 80 9 |
900000000 90000000 9000000 900000 90000
9000 900 90 9 | 1000000000 | 100000000 1 |
900000000 9000000 90000 900 9 | 500000000
| 900000000 9 | 100000000 10000000 1000000
100000 10000 1000 100 10 1`; a big case of
200 numbers from the LCG (seed `3697`),
each combining two draws as
`1 + (d1 * 32768 + d2) % 1000000000`, so
values reach toward the `10^9` ceiling
(174 of the 200 are nine-digit, 117 contain
a zero digit) (`big case: checksum
857550841`); and 1000 random cases from
the LCG (seed `3697`, fresh: digit count
uniform in `1..9`, leading digit uniform
in `1..9`, later digits uniform in
`0..9`, so 125 cases are single-digit, 106
are nine-digit, 313 contain a zero digit,
140 answer a single component, 687 have no
zero digit at all, and 95 end in zero)
(`1000 random cases: checksum 258354627`).
Every checksum folds the answer length and
then each component in order with
`fold(check, v) = (check * 131 + v) %
1000000007`. `decimal_representation.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it scans a fixed table of places from
`10^9` down to `10^0` and reads the digit
at each place as `(n / place) % 10`,
pushing `digit * place` when non-zero --
so no right-to-left peel and reversal as
in the star arm, no string formatting as
in the Solution arm, and no greedy
largest-component subtraction as in the
brute arm. Cases are 1000 random cases
from the LCG (seed `3697`, the same
generation as the harness), the 200 big
cases, the structured harness cases, and
degenerate and out-of-constraint inputs
(`0`, every single digit, every power of
ten up to the ceiling, one below each
power of ten, and numbers past the
ceiling). The checksum folds the answer
length and then each component, as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the components sum to `n` |
| P7 | every component is a base-10 component (exactly one non-zero digit) |
| P8 | the components are strictly descending |
| P9 | the count is the number of non-zero digits -- the fewest possible |
| P10 | each component's digit is `n`'s digit at that component's place |
| P11 | component places are distinct and descending |
| P12 | appending a zero digit scales every component by ten |
| P13 | a single component exactly when `n` itself is a component |
| P14 | removing the largest component leaves the tail as the decomposition of the remainder |
| P15 | the largest component exceeds `n / 10` and none exceeds `n` |
| P16 | no component is zero; the smallest is at least `1` |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the reversed answer is strictly ascending |
| P20 | answer length is at most the digit count, with equality exactly when no digit is zero |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | single-digit, nine-digit, zero-digit, single-component, no-zero and trailing-zero inputs all actually occur among the random cases (125, 106, 313, 140, 687 and 95) |

All 19,667 checks pass: `1000 cases:
checksum 258354627, 19667 checks over 3
arms: 0 failures`. The checksum folds the
answer length and then each component, as
in the harness.

## Benchmarks

The bench runs the ★ arm on 500000 cases
generated in the loop. The LCG seeded
`3697` (`state = (state * 1103515245 +
12345) % 2147483648`, `draw = state /
65536`) continues across cases, and each
case combines two draws as
`n = 1 + (d1 * 32768 + d2) % 1000000000`,
so `n` ranges over the constraint span
toward the `10^9` ceiling and most cases
are nine-digit numbers with a mix of zero
and non-zero digits. Each case peels
digits from the right, pushes
`digit * place` for each non-zero digit,
and reverses into descending order;
generation is inside the timed region for
every implementation. The sink folds the
answer length and then each component in
order with `fold(check, v) = (check * 131
+ v) % 1000000007`. Every implementation
prints `500000 cases: checksum 327498101`;
that sink was verified on the Kara bench
source (`karac check` and
`karac __mir-run`), the Rust mirror
(`rustc -O`, with and without overflow
checks), the C mirror (`clang -O3`, the
same peel and reversal over a fixed
buffer) and the Python mirror. The Kara
bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.3-2.6, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 57 ms |
| Rust (`rustc -O`) | 95 ms |
| Rust (`rustc -O`, overflow-checks) | 93 ms |
| C (`clang -O3`) | 40 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.42 s |
