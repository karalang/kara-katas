# 3621. Number of Integers With
Popcount-Depth Equal to K I

You are given two integers `n` and
`k`. For any positive integer `x`,
define the sequence `p0 = x`, `p(i+1)
= popcount(p(i))`, where `popcount(y)`
is the number of set bits in the
binary representation of `y`. The
sequence eventually reaches 1, and the
popcount-depth of `x` is the smallest
integer `d >= 0` with `p(d) = 1`.
Return the number of integers in the
range `[1, n]` whose popcount-depth is
exactly `k`.

```
(4, 1) = 2
(7, 2) = 3
```

In the first example, 2 (`10 -> 1`)
and 4 (`100 -> 1`) have depth 1, while
1 has depth 0 and 3 (`11 -> 2 -> 1`)
has depth 2. In the second, 3, 5 and 6
each have popcount 2, so each follows
`x -> 2 -> 1` and has depth 2; 7
follows `7 -> 3 -> 2 -> 1` and has
depth 3.

**Constraints:** `1 <= n <= 10^15`, `0
<= k <= 5`. Each arm is `fn
popcount_depth(n: i64, k: i64) -> i64`
(the solution arm as
`Solution.popcount_depth`; the brute
arm as `popcount_depth_brute`).
Degenerate inputs outside the
constraints -- `n < 1` or `k < 0` --
answer 0 in every arm. Note that `k =
5` always answers 0 even inside the
constraints: `popcount(x) <= 50` for
`x <= 10^15`, no `c <= 50` has depth
4, and depth 4 itself first occurs at
`x = 127` (`127 -> 7 -> 3 -> 2 -> 1`).

## Approaches

The whole problem collapses to one
observation: for `x > 1`, `depth(x) =
1 + depth(popcount(x))`, so apart from
`x = 1` only the popcount `c` of `x`
matters, and the answer is the count
of numbers in `[1, n]` with popcount
`c`, summed over the `c` with
`depth(c) = k - 1`. The star arm
counts those numbers combinatorially.
Walking the bits of `n` from the top,
each set bit at position `pos` offers
a branch that puts 0 there instead and
chooses the still-needed ones freely
among the `pos` lower positions,
contributing `C(pos, c - ones)` where
`ones` counts the set bits of `n`
already taken; if the walk ends with
`ones = c`, `n` itself qualifies. The
binomials come from a flat Pascal
table `comb[a * w + b] = C(a, b)`
built up to the bit length of `n` --
at most 50 rows at the `10^15`
ceiling, and the same code is exact
for any positive `i64`, since `C(63,
31)` fits. Two corrections close the
argument: `k = 0` answers 1 outright
(only `x = 1` has depth 0), and for `k
= 1` the `c = 1` count includes `x =
1`, whose depth is 0 rather than `1 +
depth(1)`, so 1 is subtracted. The
Solution arm instead runs a recursive
digit DP over the bits, `sol_dfs(pos,
ones, tight)`, memoizing loose states
in a flat `pos * 65 + ones` table and
deciding at `pos = 0` by whether
`depth(ones) = k - 1` (with `ones = 0`
excluded, since 0 is outside `[1,
n]`), then applying the same two
corrections. The brute arm assumes
none of this: it visits every `x` in
`[1, n]` and computes its depth by the
defining iteration, which is why it
cannot run at the `10^15` ceiling --
the shared harness keeps `n <= 100000`
for it, and constraint scale is
covered by the differential and the
bench. The differential checks all
three against an independent oracle
that runs an iterative tight/loose
automaton over the bits, keeping the
count of already-below-`n` prefixes at
each popcount, sharing no mechanism
with any arm.

| file | mechanism |
|---|---|
| `popcount_depth.kara` ★ | count by target popcount: for each `c` with `depth(c) = k - 1`, walk `n`'s bits adding `C(pos, c - ones)` at each set bit (flat Pascal table), plus 1 if `popcount(n) = c`; `k = 0` answers 1, `k = 1` subtracts the `x = 1` overcount; `O(bits^2)` time and space |
| `popcount_depth_solution.kara` | the Solution template's arm: recursive digit DP `sol_dfs(pos, ones, tight)` over the bits with loose states memoized flat as `pos * 65 + ones`, leaf decided by `depth(ones) = k - 1`; same `k = 0` / `k = 1` corrections; `O(bits^2)` states, `O(bits)` recursion depth |
| `popcount_depth_brute.kara` | the statement literally: every `x` in `[1, n]` has its depth computed by iterating `x = popcount(x)` until 1, counted when the depth is `k`; `O(n)` popcount iterations, small `n` only |
| `differential.kara` | the three arms against an independent oracle (iterative tight/loose bit automaton counting prefixes by popcount -- no binomial table, no recursion or memo, no per-`x` iteration), twenty-three properties in all, plus the structured harness cases, the 100 constructed big cases, an exhaustive sweep of `n` in `1..200` at `k` in `0..5`, and constraint-scale cases at `n = 10^15` and near `2^50` (star, Solution and oracle only) |

