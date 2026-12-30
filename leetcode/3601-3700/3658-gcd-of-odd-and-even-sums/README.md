# 3658. GCD of Odd and Even Sums


You are given an integer `n`. Your
task is to compute the GCD (greatest
common divisor) of two values:
`sumOdd`, the sum of the smallest `n`
positive odd numbers, and `sumEven`,
the sum of the smallest `n` positive
even numbers. Return the GCD of
`sumOdd` and `sumEven`.

```
n = 4 -> 4
n = 5 -> 5
```

In the first example, `sumOdd = 1 + 3
+ 5 + 7 = 16` and `sumEven = 2 + 4 + 6
+ 8 = 20`, and `GCD(16, 20) = 4`. In
the second, `sumOdd = 1 + 3 + 5 + 7 +
9 = 25` and `sumEven = 2 + 4 + 6 + 8 +
10 = 30`, and `GCD(25, 30) = 5`.

**Constraints:** `1 <= n <= 1000`. At
the ceiling the sums are `1000 * 1000
= 1000000` and `1000 * 1001 =
1001000`, so everything fits
comfortably in an `i64`. Each arm is
`fn gcd_of_odd_even_sums(n: i64) ->
i64` (the solution arm as
`Solution.gcd_of_odd_even_sums`; the
brute arm as
`gcd_of_odd_even_sums_brute`). The
arms also answer the degenerate case
outside the constraints: `n < 1`
answers -1.

The key observation is that both sums
have closed forms and a common factor.
The odd numbers `1, 3, ..., 2n - 1`
are an arithmetic progression with
mean `n`, so `sumOdd = n * n`; the
even numbers `2, 4, ..., 2n` have mean
`n + 1`, so `sumEven = n * (n + 1)`.
Both sums carry the factor `n`, and
dividing it out leaves `n` and `n +
1`, two consecutive integers. Any
common divisor of `n` and `n + 1` also
divides their difference, 1, so
`gcd(n, n + 1) = 1` and the answer is
exactly `n` -- which is why every
example answers its own input. The
arms arrive at that identity by three
different routes, so the identity
itself is checked rather than assumed
everywhere.

## Approaches


The star arm forms the two closed
forms and hands them to the built-in
`i64.gcd`: `(n * n).gcd(n * (n + 1))`,
letting the library run Euclid's
algorithm on the actual sums. The
Solution arm cancels instead of
computing: since `gcd(n * n, n * (n +
1)) = n * gcd(n, n + 1) = n`, it
returns `n` directly, forming no sums
and taking no gcd. The brute arm is
the statement literally: it builds
both sums one term at a time, adding
`2i - 1` and `2i` for `i` in `1..n +
1`, then walks a candidate divisor `d`
down from `sumOdd` to 1 and returns
the first `d` dividing both sums,
which is the greatest common divisor
by definition. It assumes nothing
about closed forms or the answer
equalling `n`, which is what lets it
validate the other arms' modelling;
its divisor scan is `O(n^2)`, so the
harness keeps its big and random cases
small and feeds it the ceiling `n =
1000` only once. The differential
checks all three against an
independent oracle that builds the
sums term by term and then runs
Euclid's algorithm by hand.

