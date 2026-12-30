# 3699. Number of ZigZag Arrays I

You are given three integers `n`, `l` and
`r`. A ZigZag array of length `n` has every
element in `[l, r]`, no two adjacent elements
equal, and no three consecutive elements
forming a strictly increasing or strictly
decreasing sequence. Return the number of
valid ZigZag arrays, modulo `10^9 + 7`.

Constraints: `3 <= n <= 2000` and
`1 <= l < r <= 2000`.

```
n = 3, l = 4, r = 5 -> 2
n = 3, l = 1, r = 3 -> 10
```

In the first example only `[4, 5, 4]` and
`[5, 4, 5]` alternate within a width-2
range. In the second the ten arrays are
`[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`,
`[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`,
`[2, 3, 2]`, `[3, 1, 2]`, `[3, 1, 3]` and
`[3, 2, 3]` -- every length-3 array over
`[1, 3]` except the constant ones, the ones
with an equal adjacent pair, `[1, 2, 3]` and
`[3, 2, 1]`.

Each arm is
`fn zig_zag_arrays(n: i64, l: i64, r: i64)
-> i64` (the solution arm as
`Solution.zig_zag_arrays`; the brute arm as
`zig_zag_arrays_brute`). The arms also answer
outside the constraints: `n <= 0` or an empty
range (`r < l`) gives `0`, `n == 1` gives the
width `m = r - l + 1`, and width 1 with
`n >= 2` gives `0`, since adjacent elements
would have to differ. Negative endpoints are
answered by the same width rule.

Only the width `m` matters; shifting `[l, r]`
changes nothing, and neither does reflecting
it. Shift to `[0, m - 1]` and let `up[i]`
count arrays of the current length ending at
`i` whose last step rises, `down[i]` those
whose last step falls. A rise into `i` comes
from any `j < i` whose last step fell, and a
fall into `i` from any `j > i` whose last
step rose, so the directions must alternate
at every step -- that alternation is the
whole content of the two triple conditions
plus the no-equal-adjacent rule. Three traps
follow. The length-1 seed `up[i] = down[i] =
1` is fictitious but symmetric, and it makes
the `n == 1` answer double if it is not
peeled off. Width 2 answers `2` at every
length `n >= 2`, not something growing: the
two alternating arrays are the only ones.
And the answer at `n >= 2` is always even,
because the complement map `x -> l + r - x`
pairs each array with a distinct mirror; the
closed forms `m * (m - 1)` at `n == 2` and
`(m - 1) * m * (2m - 1) / 3` at `n == 3` are
both even for the same reason.

## Approaches

The star arm folds the two directions
together by that complement symmetry:
`down[i] = up[m - 1 - i]` at every length, so
`up'[i] = sum_{j < i} down[j] = sum_{t > m -
1 - i} up[t]`, a suffix sum of `up` read at
index `m - i`. One array, a reverse suffix
pass into a reused buffer and a forward copy
per round, and the answer is twice the final
sum. The Solution arm keeps both directions
explicitly, with a prefix buffer over `down`
and a suffix buffer over `up` making each
round linear. The brute arm transcribes the
recurrence with no prefix sums, no suffix
sums and no symmetry: every transition loops
over all predecessor values. The differential
checks all three against two independent
oracles: a literal enumeration that builds
arrays element by element and rejects equal
neighbours and repeated step directions, and
a pair-state DP whose state is the last two
values.

| file | mechanism |
|---|---|
| `zig_zag_arrays.kara` ★ | symmetry-folded DP: one `up` array, `up'[i]` read from a suffix-sum buffer at index `m - i`, answer twice the sum; `O(n * m)` time, `O(m)` space |
| `zig_zag_arrays_solution.kara` | the Solution template's arm: explicit `up`/`down` arrays, prefix sums of `down` and suffix sums of `up` per round; `O(n * m)` time, `O(m)` space |
| `zig_zag_arrays_brute.kara` | naive transition sums: `new_up[i]` loops over all `j < i`, `new_down[i]` over all `j > i`, no prefix/suffix buffers, no symmetry; `O(n * m^2)` time, `O(m)` space |
| `differential.kara` | the three arms against a literal enumeration oracle (backtracking over values, rejecting equal neighbours and repeated directions) and a pair-state oracle (`dp[a][b]` over the last two values), twenty-six properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, the constraint ceiling, and the 1000 random cases |

Idiomatic probing notes. `Vec.filled(m, 1)`
and `Vec.filled(m + 1, 0)` buffers, the
reverse `while` suffix pass (and
`(0..m).rev()`), `up.iter().sum()`,
`iter().fold` and `iter().scan` prefix sums,
`const MOD`, the inclusive range `l..=r`,
`%=`, slicing `pre[..m]` / `suf[1..]`, the
tuple swap `up, new_up = new_up, up`, tuple
cases `Vec[(i64, i64, i64)]` with
destructuring, `Vec[Vec[i64]]` matrices built
by pushing filled rows, and recursion with
`continue` in the enumeration oracle were all
probed with `karac check` and runs and work
as written. Two surface notes: `scan` takes
its state by value and returns
`Some((next_state, item))`, so the Rust-style
`*acc += *x` write is error `E0200`, with a
diagnostic suggesting the by-value rewrite;
and `vec![0; n]` still parses but is
deprecated in favour of `Vec.filled(n, 0)`
(classification: deprecated spelling, warning
only; no other gaps).

