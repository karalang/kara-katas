# 3725. Count Ways to Choose Coprime Integers from Rows

Given an `m x n` integer matrix `mat`,
select exactly one integer from each row
and return the number of selections
whose greatest common divisor is exactly
`1`, modulo `1000000007`. Two selections
are different if they pick from a
different column in at least one row.

```
mat = [[2,3],[3,5]] -> 3
mat = [[6],[10],[15]] -> 1
mat = [[1,2,3]] -> 1
```

The statement and constraints were
verified against a public mirror of the
problem, and the `1000000007` modulus
against public accepted solutions; the
LeetCode examples themselves were not
publicly retrievable in this session, so
the three cases above and the structured
harness cases below are mirror-verified
(checked against a Python brute-force
enumeration, all three arms and the
differential oracle), not claimed as the
LeetCode examples -- flagged here rather
than silently assumed. Constraints: `1
<= m == mat.length <= 150`, `1 <= n ==
mat[i].length <= 150`, and `1 <=
mat[i][j] <= 150`. Each arm takes `mat:
ref Vec[Vec[i64]]` and returns `i64`
(Solution as `Solution.count_coprime`,
brute as `count_coprime_brute`).

The traps are requiring pairwise
coprimality -- only the overall gcd must
be 1, so `[[6],[10],[15]]` answers 1
although no two picks are coprime --
deduplicating equal values in a row
(columns are distinct, so
`[[1,1],[1,1]]` answers 4), forgetting
the single-row case (only the value 1
has gcd 1, so `[[1,2,3]]` answers 1),
and letting the signed Mobius sum go
negative before the final modulo.

## Approaches

The star arm is Mobius inclusion: for
each `d`, `dp[d]` is the product over
rows of that row's count of multiples of
`d`, read off a frequency table by
summing over multiples of `d`; a
selection with gcd exactly `g` is
counted by `dp[d]` for every `d`
dividing `g`, so `sum mu(d) * dp[d]`
leaves exactly the gcd-1 selections. The
Solution arm is DP over the running gcd:
`dp[g]` counts ways for the rows so far
to have gcd exactly `g`, seeded with
`dp[0] = 1`, and each row folds every
reachable `g` with every column value
into `ndp[gcd(g, x)]`. The brute arm
transcribes the definition: recurse row
by row over every column, carrying the
gcd of the picks so far, and count 1 at
the leaf exactly when it is 1. The
differential oracle enumerates
selections by mixed-radix index -- digit
`i` in base `mat[i].len()` picks the
column in row `i` -- recomputing the gcd
from scratch per index: no Mobius sum,
no gcd DP table, no recursion.

| file | mechanism |
|---|---|
| `count_ways_to_choose_coprime_integers_from_rows.kara` ★ | Mobius inclusion over divisor counts: `dp[d]` = product over rows of multiples-of-`d` counts, answer `sum mu(d) * dp[d]`; `O(m * (n + V log V))`, V = 150 |
| `count_ways_to_choose_coprime_integers_from_rows_solution.kara` | DP over the running gcd, `dp[0] = 1` seed, fold each row's columns into `ndp[gcd(g, x)]`; `O(m * V * n)` |
| `count_ways_to_choose_coprime_integers_from_rows_brute.kara` | literal recursion over column choices carrying the running gcd; exponential in `m` |
| `differential.kara` | three arms against a mixed-radix odometer oracle; structured cases, every 2x3 matrix over {1, 2, 3, 6}, every 3x2 over {1, 2, 3, 5}, every 1x4 row over {1, 2, 3, 6}, 200 big cases, 1000 random cases, 150-scale cases |

