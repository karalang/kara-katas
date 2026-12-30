# 3704. Count No-Zero Pairs That Sum to N

Given a positive integer `n`, count the ordered
pairs `(a, b)` of positive integers such that `a
+ b = n` and neither `a` nor `b` contains the
digit `0` in its decimal representation. Return
the number of such pairs.

```
n = 2 -> 1
n = 3 -> 2
n = 11 -> 8
```

For `n = 2` the only pair is `(1, 1)`; for `n =
3` the pairs are `(1, 2)` and `(2, 1)`. For `n =
11` there are ten ordered pairs of positive
integers summing to 11, and the two that use
`10`, namely `(1, 10)` and `(10, 1)`, are
excluded, leaving 8.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are `2 <= n <=
10^15`. Each arm is `fn count_no_zero_pairs(n:
i64) -> i64` (the solution arm as
`Solution.count_no_zero_pairs`; the brute arm as
`count_no_zero_pairs_brute`). The arms also
answer outside the constraints: `n < 2` is `0`.
There is no modulus: the answer is at most `n -
1`, below `10^15`.

The trap is the leading zeros. A summand shorter
than `n` has zeros above its most significant
digit, and those are not digits of the number,
while a zero at or below the most significant
digit is forbidden -- so `n = 1000` answers 738,
not 0, even though every pair of shorter
summands is padded with a leading zero in the
thousands column. A second trap is the
direction: the no-zero condition is about the
decimal representation, but addition carries
from the least significant digit, so the DP runs
least-significant first and has to decide, at
each position, whether a summand is still going
or has already terminated. That is one flag per
summand: a summand is *alive* while it may still
continue, putting a digit `1..9` and staying
alive or -- except at position 0, where the
units digit of a positive number must be `1..9`
-- putting `0` and terminating, after which
every higher digit is forced to `0`. A dead
summand puts only `0`. With the carry into the
position, that is eight states, and choosing the
digit of `a` forces the digit of `b` through the
column sum. Symmetry gives a free check: pairs
`(a, b)` and `(b, a)` come in twos except for
the fixed pair `a = b = n / 2` when that is
itself no-zero, so the answer minus that fixed
point is always even.

## Approaches

The star arm iterates the digit DP over the
positions of `n`, least-significant first,
carrying a table over carry by alive_a by
alive_b (eight states, indexed `carry * 4 +
alive_a * 2 + alive_b`), seeded with both
summands alive and no carry. At each position it
chooses `da` from `a`'s allowed set -- `1..9` at
position 0 if alive, `0..9` at later positions
if alive (with `0` terminating), only `0` if
dead -- and `db` is then forced by `da + db +
carry = d + 10 * carry_out` for each `carry_out`
in `{0, 1}`, subject to `db` in `0..9` and `b`'s
alive rule. After the most significant digit,
the carry-0 states are summed, alive or not. The
Solution arm is the same state space as a
recursive digit DP memoised on `(pos, carry,
alive_a, alive_b)` in a flat array, the template
shape. The brute arm transcribes the definition
literally: enumerate `a` from `1` to `n - 1` and
test both `a` and `n - a` digit by digit, `O(n *
digits)`, which is exactly why it cannot answer
`n = 10^15`. The differential checks all three
against an independent oracle that generates
every no-zero `a < n` by appending digits `1..9`
recursively and tests the complement literally
-- no column sums, no carry, no alive flags.
Counts fit `i64` throughout: at each position at
most 11 digit pairs `(da, db)` in `0..9` satisfy
a column sum, so partial counts over 16
positions stay below `11^16`, under `4.7 *
10^16`.

| file | mechanism |
|---|---|
| `count_no_zero_pairs.kara` ★ | iterative digit DP over positions, state carry by alive_a by alive_b (8 states); `da` chosen, `db` forced by the column sum; `O(digits * 8 * 10)` time, `O(1)` space besides the digit list |
| `count_no_zero_pairs_solution.kara` | the Solution template's arm: recursive digit DP memoised on `(pos, carry, alive_a, alive_b)` in a flat array; at most `17 * 8` states |
| `count_no_zero_pairs_brute.kara` | enumerate `a` in `1..n - 1`, literal digit check on `a` and `n - a`; `O(n * digits)` time, `O(1)` space |
| `differential.kara` | the three arms against an independent recursive-generation oracle, twenty-two properties in all, the structured harness cases, degenerate and out-of-constraint inputs, an exhaustive sweep `n` in `0..150`, the 20 big cases, constraint-scale cases at `n = 10^15` (star and Solution only), and the 1000 random cases |

Idiomatic probing notes. `Vec.filled(8, 0)`
state tables swapped by assignment, a `Vec[i64]`
of digits built by `push`, `continue` inside
nested loops, `shown.join(" ")`, a `struct
Solution {}` with `impl Solution`, recursion
carrying a `ref Vec[i64]` of digits and a `mut
ref Vec[i64]` memo initialised with
`Vec.filled(..., -1)`, a `bool` helper with
early return, and recursion appending digits
into a `mut ref Vec[i64]` in the differential's
oracle were all probed with `karac check` and
runs and work as written. No gaps
(classification: none).