Idiomatic probing notes.
`c.count_ones()`, `(n >> pos) & 1`,
`Vec.filled(w * w, 0)` as a flat
Pascal table indexed `comb[a * w +
b]`, a `bool` tight parameter with
`let limit = if tight { ... } else { 1
}`, a `mut ref Vec[i64]` memo table
threaded through recursion, the
inclusive range `1..=n`, `Vec[(i64,
i64)]` harness cases iterated by
reference, and `shown.join(" ")` were
all probed with `karac check` and runs
and work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
two examples above (2, 3) plus extras,
in order: `n = 1` at `k = 0`, 1 and 5;
`(2, 1)` and `(3, 2)`; `(4, 2)`, where
only 3 qualifies; `(7, 3)`, where only
7 qualifies, and `(7, 1)`; `(8, 1)`,
the powers 2, 4, 8; `(15, 2)` and
`(15, 3)`; `(16, 1)`; `(31, 3)` and
`(31, 4)`, the latter 0 because depth
4 first occurs at 127; `(127, 4)`,
`(128, 4)` and `(255, 4)`; `(100, 2)`,
`(100, 3)`, `(1000, 3)` and `(1000,
4)`; `(100000, 3)` and `(100000, 4)`;
and the degenerate inputs (`n = 0`,
`n` negative, `k` negative, and `k =
6`, past every attainable depth): `2 3
1 0 0 1 1 1 1 2 3 7 4 4 11 0 1 1 8 47
46 586 113 52330 25499 0 0 0 0`; a big
case folding 100 constructed cases
(`i` in `0..100`: `n = 3000 + 271 *
i`, running to 32829, and `k = i % 6`,
cycling through every `k` in the
constraint range) (`big case: checksum
960064260`); and 1000 random cases
from the LCG (seed `3621`: `n` uniform
in `1..5000`, `k` uniform in `0..5`,
so depth 4 occurs and `k = 5` always
answers 0) (`1000 random cases:
checksum 584820730`). The structured
and big cases stay at `n <= 100000` so
the brute arm finishes the shared
harness; the `10^15` ceiling is
covered by the differential's
constraint-scale properties and by the
bench. Every checksum folds an answer
as `check = (check * 131 + ans) %
1000000007`, with a negative remainder
folded back by adding the modulus.
`popcount_depth.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it runs an iterative
tight/loose automaton over the bits of
`n`, keeping `loose[ones]`, the count
of prefixes already below `n` with
each popcount, and the popcount of the
one tight prefix that still equals
`n`; each bit shifts the loose counts
by 0 or 1 and, when `n` has a set bit,
drops the tight prefix's 0-branch into
`loose`. At the end `loose[c]`, plus 1
for `n` itself when `popcount(n) = c`,
counts the numbers in `[1, n]` with
popcount `c` -- no binomial table, no
recursion or memo, and not the brute
arm's per-`x` iteration. Cases are
1000 random cases from the LCG (seed
`3621`, the same generation as the
harness), the 100 constructed big
cases, the structured harness cases,
an exhaustive sweep of `n` in `1..200`
at every `k` in `0..5`, and
constraint-scale cases at `n = 10^15`,
`10^15 - 1`, `2^49`, `2^50 - 1` and
`999999999999989` at every `k` in
`0..5`, where only the star arm, the
Solution arm and the oracle run.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 2 and 3, on the star arm |
| P6 | the answer is between 0 and `n` |
| P7 | the depths partition `[1, n]`: answers over `k` in `0..5` sum to `n` |
| P8 | widening `n` by one adds at most the new number |
| P9 | the increment happens exactly when `depth(n + 1)`, computed literally, is `k` |
| P10 | `k = 0` counts only 1; `k = 5` and `k = 6` never occur |
| P11 | depth-1 numbers are the powers of two past 1: `m` of them up to `2^m`, `m - 1` up to `2^m - 1` |
| P12 | the depths partition `[1, 2^m - 1]` |
| P13 | the depths partition `[1, 2^m]` |
| P14 | each generated case is in the valid domain: `n` in `1..5000`, `k` in `0..5` |
| P15 | the star arm is deterministic |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 100 constructed big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every `n` in `1..200`, every `k` in `0..5`, all three arms against the oracle |
| P19 | constraint scale: `n` at and near `10^15` and `2^50`, every `k` in `0..5`, star and Solution arms against the oracle |
| P20 | known values at the ceiling: depth 0 counts 1, depth 1 counts 49 up to both `10^15` and `2^50 - 1`, depth 5 counts 0 |
| P21 | the depths partition `[1, 10^15]`: answers over `k` in `0..5` sum to `10^15` |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | zero and positive answers both occur, and every `k` in `0..5` was generated |

All 15,630 checks pass: `1000 cases:
checksum 584820730, 15630 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 10000
queries, each with `n` near the
`10^15` constraint ceiling and `k` in
`1..4`, generated in the loop from the
LCG seeded `3621` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across queries. Each query draws four
times: the first three draws combine
base 32768 into a 45-bit value `v =
(r1 * 32768 + r2) * 32768 + r3`, `n =
500000000000000 + 14 * v` (so `n` lies
in `[5 * 10^14, 9.92 * 10^14]`, always
49 or 50 bits), and `k = 1 + r4 % 4`,
covering every attainable positive
depth. Generation is inside the timed
region for every implementation. The
sink folds every answer as `check =
(check * 131 + ans) % 1000000007`.
Every implementation prints `10000
cases: checksum 835083380`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`cc -O2`) and the Python mirror. The
Kara bench binary is built with `karac
build --release` by `bench/bench.sh`
(generated by `scripts/new-bench.sh`)
and measured by the coordinator; the
Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.6-1.8, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`) | 55 ms |
| Rust (`rustc -O`) | 44 ms |
| Rust, overflow checks on | 47 ms |
| C (`clang -O3`) | 39 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 3.57 s |
