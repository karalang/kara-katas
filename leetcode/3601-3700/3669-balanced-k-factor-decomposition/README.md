# 3669. Balanced K-Factor Decomposition

Given two integers `n` and `k`, split `n`
into exactly `k` positive integers such that
their product is equal to `n`. Among all
possible decompositions, choose one that
minimizes the difference between the maximum
and minimum elements, and return the `k`
integers. If there are multiple valid
answers, any of them may be returned.

```
n = 100, k = 2 -> [10, 10]
n = 44, k = 3 -> [2, 2, 11]
```

In the first example `10 * 10 = 100` with
difference 0, which cannot be beaten. In the
second, the decompositions of 44 into 3
factors are `[1, 1, 44]`, `[1, 2, 22]`, `[1,
4, 11]` and `[2, 2, 11]`, with differences
43, 21, 10 and 9, so `[2, 2, 11]` is
optimal.

The statement, examples and constraints
above are as reported by public sources that
mirror the problem, cross-checked across
three of them; the constraints are `4 <= n
<= 10^5`, `2 <= k <= 5`, and `k` strictly
less than the total number of positive
divisors of `n`. That last condition
excludes primes (2 divisors) at every
allowed `k`, even though ones and `n` always
decompose; the arms answer those inputs
anyway, and the harness and differential
exercise them as out-of-guarantee cases.
Each arm is `fn min_difference(n: i64, k:
i64) -> Vec[i64]` (the solution arm as
`Solution.min_difference`; the brute arm as
`min_difference_brute`). The arms also
answer the boundary inputs outside the
constraints: `k = 1` gives `[n]`, `n = 1`
gives `k` ones, and `n <= 0` or `k <= 0`
gives the empty tuple.

Because the statement accepts any optimal
decomposition in any order (one source says
sorted, another any order), the arms would
not agree element for element unless the
answer is pinned down, so this kata
canonicalizes it: the sorted tuple, and
among optimal tuples the lexicographically
smallest. That is one of the valid answers
under either reading, it matches both
examples, and it makes the three arms, the
mirrors and the differential oracle agree
exactly. The tie is real: `(20, 4)` has
optima `[1, 1, 4, 5]` and `[1, 2, 2, 5]`,
both of range 4, and the canonical answer is
the first; the random differential cases
contain 162 such ties in 1000, by an offline
count.

The constraints are the design: `k <= 5` is
tiny and `n <= 10^5` bounds the prime
factors of `n` to at most 16 with
multiplicity, so the optimum can be found by
enumerating sorted factor tuples, by
assigning prime factors to buckets, or by
literal ordered enumeration, and the three
mechanisms check each other.

## Approaches

The star arm builds the factors in non-
decreasing order: the next factor `d` is at
least the previous one, divides the
remaining product, and satisfies `d^slots <=
remaining`, since the remaining factors are
each at least `d`. The last factor is
forced. Every sorted decomposition is
generated exactly once, in lexicographic
order, so keeping the first tuple with the
smallest range gives the canonical answer;
the root bound is what makes `(100000, 5)`
cheap, as the first factor scanned is at
most 10. The Solution arm factors `n` into
primes and assigns each prime to one of `k`
buckets starting at 1; equal primes go to
non-decreasing bucket indices so identical-
prime permutations are not re-explored, and
a branch is pruned when its largest bucket
exceeds the best range plus the floor of the
`k`-th root of `n` (the smallest final
factor is at most that root). The brute arm
is the statement literally: each factor is
chosen from every positive integer up to the
remaining product, in any order, recursing
whenever the choice divides what remains;
each completed tuple is sorted and scored by
(range, tuple). The differential checks all
three against an independent oracle that
searches by range window instead: for `R =
0, 1, 2, ...` and each divisor `lo` of `n`
with `lo^k <= n <= (lo + R)^k`, it asks
whether a decomposition fits inside `[lo, lo
+ R]`.

