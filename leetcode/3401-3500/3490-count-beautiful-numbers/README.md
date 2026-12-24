# 3490. Count Beautiful Numbers

You are given two positive integers `l` and `r`.
A positive integer is **beautiful** if the
product of its decimal digits is divisible by
the sum of its decimal digits. Return the number
of beautiful integers in the inclusive range
`[l, r]`.

```
l = 10, r = 20      ->  2
l = 1, r = 15       ->  10
l = 1, r = 100      ->  25
```

**Constraints:** `1 <= l <= r < 10^9`. Each arm
is `fn beautiful_numbers(l: i64, r: i64) -> i64`
(the solution arm as `Solution.beautiful_numbers`;
the brute arm as `beautiful_numbers_brute`),
keeping LeetCode's own method name
(`beautifulNumbers`) for the question.

## Approaches

A zero digit makes the digit product `0`, which
every positive digit sum divides, so every number
containing a zero digit is beautiful, and every
single digit is beautiful (product equals sum).
Both digit-DP arms count `[l, r]` as
`F(r) - F(l - 1)`, where `F(x)` counts the
beautiful numbers up to `x` by walking its digits
most significant first. The product is stored
capped: the final digit sum is at most
`9 * 9 = 81`, and divisibility by any sum up to
81 depends only on the prime exponents of the
product up to `2^6`, `3^4`, `5^2` and `7^2` (64,
81, 25 and 49 are the largest prime powers up to
81), so excess factors of 2, 3, 5 and 7 are
divided out. A sum `s <= 81` divides the true
product iff it divides the capped one -- `s`
needs no larger exponent than the cap keeps, and
the capped product divides the true one -- so the
final test is exact while `prod` stays within
315 values instead of the 3025 exact products of
nine non-zero digits.

| file | mechanism |
|---|---|
| `count_beautiful_numbers.kara` ★ | memoized recursive digit DP over the bound digits, state `(pos, tight, started, has_zero, sum, prod)`; non-tight states are memoized in a `Map` keyed by the state tuple, and a started, `has_zero`, non-tight state contributes `pow10(remaining)` at once since every completion has product 0; leading zeros keep the state unstarted with sum 0 and neutral product 1; about 15k memo states for a 9-digit bound |
| `count_beautiful_numbers_solution.kara` | the Solution template's arm: iterative digit DP with no recursion and no memo -- a `Map` of loose states `(started, has_zero, sum, prod)` (prefixes already below the bound) stepped digit by digit, each state extending by all ten digits, plus the single tight prefix shedding its below-bound branches into the map before advancing along the bound digit; `has_zero` states ride along in the map (product 0, one per sum) with no pow10 shortcut, and the final tally sums the loose states whose product is divisible by their sum plus the tight prefix when it qualifies |
| `count_beautiful_numbers_brute.kara` | no digit DP at all: walk every integer from `l` to `r`, extract its digits with `% 10` and `/ 10`, accumulate the exact digit sum and exact digit product, and count those whose product is divisible by their sum; O((r - l + 1) * digits) time, O(1) space |
| `differential.kara` | the three arms against a literal oracle that collects each number's digits into a list and tests the statement directly with the exact product (no cap, no shortcut), twelve more properties |

Idiomatic probing notes. Everything probed worked
as written: a `Map[(i64, bool, bool, i64, i64),
i64]` memo keyed by a tuple containing booleans,
`if let Some(cached) = memo.get(key)` for the
memo hit, the recursion carrying
`memo: mut ref Map[...]` alongside the state,
`digits.reverse()` on the extracted bound digits,
and in the solution arm a
`Map[(bool, bool, i64, i64), i64]` of loose
states stepped with
`*next.entry(step_state(state, d)).or_insert(0)
+= count`, `for (state, count) in
loose.entries()` iteration, and tuple states
returned from `step_state` and destructured at
the tally. No feature gap found; nothing here
needs a ledger row.

All three arms print the same 3 lines: the
examples above plus the single-digit range
`[1, 1]`, all of `[1, 9]`, and the singletons
`10` (zero digit), `11` (product 1, sum 2: not
beautiful), `22` (4 divisible by 4), `100`,
`101`, `111` (1 not divisible by 3), `123`
(6 divisible by 6), `19` (9 not divisible by
10), `36` (18 divisible by 9), and the
constraint-edge singletons `100000000` and
`999999999` (flattened:
`2 10 1 9 1 0 1 1 1 0 1 25 0 1 1 1`); a big
case, the last 200000 numbers below the
constraint maximum, `[999800000, 999999999]`,
wide enough that the brute arm's literal scan is
real work while the digit DP answers from two
`F` calls, which answers
`big case: checksum 100804`; and 1000 random
cases from the LCG (seed 3490: `l` in `1..=5000`
and a width in `0..500`, so the brute arm's
literal scan finishes while the ranges still
cross hundreds and thousands boundaries and zero
digits are common) (`1000 random cases: checksum
854564985`). The checksums fold in each answer
as `check = (check * 131 + got) % 1000000007`.
`count_beautiful_numbers.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: for each number in
the range, collect its decimal digits into a
list and test the statement directly -- exact
digit product divisible by exact digit sum, a
zero digit simply making the exact product 0.
No digit DP, no capped product, no zero
shortcut, so the oracle also validates the
product cap against exact arithmetic. 1000
random cases from the LCG (seed 3490: `l` in
`1..=200` and a width in `0..50`, so zero
digits, single digits and hundreds boundaries
are all common and the oracle's scan stays
tiny).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the count lies between 0 and the range width |
| P3 | every single digit is beautiful |
| P4 | a zero digit makes `d0e` beautiful whatever `d` and `e` are |
| P5 | split additivity at the midpoint |
| P6 | extending `r` by one adds exactly the new endpoint's status |
| P7 | extending `l` one step left likewise |
| P8 | the count is a difference of prefixes from 1 |
| P9 | widening `r` by ten grows the count by between 0 and 10 |
| P10 | powers of ten are beautiful |
| P11 | a repdigit `ddd` agrees with the oracle on that single number |
| P12 | reversing the digits of a number not ending in zero keeps its status |
| P13 | the arms agree |

All 16,000 checks pass: `1000 cases: checksum
956614061, 16000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 50 random ranges
from the LCG (seed 3490): each range draws `l`
in `[1, 10^9)` and a width in `[0, 10^8)` from
two LCG draws apiece (one draw tops out at
32767, so `l` and the width are each composed
as `d1 * 32768 + d2` before the modulo, drawn
sequentially in every implementation), with `r`
capped at `999999999`, folding each answer into
the checksum. Fifty ranges is sized to the DP:
one 9-digit bound explores about 15k memo states
and roughly 150k recursive calls, so a range is
about 300k calls and the whole bench about 15M,
where a five-figure range count would be
billions of calls. Every implementation prints
`50 random cases: checksum 838926549`; that sink
was verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled Kara
sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per range it is four LCG draws
against the two digit-DP evaluations, so the DP
dominates. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (waited 1021s behind bugs-c; load about 2.6 falling to 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 1466 ms, Rust 746 ms (726 ms overflow-checks), C 220 ms, Python 6.75 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.