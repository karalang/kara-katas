# 3700. Number of ZigZag Arrays II

You are given three integers `n`, `l` and
`r`. A **ZigZag** array of length `n` is
defined as follows: each element lies in
the range `[l, r]`; no two adjacent
elements are equal; and no three
consecutive elements form a strictly
increasing or strictly decreasing
sequence. Return the total number of valid
ZigZag arrays, modulo `10^9 + 7`.

```
n = 3, l = 4, r = 5 -> 2
n = 3, l = 1, r = 3 -> 10
```

In the first example the only valid arrays
are `[4, 5, 4]` and `[5, 4, 5]`. In the
second the ten valid arrays are
`[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`,
`[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`,
`[2, 3, 2]`, `[3, 1, 2]`, `[3, 1, 3]` and
`[3, 2, 3]`.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`3 <= n <= 10^9` and `1 <= l < r <= 75`.
Each arm is
`fn zigzag_arrays_ii(n: i64, l: i64, r: i64)
-> i64` (the solution arm as
`Solution.zigzag_arrays_ii`; the brute arm
as `zigzag_arrays_ii_brute`). The arms also
answer outside the constraints: `n <= 0`
or an empty range (`r < l`) is `0`,
`n = 1` answers `m = r - l + 1`, and
`n = 2` answers `m * (m - 1)`.

Only `m = r - l + 1 <= 75` matters, never
`l` itself: shifting the whole range
changes nothing. The direction of the
steps must flip at every position -- an
up step followed by another up step is a
strictly increasing triple, and equal
neighbours are banned outright -- so a
valid array is exactly one whose step
directions alternate. With `m = 2` that
forces the whole array to alternate, so
every `n >= 2` answers exactly `2`; with
`m = 1` nothing of length at least `2` is
valid. The trap is the length: `n` reaches
`10^9`, so no step-by-step DP over lengths
can answer, while the state -- last value
and last direction -- has only `2m <= 150`
entries, which is what makes a fixed
transition matrix exponentiable. A second
trap is the seed: at length `1` there is
no last direction, so seeding both
directions with `1` and applying the matrix
`n - 1` times (the Solution arm) counts
each array once by its final direction,
but the same seed at `n = 1` would
double-count, which is why every arm
handles `n = 1` before the matrix.

## Approaches

Let `A[y]` count valid prefixes ending at
offset `y` (0-based within the range)
whose last step went up, and `B[y]` those
whose last step went down. Then
`A'[y] = sum of B[x] over x < y` and
`B'[y] = sum of A[x] over x > y`. The star
arm exploits the reversal symmetry of the
range: mirroring values swaps up and down,
so `B[y] = A[m - 1 - y]` at every length,
and substituting closes the transition on
`A` alone: `A'[y] = sum of A[z] over
z > m - 1 - y`. That is a fixed `m` by `m`
matrix `T` with `T[y][z] = 1` exactly when
`y + z > m - 1`. At length `2`,
`A[y] = y` (any smaller first value);
binary exponentiation applies `T^(n - 2)`
to that vector, multiplying the matrix
into the vector whenever a bit of the
exponent is set, and the answer is
`2 * sum(A)` because `sum(B) = sum(A)`.
The Solution arm keeps both directions
explicitly as a `2m` state and exponentiates
the full `2m` by `2m` transition matrix
from the all-ones length-1 seed, the
template shape, at eight times the star
arm's matrix work. The brute arm
transcribes the definition one length at a
time with no exponentiation and no prefix
sums: each entry is an explicit sum over
the values that may precede it, `O(n *
m^2)`, which is exactly why it cannot
answer `n = 10^9`. The differential checks
all three against a prefix-sum step oracle
that carries `up[y]` / `down[y]` one length
at a time with running prefix and suffix
sums, and, on an exhaustive small sweep,
against a literal enumeration oracle that
builds every array value by value and
rejects equal neighbours and monotone
triples exactly as the statement words
them.

| file | mechanism |
|---|---|
| `zigzag_arrays_ii.kara` ★ | symmetry-reduced matrix exponentiation: `A'[y] = sum of A[z] over z > m - 1 - y` as an `m` by `m` matrix `T[y][z] = 1` iff `y + z > m - 1`, `T^(n - 2)` applied to `A[y] = y`, answer `2 * sum(A)`; `O(m^3 log n)` time, `O(m^2)` space |
| `zigzag_arrays_ii_solution.kara` | the Solution template's arm: full `2m` up/down state, `2m` by `2m` transition matrix exponentiated from the all-ones length-1 seed; `O((2m)^3 log n)` time, `O(m^2)` space |
| `zigzag_arrays_ii_brute.kara` | step-by-step DP over lengths, each entry an explicit sum over predecessor values, no prefix sums and no exponentiation; `O(n * m^2)` time, `O(m)` space |
| `differential.kara` | the three arms against an independent prefix-sum step oracle, plus literal array enumeration on the exhaustive small sweep, twenty-five properties in all, the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, constraint-scale cases at `n = 10^9` (star and Solution only), and the 1000 random cases |