All three arms print the same 3 lines. The
first line is the two LeetCode examples plus
extras, answers space-separated: the examples
`(3, 4, 5)` and `(3, 1, 3)`; width 2 at
lengths 3, 4, 5 and 10; `(3, 1, 4)` and
`(4, 1, 3)`; `(5, 1, 3)` and `(6, 1, 3)`;
`(3, 1, 5)`, `(4, 1, 4)` and `(5, 1, 4)`;
the shifted widths `(3, 10, 12)` and
`(4, 7, 9)`; lengths 1 and 2 outside the
constraints, `(1, 1, 5)`, `(2, 1, 5)` and
`(2, 1, 2)`; `(6, 1, 4)`, `(7, 1, 4)` and
`(8, 1, 3)`; width 10 at lengths 3, 4, 5, 10
and 20, the last two already reduced modulo
`10^9 + 7`; `(100, 1, 100)`; length 2000 at
width 2; and `(3, 1999, 2000)` at the top of
the value range:
`2 10 2 2 2 28 16 26 42 60 62 140 2 10 16 5
20 2 314 706 110 570 3390 20634 167666512
282950446 920797500 2 2`; a big case of 200
generated cases (LCG seed `3699`, length
uniform in `3..60`, width uniform in `2..30`,
`l` uniform in `1..1970`, all inside the
constraints) (`big case: checksum
859253120`); and 1000 random cases from the
LCG (seed `3699`, fresh: length uniform in
`3..8`, width uniform in `2..5`, `l` uniform
in `1..20`, so 165 cases have length 3, 161
length 8, 232 width 2 and 263 width 5, and
every answer is even) (`1000 random cases:
checksum 390672133`). Every checksum folds
each answer with `fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. `zig_zag_arrays.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and two independent oracles. The
enumeration oracle shares no mechanism with
any arm: it builds arrays one element at a
time by recursion over the values in
`[l, r]`, rejecting a value equal to its
predecessor or continuing the previous step's
direction, and counts completed arrays -- no
DP table, no prefix or suffix sums, no
symmetry fold. It runs on the random cases
and the small structured and degenerate ones.
The pair-state oracle carries the last two
values as its state: `dp[a][b]` counts arrays
ending in the pair `(a, b)`, seeded with 1
for `a != b` at length 2, and the next value
must lie on the opposite side of `b` from
`a`, so each row of the next matrix is one
column sum of the current one. It covers the
200 big cases and the larger structured cases
the enumeration cannot reach, including
`(100, 1, 100)` and length 2000 at width 2.
Cases are 1000 random cases from the LCG
(seed `3699`, the same generation as the
harness), the 200 big cases, the structured
harness cases, degenerate and
out-of-constraint inputs (`n <= 0`, width 1,
an empty range, negative endpoints, and
literal answers at width 2000 for lengths 1,
2 and 3), and the constraint ceiling
`(2000, 1, 2000)` answering `594850306`, star
against Solution. Random-case counts are
exact, far below the modulus, so the closed
forms and monotonicity properties compare
integers, not residues. The checksum folds
each oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the enumeration oracle |
| P2 | the Solution arm's answer agrees with the enumeration oracle |
| P3 | the brute arm's answer agrees with the enumeration oracle |
| P4 | the pair-state oracle agrees with the enumeration oracle, and the arms agree with each other |
| P5 | the LeetCode examples |
| P6 | bounds: the answer is a positive even residue below `10^9 + 7` |
| P7 | translation invariance: shifting `[l, r]` up by 100, or down to `l == 1`, changes nothing |
| P8 | reflection `x -> -x` changes nothing |
| P9 | width 2 answers `2` at the case's length |
| P10 | the length-3 closed form `(m - 1) * m * (2m - 1) / 3` |
| P11 | lengths 0, 1 and 2 in closed form: `0`, `m`, `m * (m - 1)`, one per arm |
| P12 | widening the range by one value never lowers the exact count |
| P13 | lengthening by one never lowers the exact count |
| P14 | adding a value at either end of the range gives the same count |
| P15 | the no-equal-adjacent bound `m * (m - 1)^(n - 1)`, strict once `m >= 3` |
| P16 | lower bound: at least `2`, and at least `10` once width and length both reach 3 |
| P17 | the star arm is deterministic |
| P18 | arrays starting at `l` and at `r` are equally many (enumeration), neither exhausting the count |
| P19 | first step up and first step down split the count evenly (enumeration) |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the pair-state oracle, enumeration where it reaches |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracles, plus literal width-2000 answers at lengths 1, 2 and 3 |
| P23 | the 200 big cases, all arms against the pair-state oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | length-3, length-8, width-2 and width-5 inputs all actually occur among the random cases (165, 161, 232 and 263), and every answer is even |
| P26 | the constraint ceiling `(2000, 1, 2000)` answering `594850306`, star against Solution, and length 2000 at width 2 through all arms and the pair-state oracle |

All 22,777 checks pass: `1000 cases:
checksum 390672133, 22777 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases
generated in the loop. The LCG seeded `3699`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`) continues
across cases, and each case draws a length
`n` uniform in `250..500`, a width `m` uniform
in `250..500` and `l` uniform in `1..1500`, so
`r = l + m - 1` stays within the 2000 ceiling
and the 20 cases cover about 2.47 million DP
cells. Each case runs the symmetry-folded
suffix DP -- one `up` array, a reverse suffix
pass and a forward copy per round, the answer
twice the final sum; generation is inside the
timed region for every implementation. The
sink folds each answer with `fold(check,
ans)`, where `fold(check, v) = (check * 131 +
v) % 1000000007`. Every implementation prints
`20 cases: checksum 413919521`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`, with and without overflow
checks), the C mirror (`clang -O3`) and the
Python mirror. The Kara bench binary is built
and measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go mirror
is untested, no Go toolchain. No bench timings
are recorded here yet.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.3-2.6, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 18 ms |
| Rust (`rustc -O`) | 19 ms |
| Rust (`rustc -O`, overflow-checks) | 18 ms |
| C (`clang -O3`) | 18 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.35 s |