| file | mechanism |
|---|---|
| `gcd_of_odd_even_sums.kara` ★ | closed forms `n * n` and `n * (n + 1)` handed to the built-in `i64.gcd`; `O(log n)` time, `O(1)` space |
| `gcd_of_odd_even_sums_solution.kara` | the Solution template's arm: cancel the common factor `n`, since `gcd(n, n + 1) = 1` the answer is `n` itself; `O(1)` time, `O(1)` space |
| `gcd_of_odd_even_sums_brute.kara` | literal definition: both sums built term by term, candidate divisors scanned down from `sumOdd`, first dividing both sums wins; `O(n^2)` time, `O(1)` space |
| `differential.kara` | the three arms against an independent oracle (term-by-term sums plus Euclid's algorithm by hand -- no closed forms, no built-in gcd, no factor cancellation, no divisor scan), twenty-two properties in all, plus the structured harness cases, degenerate inputs, an exhaustive sweep of `1..1000`, the 200 big-case values, and the 1000 random cases |

Idiomatic probing notes. `(n *
n).gcd(n * (n + 1))` in the star arm
-- probed first, including `gcd(0, 5)
= 5`, `gcd(5, 0) = 5`, `gcd(0, 0) = 0`
and negative operands answering the
positive gcd; the `struct Solution` /
`impl Solution` template with
`Solution.gcd_of_odd_even_sums` call
sites in the Solution arm; and the
reversed range `for d in (1..sum_odd +
1).rev()` with an early return from
inside the loop in the brute arm were
all probed with `karac check` and runs
and work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the two examples (4,
5) plus extras, in order: the floor `n
= 1`; `n = 2, 3, 6, 7` and `10`; `n =
99` and `100`, just under and at a
round hundred; `n = 500`, halfway to
the ceiling; and the ceiling `n =
1000`: `4 5 1 2 3 6 7 10 99 100 500
1000` -- every answer equals its `n`,
the identity the arms reach by their
different routes. Then a big case
folding 200 deterministic values `n =
1 + (37t + 11) % 100` for `t` in
`0..200`, kept at or below 100 so the
brute arm's divisor scan stays cheap
(`big case: checksum 195554010`); and
1000 random cases from the LCG (seed
`3658`: `n` uniform in `1..51`,
likewise small enough for the brute
arm, with 537 of the 1000 answers odd
and 463 even) (`1000 random cases:
checksum 959325431`). Every checksum
folds an answer as `check = (check *
131 + ans) % 1000000007`; answers are
positive, so no offset is needed.
`gcd_of_odd_even_sums.py` mirrors the
★ arm and its output is byte-
identical.

## Differential


`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it builds both sums one
term at a time and then runs Euclid's
algorithm by hand, repeatedly
replacing `(a, b)` with `(b, a % b)`
-- no closed forms or built-in
`i64.gcd` as in the star arm, no
factor cancellation as in the Solution
arm, and no divisor scan as in the
brute arm. The brute arm, which takes
the greatest common divisor by its
literal definition, is what validates
the closed-form modelling against the
statement, and it agrees with the
oracle on every case. Cases are 1000
random cases from the LCG (seed
`3658`, the same generation as the
harness), the 200 deterministic big-
case values, the structured harness
cases (which include the ceiling `n =
1000`, so the brute arm meets it),
degenerate inputs below the domain (`n
= 0, -1, -1000`, answering -1), and an
exhaustive sweep of every `n` in the
constraint range `1..1000` on the star
and Solution arms against the oracle
and the identity answer. The checksum
folds in each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal divisor-scan check) |
| P4 | the arms agree with each other |
| P5 | the examples, 4 and 5 |
| P6 | the answer is `n` itself |
| P7 | the answer divides both sums |
| P8 | the answer is positive and no larger than either sum |
| P9 | `sumEven - sumOdd` is `n`, and the answer is that difference |
| P10 | dividing the sums by the answer leaves the consecutive pair `n` and `n + 1` |
| P11 | the answer has `n`'s parity |
| P12 | stepping `n` by one steps the answer by one |
| P13 | doubling `n` doubles the answer |
| P14 | one more than the answer does not divide both sums |
| P15 | the star arm is deterministic |
| P16 | each generated case is in the valid domain |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | the 200 big-case values, all arms against the oracle, folding to the harness big checksum |
| P19 | degenerate inputs against the oracle, and the exhaustive `1..1000` sweep on the star and Solution arms |
| P20 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P21 | odd and even answers both actually occur among the random cases (537 and 463) |
| P22 | the term-by-term sums are the closed forms `n * n` and `n * (n + 1)` |

All 19,652 checks pass: `1000 cases:
checksum 959325431, 19652 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks


The bench runs the ★ arm on 5000000
random `n` in `1..=1000` generated in
the loop from the LCG seeded `3658`
(`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`,
`n = 1 + draw % 1000`), continuing
across cases, so `n` varies over the
whole constraint range and no
implementation can specialize the gcd
to a constant. Each case forms the
closed forms `n * n` and `n * (n + 1)`
and takes their gcd; the work is the
generation step, the two products, the
gcd, and the sink fold, the same for
every implementation. Kara and Python
take the gcd with their built-ins
(`i64.gcd`, `math.gcd`); Rust, C and
Go have no `i64` gcd in their standard
libraries, so those mirrors run
Euclid's algorithm by hand, the same
algorithm `i64.gcd` performs.
Generation is inside the timed region
for every implementation. The sink
folds every answer as `check = (check
* 131 + ans) % 1000000007`. Every
implementation prints `5000000 cases:
checksum 344836684`; that sink was
verified identical across the compiled
Kara bench binary (`karac build
--release`, `KARAC_AUTO_PAR=0`; the
bench source also passes `karac
check`), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. `bench.sh` is generated by
`scripts/new-bench.sh`; the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.6 rising to ~3.3 during the run, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 123 ms |
| Rust (`rustc -O`) | 175 ms |
| Rust (`rustc -O`, overflow-checks) | 178 ms |
| C (`clang -O3`) | 119 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.95 s |
