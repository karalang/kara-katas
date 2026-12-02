# 2954. Count the Number of Infection Sequences

You are given an integer `n` and an array `sick` sorted in increasing
order, representing positions of infected people in a line of `n`
people.

At each step, **one** uninfected person **adjacent** to an infected
person gets infected. This process continues until everyone is
infected.

An **infection sequence** is the order in which uninfected people
become infected, excluding those initially infected.

Return the number of different infection sequences possible, modulo
`10^9 + 7`.

```
n = 5, sick = [0, 4]  ->  4
n = 4, sick = [1]     ->  3
```

**Constraints:** `2 <= n <= 10^5`; `1 <= sick.length <= n - 1`; `0 <=
sick[i] <= n - 1`; `sick` is sorted in increasing order.

## Approaches

| file | mechanism |
|---|---|
| `infect.kara` ★ | the healthy fall into gaps between the sick: (healthy)! over the product of each gap's size!, the interleavings across gaps, times 2^(size - 1) for each gap with sick on both sides, where each step takes the left or the right end. Factorials tabled, inverse factorials from one Fermat inverse. O(n + log p) |
| `infect_inverse.kara` | the inverse of every i up to n by the recurrence `inv[i] = -(p / i) * inv[p % i]`, with no exponentiation, tables of inverse factorials and powers of two, and the gaps read off `sick.windows(2)`. O(n) |
| `infect_binom.kara` | the healthy children's turns handed out gap by gap, `C(placed + size, size)` ways to interleave the next gap with those already placed, each binomial by the multiplicative formula with one Fermat inverse from a recursive `power`. O(n log p) |
| `infect_fold.kara` | the gap sizes folded into (healthy, numerator, denominator), the one division done at the end by the inverse the extended Euclidean algorithm finds. O(n + log p) |
| `infect_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `const MOD`, a `qpow(mut a, mut b)` helper, factorial tables built with `vec!`, an inverse per factorial, and the gaps off `sick.windows(2)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
children, LeetCode's most, with every 1000th sick, then with only the
first sick; then a total and a checksum over 20000 random cases of 2 to
60 children, each sick with chance 1 in 2, 5 or 20, at least one.
`infect.py` mirrors the ★ arm and its output is byte-identical.

```
4 3
590279517 1
20000 random cases: total 424324854, checksum 25611440
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the spread simulated over every set of infected
children, as a bitmask, each healthy child next to an infected one
tried as the next infected, and the sequences counted backwards from
everyone infected. It draws 1500 random cases of 1 to 10 children,
each sick with chance 1 in 2, 3 or 6, at least one, and a child to
spare for P4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the row mirrored (child i as n - 1 - i): the same count |
| P3 | one more healthy child at the right end: the count times the healthy, now one more, over the right end's new length |
| P4 | every child sick but one: exactly one sequence |
| P5 | at least 1, and never more than (healthy)! |
| P6 | each arm agrees with at least three of the other four |

At most 9 children are healthy here, so no count reaches the modulus
and P3 and P5 compare plain integers. The differential prints `1500
cases, 70750 sequences: checksum 237141610, 45000 checks over 5 arms: 0
failures` under every lane in Verification, and a Python reading over
the same cases (the spread memoised on a `frozenset`) gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left end's factorial never divided out | P1 450, P2 748, P6 450 |
| M2 | ★: an inner gap doubled once too often | P1 551, P4 807, P5 324, P6 551 |
| M3 | inverse: the recurrence's minus sign dropped | P1 619, P3 866, P5 619, P6 619 |
| M4 | inverse: the end gaps doubled too | P1 788, P3 843, P6 788 |
| M5 | binom: each binomial's denominator one along | P1 1320, P3 1500, P4 1352, P5 1076, P6 1320 |
| M6 | binom: the right end gap doubled too | P1 488, P2 748, P3 843, P6 488 |
| M7 | fold: a gap of two never doubled | P1 168, P6 168 |
| M8 | fold: one healthy child left out of the factorial | P1 1126, P3 1320, P5 349, P6 1126 |
| M9 | solution: the right end gap read one long | P1 843, P2 1047, P3 1500, P4 252, P5 332, P6 843 |
| M10 | solution: one healthy child too many in the factorial | P1 1320, P3 1500, P4 1352, P5 803, P6 1320 |

## Benchmarks

The bench draws 50 rows of 10^5 children, LeetCode's most, each sick
with chance 1 in 50, all first, then answers each twice by the ★ arm
in all five languages, each answer folded into the checksum. The
factorial tables, rebuilt on every call, are most of the work. Every
implementation prints `50 rows of 100000 children, 2 rounds: checksum
945922799`.

BENCHTAB

## Verification

All five arms print the same output as `infect.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written, the fold arm's
closure destructuring each `(size, inner)` item and its accumulator
alike. The differential's P4 first filtered the children with `|i| *i
!= spared`; over a range the item is an `i64`, not a reference, and the
check refused the `*` (E0209) with "a 'i64' is copied, so drop the
`*`", and it was dropped.

LeetCode's Rust template took 25 `karac fix` edits in one run, the
wrapper included: `qpow`'s `mut a` and `mut b` parameters became plain
ones rebound with `let mut`; `struct Solution {}` came for the `impl`;
`Vec<i32>` became `Vec[i32]`; `n as usize` and the `as usize` casts
became `as i64`, and `vec![1i64; n + 1]` became `Vec.filled(n + 1, 1)`;
the `as usize` indexes and the `i as i64` and `x as i64` widenings
went; the `&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::`
took `.`, `|&x|` lost its `&`, and the wrapper's widening `as i64`
went. `1_000_000_007`, `b & 1`, `b >>= 1` and `for w in
sick.windows(2)` passed as written.