Idiomatic probing notes. `Vec.filled(m, 0)`
rows pushed into a `Vec[Vec[i64]]`, indexed
assignment into the nested matrix
(`base[y][m + x] = 1`), bit tests and
shifts on the exponent (`e & 1`, `e >> 1`),
tuple harness cases held in a
`Vec[(i64, i64, i64)]` and read as
`c.0` / `c.1` / `c.2`, `shown.join(" ")`,
a `struct Solution {}` with
`impl Solution`, `Vec.filled` tables swapped
by assignment in the brute arm, and
recursion carrying the last two values in
the differential's enumeration oracle were
all probed with `karac check` and runs and
work as written. No gaps (classification:
none). Matrix entries stay below the
modulus; a product of two is below
`1.000000014 * 10^18`, so eight accumulate
inside `i64` before a row is reduced again,
which keeps the inner loop free of
divisions in every mirror.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (2, 10) plus extras, in
order: `m = 2` at lengths 3 and 4,
answering 2 both; `m = 3` at lengths 4 and
5, answering 16 and 26; `(6, 1, 4)`
answering 314; `(7, 2, 6)` answering 4074,
showing only `m` matters; `(10, 1, 5)`
answering 97240; the `m = 75` ceiling at
lengths 3 and 4, answering 275650 and
12835300; `(5, 10, 20)` answering 34034;
the out-of-constraint lengths 1 and 2 at
`m = 75`, answering 75 and 5550; a
singleton range at length 1, answering 1,
and at length 3, answering 0; `n = 0`, an
empty range and a negative `n`, answering
0; `(100, 1, 10)` answering 725640181;
`(1000, 1, 2)` answering 2; and
`(50, 3, 12)` answering 949492516:
`2 10 2 2 16 26 314 4074 97240 275650
12835300 34034 75 5550 1 0 0 0 0
725640181 2 949492516`; a big case folding
the answers over 200 cases from the LCG
(seed `3700`, `n` uniform in 30..200, `m`
uniform in 4..11, `l` uniform in 1..20)
(`big case: checksum 813911873`); and 1000
random cases from the LCG (seed `3700`
fresh: `n` uniform in 1..14, `m` uniform
in 1..9, `l` uniform in 1..20)
(`1000 random cases: checksum
649574039`). Every checksum folds an answer
as `check = (check * 131 + got) %
1000000007`; answers are already below the
modulus. `zigzag_arrays_ii.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and two independent oracles. The
step oracle shares no mechanism with any
arm: it carries `up[y]` / `down[y]` forward
one length at a time using running prefix
and suffix sums -- no matrix, no
exponentiation, no explicit inner sum over
predecessors. The enumeration oracle builds
every array value by value on the small
sweep and rejects equal neighbours and
monotone triples literally. Cases are 1000
random cases from the LCG (seed `3700`, the
same generation as the harness), the 200
big harness cases, the structured harness
cases, degenerate and out-of-constraint
inputs, an exhaustive sweep of `n` in 1..7
against `m` in 1..5 (35 cases, enumeration
oracle), and constraint-scale cases where
only the star and Solution arms run:
`(10^9, 1, 75)` answering 16 and
`(999999999, 1, 75)` answering 999999991 on
the star arm, `(10^9, 1, 30)` answering 0
and `(10^9, 1, 2)` answering 2 on both, and
`(999999937, 1, 40)` answering 671781102 on
the star arm (the brute arm and the step
oracle would take about `10^9` lengths
there).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is a residue modulo `1000000007` |
| P6 | the two examples, 2 and 10, on the star arm |
| P7 | `m = 2` answers exactly 2 for every `n` in 2..39; `m = 1` answers 1 at `n = 1` and 0 at `n = 40` |
| P8 | exhaustive sweep `n` in 1..7, `m` in 1..5: star arm and step oracle both agree with literal enumeration |
| P9 | only `m` matters: shifting the whole range by 5 changes nothing |
| P10 | the star arm is deterministic |
| P11 | `n = 1` answers `m`; `n = 2` answers `m * (m - 1)` |
| P12 | in the random domain the answer is 0 exactly when `m = 1` and `n >= 2` |
| P13 | reversing the range (same `m`, mirrored `l`) is the same case |
| P14 | each generated case is in the valid domain |
| P15 | constraint scale: `(10^9, 1, 75)` answers 16 on the star arm |
| P16 | constraint scale: `(999999999, 1, 75)` answers 999999991 on the star arm |
| P17 | constraint scale: `(10^9, 1, 30)` answers 0 on the star arm |
| P18 | constraint scale: `(10^9, 1, 30)` answers 0 on the Solution arm |
| P19 | constraint scale: `(10^9, 1, 2)` answers 2 on the star and Solution arms |
| P20 | constraint scale: `(999999937, 1, 40)` answers 671781102 on the star arm |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | `n = 1`, `m = 1`, zero-answer, `m = 9` and `n = 14` inputs all actually occur among the random cases (77, 117, 108, 102 and 66) |

All 13,282 checks pass: `1000 cases:
checksum 649574039, 13282 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 16 cases
generated in the loop. The LCG seeded
`3700` (`state = (state * 1103515245 +
12345) % 2147483648`, `draw = state /
65536`) continues across cases, and each
case draws `m` uniform in 28..36 then
`n = 1000000000 - draw % 1000000`, just
below the `n` ceiling, with `l = 1` and
`r = m`. Each case runs the
symmetry-reduced matrix exponentiation --
about thirty `m` by `m` matrix
multiplications -- and generation is inside
the timed region for every implementation.
The sink folds each answer with
`fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`16 cases: checksum 536407016`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
C mirror (`clang -O3`) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Rust and
Go mirrors are untested, no Rust or Go
toolchain in this environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.3-2.6, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 22 ms |
| Rust (`rustc -O`) | 25 ms |
| Rust (`rustc -O`, overflow-checks) | 26 ms |
| C (`clang -O3`) | 16 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.67 s |