| file | mechanism |
|---|---|
| `min_difference.kara` ★ | non-decreasing divisor DFS with the `d^slots <= remaining` root bound, first smallest-range tuple kept; search nodes bounded by the sorted factorizations of `n`, `O(k)` space |
| `min_difference_solution.kara` | the Solution template's arm: prime-factorize `n`, assign primes to `k` buckets (equal primes to non-decreasing bucket indices), prune by largest bucket vs best range + floor `k`-th root, ties by Vec lexicographic `<`; worst-case leaves `prod C(e_i + k - 1, k - 1)` over prime exponents `e_i`, before pruning |
| `min_difference_brute.kara` | literal definition: ordered factor choices scanned from 1 to the remaining product, each completed tuple sorted and scored by (range, tuple); the first scan alone is `O(n)` |
| `differential.kara` | the three arms against an independent oracle (range-window search over divisor windows -- no tuple enumeration, no prime buckets, no ordered scan), twenty-three properties in all, plus the structured harness cases, degenerate and out-of-guarantee inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. Recursion through
`mut ref Vec[i64]` accumulators with
`push`/`pop` backtracking in the star and
brute arms; `Vec.filled(k, 1)` buckets with
in-place multiply/divide backtracking,
`clone()` + `sort()` of each candidate, and
Vec lexicographic `cand < *best` for the tie
rule in the Solution arm; the `while true`
rejection loop in the harness random-case
generator; and the oracle's divisor-window
recursion returning `bool` were all probed
with `karac check` and runs and work as
written (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
each case space-separated with cases
separated by ` | `: the examples `(100, 2)`
and `(44, 3)`; `(12, 3)`; `(4, 2)`, the
smallest `n`; `(13, 2)`, a prime outside the
divisor-count guarantee; perfect powers
`(64, 3)`, `(36, 2)`, `(81, 4)`, `(16, 4)`,
`(625, 4)`, `(59049, 5)` and `(32768, 5)`,
all answering equal factors; `(20, 4)` and
`(42, 4)`, where two optima tie on range and
the canonical rule takes the
lexicographically smaller tuple; `(72, 5)`
and `(100, 3)`; `(100000, 5)`, the `n`
ceiling; and `(99991, 2)`, a prime near the
ceiling: `10 10 | 2 2 11 | 2 2 3 | 2 2 | 1
13 | 4 4 4 | 6 6 | 3 3 3 3 | 1 1 4 5 | 1 1 6
7 | 2 2 2 3 3 | 4 5 5 | 2 2 2 2 | 5 5 5 5 |
9 9 9 9 9 | 8 8 8 8 8 | 10 10 10 10 10 | 1
99991`; a big case of 200 deterministic
cases, case `t` with `k = 2 + t % 4` (each
`k` 50 times) and `n` the product of `k`
factors `lo + ((37 * t + 53 * i) % span)`
with `(lo, span)` = `(25, 15)`, `(7, 5)`,
`(5, 3)`, `(4, 2)` for `k = 2, 3, 4, 5`, so
`n` ranges over 560..2000 and a near-
balanced decomposition exists by
construction (`big case: checksum
484383863`); and 1000 random cases from the
LCG (seed `3669`: `n` uniform in `4..200`,
`k` uniform in `2..5`, redrawn until `k` is
strictly less than the divisor count of `n`,
as the constraints guarantee -- 37 answers
have range 0, 350 contain a 1, 169 have `k =
5` and 474 have range at least 10) (`1000
random cases: checksum 109237231`). Every
checksum folds each output element `x` in
order as `check = (check * 131 + x) %
1000000007`. `min_difference.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm: it
searches by range window, trying `R = 0, 1,
2, ...` and, for each divisor `lo` of `n`
with `lo^k <= n <= (lo + R)^k` in increasing
`lo`, whether a non-decreasing decomposition
fits inside `[lo, lo + R]`, choosing each
factor from the divisors of `n` inside the
window. The first `R` admitting any window
is the optimal range, the smallest such `lo`
gives the lexicographically smallest first
factor, and factors are tried in increasing
order, so the result is the canonical tuple
-- no sorted-tuple enumeration as in the
star arm, no prime buckets as in the
Solution arm, and no ordered scan as in the
brute arm. Cases are 1000 random cases from
the LCG (seed `3669`, the same generation as
the harness), the 200 deterministic big
cases, the structured harness cases, and
degenerate and out-of-guarantee inputs (`n =
1`, primes, `k` at or past the divisor
count, `n` or `k` at the boundary, `(100000,
2)`). The checksum folds each oracle output
element as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, and the `(20, 4)` tie under the canonical rule |
| P6 | exactly `k` factors |
| P7 | the product of the factors is `n` |
| P8 | the answer is sorted non-decreasing |
| P9 | every factor is positive and divides `n` |
| P10 | the smallest factor's `k`-th power is at most `n`, the largest factor's at least `n` |
| P11 | the range beats or matches the trivial ones-and-`n` split |
| P12 | range 0 exactly when all factors are equal |
| P13 | the star arm is deterministic |
| P14 | for `k = 2`, the answer is the largest divisor at most `sqrt(n)` paired with `n / d` |
| P15 | no single prime moved from one factor to another narrows the range |
| P16 | each generated case is in the valid domain |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | degenerate and out-of-guarantee inputs, all arms against the oracle |
| P19 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P20 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P21 | range-0 answers, answers containing a 1, `k = 5` and wide ranges all actually occur among the random cases (37, 350, 169 and 474) |
| P22 | the boundary relations `min_difference(n, 1) = [n]` and `min_difference(1, k)` = ones |
| P23 | the sum of the factors lies between `k * first` and `k * last` |

All 17,700 checks pass: `1000 cases:
checksum 109237231, 17700 checks over 3
arms: 0 failures`. The checksum folds each
oracle output element as in the harness.

## Benchmarks

The bench runs the ★ arm on 5000 cases
generated in the loop. The LCG seeded `3669`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and
each case is `n = 60000 + state % 40001` --
so `n` spans 60000..100000, the top of the
constraint range -- with `k = 5`, after one
LCG step. Each case is split by the star
arm's non-decreasing divisor search;
generation is inside the timed region for
every implementation. The sink folds every
output element `x` as `check = (check * 131
+ x) % 1000000007`. Every implementation
prints `5000 cases: checksum 674679702`;
that sink was verified on the Kara bench
source (`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`, fixed-size factor arrays) and the
Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by `scripts/new-
bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no
Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3, relative only; sink `5000 cases: checksum 674679702` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 46 ms |
| Rust (`rustc -O`) | 50 ms |
| Rust (`rustc -O`, overflow-checks) | 45 ms |
| C (`clang -O3`) | 26 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.90 s |