Idiomatic probing notes. Nested
`Vec[Vec[Vec[i64]]]` case literals,
`Vec.filled(mx + 1, 1)` DP tables with
indexed assignment, a `while mult <= mx`
multiples loop, plain recursion over
column choices, `struct Solution {}`
with `impl Solution`, and the shown join were probed with `karac check` and
runs and work as written; the kata
needed no workaround (classification:
none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-31); the mend loop here is
`karac check --output=json` plus `karac
fix` on copies of the star arm in `/tmp`
with likely user mistakes introduced.
Three probes were run. (1) Python
`len(mat)`: `error[E0100]: undefined
name 'len': `len` is a method:
`v.len()`` -- fix rewrote to
`mat.len()`, recheck clean. (2) Python
list-multiplication DP fill `[1] * (mx +
1)`: `error[E0208]: type 'Vec[i64]' does
not implement trait Mul; there is
deliberately no `impl Mul for Vec[T]`
-- use `a.extend(b)` to append b's
elements to a` -- the extend advice
answers a different intent (appending,
not filling) and never names
`Vec.filled(mx + 1, 1)`, the spelling
this kata uses; `karac fix` reports no
fixable diagnostics. This is the same
gap candidate already noted as unfiled
in the 3722 README (a `[x] * n` fill-
shaped `Vec * i64` error should name
`Vec.filled(n, x)`), so it is a
duplicate of that candidate, not a new
one. (3) Python `range(1, mx + 1)` as
the loop iterable: `error[E0100]:
`range(n)` is Python: Kara writes the
range `0..n` (`a..b` for `range(a,
b)`), and `(a..b).step_by(s)` for a
step` -- fix rewrote to `1..mx + 1`,
recheck clean. Gaps filed: none;
duplicate: the `Vec.filled` hint
candidate in (2), already noted unfiled
in 3722; unfiled: none new.

All three arms print the same 3 lines:
the structured cases `1 0 1 0 3 0 4 4 0
1 4 0 6 8 2 16 64 2 7 1 0 24`, a big
case of 200 matrices of 4 rows x 6
columns with values in 1..30 (LCG seed
3725; answers range 835..1296) (`big
case: checksum 907612498`), and 1000
random cases (rows in 1..6, columns in
1..4, values in 1..12, seed fresh; 154
answers zero) (`1000 random cases:
checksum 519858752`). The checksum fold
normalizes into `0..1000000007` so every
language agrees. `count_ways_to_choose_c
oprime_integers_from_rows.py` mirrors
the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and the total number of selections, and below `1000000007` |
| P6 | the structured cases (mirror-verified, see above): 1, 0, 1, 0, 3, 0, 4, 4, 0, 1, 4, 0, 6, 8, 2, 16, 64, 2, 7, 1, 0, 24 |
| P7 | exhaustive matrices: every 2x3 over {1, 2, 3, 6}, every 3x2 over {1, 2, 3, 5}, every 1x4 row over {1, 2, 3, 6} |
| P8 | the 200 big cases fold to 907612498, answers ranging 835..1296 |
| P9 | the 1000 random cases fold to 519858752 |
| P10 | 154 of the random answers are zero |
| P11 | the star arm is deterministic |
| P12-P15 | constraint scale: 150x150 ones answer 404551025 = 150^150 mod 1000000007 (star and Solution), 150x150 twos answer 0 (star and Solution), 150 rows of [6, 10, 15] repeated 50 times answer 740723155 (star and Solution), a single row 1..150 answers 1 (star), 150 single-column rows 1..150 answer 1 (star), twelve rows cycling [6], [10], [15] answer 1 (brute) |

All 59,055 checks pass: `1000 cases:
checksum 519858752, 59055 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 cases
generated in the loop, each a 60x60
matrix with values in 1..150, LCG seeded
3725 continuing across cases; generation
is inside the timed region. Every
implementation prints `100 cases:
checksum 51632376`, verified on Kara
(`karac check`, `karac run`), Rust (with
and without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-31 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.4-1.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 13 ms |
| Rust (`rustc -O`) | 12 ms |
| Rust (`rustc -O`, overflow-checks) | 14 ms |
| C (`clang -O3`) | 9 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.61 s |
