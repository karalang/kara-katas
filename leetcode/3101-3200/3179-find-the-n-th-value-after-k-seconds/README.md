# 3179. Find the N-th Value After K Seconds

You are given two integers `n` and `k`. Initially, you start with an
array `a` of `n` integers where `a[i] = 1` for all `0 <= i <= n - 1`.
After each second, you simultaneously update each element to be the
sum of all its preceding elements plus the element itself. Return the
value of `a[n - 1]` after `k` seconds, modulo 10^9 + 7.

```
n = 4, k = 5  ->  56
n = 5, k = 3  ->  35
```

**Constraints:** `1 <= n, k <= 1000`.

## Approaches

Each second is a prefix sum, and `k` prefix sums of ones make the
binomial `C(n - 1 + k, k)`: the value at index `i` after `s` seconds is
the one at `i - 1` after `s` plus the one at `i` after `s - 1`, Pascal's
rule.

| file | mechanism |
|---|---|
| `value.kara` ★ | the `k` seconds played out, each a prefix sum taken in place modulo 10^9 + 7. O(n k) |
| `value_grid.kara` | the Pascal grid of `k + 1` rows by `n`, ones along both edges, filled row by row. O(n k) |
| `value_factorials.kara` | `C(n - 1 + k, k)` from factorials, the denominator inverted by Fermat's little theorem with a power by squaring. O(n + k + log p) |
| `value_inverses.kara` | the binomial built a factor at a time, `C(k + j, j) = C(k + j - 1, j - 1) (k + j) / j`, each `1 / j` from the table `inverse[j] = -(p / j) inverse[p mod j]`. O(n) |
| `value_solution.kara` | a Rust solution as LeetCode's Rust users write it: the ★'s prefix sums on `i32` with a local `const MOD`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and three
more (`n = 1, k = 1000`, one element, which never changes; `n = 1000,
k = 1`, one second, which counts the elements; `n = k = 1000`, the
constraints' largest, which needs the modulus); then 300 random pairs
with `n` and `k` from 1 to 1000 and 3000 with `n` and `k` from 1 to 30,
folded into a checksum. `value.py` mirrors the ★ arm, and its output is
byte-identical; Python's `math.comb(1999, 999)` modulo 10^9 + 7 is the
36237869 printed for `n = k = 1000`.

```
[56, 35, 1, 1000, 36237869]
3300 random pairs: value sum 936497259, checksum 227220939
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every second a new array is built from a copy of the
old one, each element the sum of all the elements up to it, with no
modulus, since the cases are small enough, and the last element after
`k` seconds is the answer. It draws 2000 random pairs with `n` and `k`
from 1 to 12, all before any arm answers.

| | property |
|---|---|
| P1 | the value is the literal reading's |
| P2 | `n` made `k + 1` and `k` made `n - 1`: the same value (when `n > 1`) |
| P3 | the value at `n - 1` plus the value one second earlier: the same value (when `n > 1` and `k > 1`) |
| P4 | one second only: `n` |
| P5 | one element more: a larger value |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, value sum 70398897: checksum
708766947, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same pairs, the same arrays built
by slicing, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one second fewer | P1 1832, P2 1672, P4 1832, P5 166, P6 1832 |
| M2 | ★: each sum one short | P1 1832, P3 1677, P4 1832, P5 2000, P6 1832 |
| M3 | grid: the earlier second read one index back | P1 1677, P2 1672, P3 1677, P6 1677 |
| M4 | grid: the row one second early read | P1 1832, P2 1672, P4 1832, P5 166, P6 1832 |
| M5 | factorials: the inverse taken to p - 1, so no division | P1 1978, P3 1677, P4 1691, P5 660, P6 1978 |
| M6 | factorials: the even bits multiplied in | P1 1978, P3 1677, P4 1691, P5 1030, P6 1978 |
| M7 | inverses: the first factor left out | P1 1832, P2 1672, P3 1677, P4 1832, P5 662, P6 1832 |
| M8 | inverses: each factor one short | P1 1832, P2 1672, P4 1832, P5 166, P6 1832 |
| M9 | solution: one second more | P1 1832, P2 1672, P4 1832, P6 1832 |
| M10 | solution: the second element never summed | P1 1832, P2 1672, P3 130, P4 1832, P5 168, P6 1832 |

## Benchmarks

The bench runs the ★ arm on 48 pairs with `n` and `k` from 900 to 1000,
near the constraints' largest, all drawn before any is answered, in all
five languages. Every implementation prints `48 pairs of n and k from
900 to 1000: value sum 156708451, checksum 863414209`.

BENCHTAB

## Verification

All five arms print the same output as `value.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 6 fixes; a second run found nothing left. `struct
Solution {}` was added; `vec![1; n as usize]` became `Vec.filled(n,
1i32)`, the cast dropped and the `1` typed so that the array stays
`i32`; and in the glue `Solution::` became `Solution.` and the `as i64`
on the result was dropped. The local `const MOD: i32 =
1_000_000_007;`, the `n as i32` and `k as i32` casts, and the `n as
usize` in `1..n as usize` and `a[n as usize - 1]` were kept as written:
neither `karac check` nor `karac fix` says anything about a `usize`
range bound or index, though design.md keeps `usize` for FFI and
indexes with `i64`.