All three arms print the same 3 lines. The first
line is the answers of the three examples above
(1, 2, 8) plus extras, in order: the single
digits 4, 5 and 9, answering 3, 4 and 8; `n =
10` answering 9 and `n = 19` and `20` answering
16 and 18; `n = 99`, `100`, `101`, `110` and
`111` answering 80, 90, 80, 81 and 72; `n =
199`, `999`, `1000` and `1001` answering 144,
656, 738 and 656; `n = 12345` answering 5348; `n
= 99999`, `100000` and `111111` answering 42128,
47394 and 52488; and the out-of-constraint `n =
1`, `0` and `-5`, answering 0: `1 2 8 3 4 8 9 16
18 80 90 80 81 72 144 656 738 656 5348 42128
47394 52488 0 0 0`; a big case folding the
answers over 20 cases from the LCG (seed `3704`,
`n = 1 + draw % 200000`; draw is at most 32767,
so the realised `n` are at most 32768 and the
brute arm stays feasible) (`big case: checksum
263192070`); and 1000 random cases from the LCG
(seed `3704` fresh: `n = 2 + draw % 499`, in
`2..500`) (`1000 random cases: checksum
484158917`). Every checksum folds an answer as
`check = (check * 131 + got) % 1000000007`;
answers here are below `n`, so the fold is exact
in `i64`. `count_no_zero_pairs.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it generates
every no-zero number `a` with `1 <= a < n` by
appending digits `1..9` recursively -- no column
sums, no carry, no alive flags -- and counts
those whose complement `b = n - a` also has no
zero digit, tested literally. Cases are the 1000
random harness cases, the 20 big harness cases,
the structured harness cases, degenerate and
out-of-constraint inputs, an exhaustive sweep of
`n` in `0..150`, and constraint-scale cases
where only the star and Solution arms run: `n =
10^15` answering 50891681057058, `n =
999999999999999` answering 45237049828496 and `n
= 123456789012345` answering 6447709734840 on
both arms (the brute arm and the oracle would
enumerate about `10^15` values there).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and `n - 1`, and 0 when `n < 2` |
| P6 | the three examples, 1, 2 and 8, on the star arm |
| P7 | a single-digit `n` in `2..9` answers `n - 1` |
| P8 | powers of ten hardcoded: `10 -> 9`, `100 -> 90`, `1000 -> 738`, `10000 -> 5922`, `100000 -> 47394`, `1000000 -> 379170` (star and Solution) |
| P9 | exhaustive sweep `n` in `0..150`, all arms against the oracle |
| P10 | symmetry: the answer minus the fixed pair `a = b = n / 2` (when it is itself no-zero) is even |
| P11 | the star arm is deterministic |
| P12 | in the random domain the answer is always positive |
| P13 | each generated case is in the valid domain |
| P14 | the structured harness cases, all arms against the oracle |
| P15 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P16 | the 20 big cases, all arms against the oracle, folding to the harness big checksum |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P18 | `n = 2`, `n = 500`, `n < 10`, `n % 100 == 0` and even inputs all actually occur among the random cases (3, 3, 15, 7 and 489) |
| P19 | constraint scale: `n = 10^15` answers 50891681057058 on the star arm |
| P20 | constraint scale: `n = 10^15` answers 50891681057058 on the Solution arm |
| P21 | constraint scale: `n = 999999999999999` answers 45237049828496 on the star and Solution arms |
| P22 | constraint scale: `n = 123456789012345` answers 6447709734840 on the star and Solution arms |

All 10,032 checks pass: `1000 cases: checksum
484158917, 10032 checks over 3 arms: 0
failures`. The checksum folds each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 200000 cases
generated in the loop. The LCG seeded `3704`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`) continues
across cases, and each case is `n =
1000000000000000 - draw`, just below the `10^15`
ceiling (draw is at most 32767). Each case runs
the iterative digit DP over carry by alive_a by
alive_b, least-significant digit first, and
generation is inside the timed region for every
implementation. The sink folds each answer with
`fold(check, ans)`, where `fold(check, v) =
(check * 131 + v) % 1000000007`; answers are
below `10^15`, so the fold is exact in `i64`.
Every implementation prints `200000 cases:
checksum 54570291`; that sink was verified on
the Kara bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`, with
and without overflow checks), the C mirror
(`clang -O3`) and the Python mirror. The Kara
bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no Go
toolchain in this environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 321 ms |
| Rust (`rustc -O`) | 171 ms |
| Rust (`rustc -O`, overflow-checks) | 285 ms |
| C (`clang -O3`) | 155 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 37.58 s |
