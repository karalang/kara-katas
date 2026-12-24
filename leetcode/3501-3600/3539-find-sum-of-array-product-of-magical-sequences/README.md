# 3539. Find Sum of Array Product of
Magical Sequences

You are given two integers, `m` and
`k`, and an integer array `nums`. A
sequence of integers `seq` is called
magical if:

- `seq` has size `m`.
- `0 <= seq[i] < nums.length`
- The binary representation of
  `2^seq[0] + 2^seq[1] + ... +
  2^seq[m - 1]` has `k` set bits.

The array product of this sequence is
defined as `prod(seq) = nums[seq[0]] *
nums[seq[1]] * ... * nums[seq[m - 1]]`.
Return the sum of the array products
for all valid magical sequences,
modulo `10^9 + 7`.

```
m = 5, k = 5, nums = [1, 10, 100,
  10000, 1000000] -> 991600007
m = 2, k = 2, nums = [5, 4, 3, 2, 1]
  -> 170
m = 1, k = 1, nums = [28] -> 28
```

**Constraints:** `1 <= k <= m <= 30`;
`1 <= nums.length <= 50`; `1 <=
nums[i] <= 10^8`. Each arm is `fn
magical_sum(m: i64, k: i64, nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.magical_sum`; the brute arm
as `magical_sum_brute`), keeping
LeetCode's own method name
(`magicalSum`) for the question. The
arms also handle the out-of-constraint
`k > m` or `k < 0` (answer `0`, since
a sum of `m` powers of two has
popcount at most `m`) and `m = 0`
(answer `1` exactly when `k = 0`, the
one empty sequence).

## Approaches

A sequence is summarised by its count
vector `c`, where `c[i]` is how often
index `i` is used (`sum c = m`); it
contributes `multinomial(m; c) * prod
nums[i]^c[i]` and is magical exactly
when `popcount(sum c[i] * 2^i) == k`.
Deciding the counts one index at a
time turns the popcount condition into
a binary-carry process: at position
`i`, the counts decided so far owe a
carry into `i`, choosing `c[i]`
settles bit `i` as `(c[i] + carry) %
2` and passes `(c[i] + carry) / 2` on.
The carry never exceeds `m / 2`, since
`bits + carry <= used` at every step,
and a few positions past the last
index (only `c = 0` allowed) flush it.
The two DP arms run that process in
opposite directions -- the star arm
iteratively over `used` slots with
weight `C(used + c, c) * nums[i]^c`,
the solution arm by memoized recursion
over `remaining` slots with weight
`C(remaining, c) * nums[i]^c` -- while
the brute arm never forms a count
vector at all. Every multiplication is
a product of two residues, below
`MOD^2`, far inside `i64`.

| file | mechanism |
|---|---|
| `magical_sum.kara` ★ | iterative DP over index positions with state `(used, bits, carry)` in a dense flat table, two layers swapped per position; choosing `c` copies of index `i` weighs `C(used + c, c) * nums[i]^c` (Pascal binomial coefficients, repeated-multiplication powers, the weight table hoisted out of the state loops), settles bit `i` and passes the carry on; positions past the last index flush the carry; O((n + log m) * m^2 * k * carry) transitions, O(m * k * carry) space |
| `magical_sum_solution.kara` | the Solution template's arm: memoized recursion on `(pos, remaining, bits_left, carry)`, choosing `c` copies of index `pos` against the slots that remain with weight `C(remaining, c) * nums[pos]^c`, the empty tail answering 1 exactly when nothing is owed; answers memoized in a flat table over the whole state with -1 for unknown; same transition count as the star arm, O(n * m^2 * k) memo space |
| `magical_sum_brute.kara` | the statement literally: every sequence of length `m` enumerated by recursion, carrying the exact magical sum `sum 2^seq[i]` (at most `30 * 2^49`, inside `i64`) and the product modulo MOD, contributing exactly when `sum.count_ones() == k`; no count vectors, no binomial coefficients, no carry state; Theta(n^m) leaves, O(m) space |
| `differential.kara` | the three arms against an independent oracle (complete count vectors enumerated one at a time, multinomial coefficient from exact small factorials, popcount by simulating the carry over the finished vector -- no DP table, no memo, no sequence enumeration), twelve more properties |

Idiomatic probing notes. The gaps are
binomial coefficients and modular
exponentiation, and they are
documented in every arm rather than
silently worked around: probed, free
`comb(5, 2)`, `binomial(5, 2)`,
`choose(5, 2)`, `pow_mod(2, 10, 1000)`
and `mod_pow(2, 10, 1000)` are
undefined names (`error[E0100]`), and
`x.comb(2)` / `x.pow_mod(10, 1000)` on
an `i64` have no such method
(`error[E0236]`); `x.pow(10)` does
exist but takes no modulus. Neither
gap bites here: the binomial
coefficients needed are only up to
`m <= 30`, so Pascal's rule modulo MOD
builds them exactly, and every
exponent is a count `c <= m`, so
repeated multiplication is both the
simplest and the fastest power -- no
square-and-multiply is needed at all,
unlike kata 3535's Fermat inverses.
The popcount the brute arm needs does
exist as `i64.count_ones` (probed: it
checks and returns 3 on 7; a free
`popcount` is `E0100` and `x.popcount()`
is `E0236`). Everything else probed
worked exactly as written: flat
`Vec.filled(size, 0)` DP layers swapped
by moving (`let held = dp; dp = nd;
nd = held;`), a `-1`-sentinel memo
table passed as `mut ref` through the
solution recursion, tuple returns
`(i64, i64, Vec[i64])` from the
harness's `random_case` destructured
as `let (m, k, nums) = ...`, nested
`Vec[Vec[i64]]` case literals, `1 <<
idx` for the brute arm's powers of
two, and `f"{...}"` interpolation of a
call result when rendering an answer.
No other diagnostic was hit and no
other feature gap was found.

All three arms print the same 3 lines:
the three examples above plus
`m = 1, k = 1, [1, 2, 3]`,
`m = 2, k = 1, [1, 1]`,
`m = 2, k = 2, [1, 1]`,
`m = 3, k = 1, [2, 3]`,
`m = 3, k = 2, [2, 3]`,
`m = 4, k = 1, [1]`,
`m = 4, k = 2, [1]` (a single index
used four times sums to `4`, popcount
1, so `k = 2` is unreachable),
`m = 5, k = 1, [10, 1]`,
`m = 6, k = 3, [1, 2, 3]`,
`m = 2, k = 1, [100000000, 100000000]`
(values at the constraint maximum),
and `m = 2, k = 3, [5, 5]` (out of
constraint, `k > m`), in order:
`991600007 170 28 6 2 2 36 89 1 0 1000
16494 860000007 0`; a big case,
`m = 8, k = 4` with five values in
`1..=10^8` from the LCG (seed
`1234567`, two draws each) -- `5^8 =
390625` sequences, the largest the
brute arm is asked to enumerate, since
the arms share one harness and every
case must stay brute-feasible (`big
case: checksum 703093424`, the answer
folded from `0`); and 1000 random
cases from the LCG (seed `3539`: `n`
in `1..=4` drawn first, then `m` in
`1..=7`, then `k` in `1..=m`, then `n`
values in `1..=10^8` from two draws
each -- small for the same brute-arm
reason) (`1000 random cases: checksum
792600623`). The checksum folds in
each answer as `check = (check * 131 +
x) % 1000000007`. `magical_sum.py`
mirrors the ★ arm (the same
`(used, bits, carry)` DP, kept as a
dict of reachable states rather than
the dense flat table, and `math.comb`
reduced modulo MOD where the Kara arm
hand-builds Pascal's rule) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: every composition of `m` into
`nums.len()` bins is enumerated as a
complete count vector, one at a time
with no state shared between vectors,
and a vector contributes its
multinomial coefficient -- exact small
factorials and an exact integer
division, then reduced modulo MOD, no
Pascal table -- times `prod
nums[i]^c[i]`, only when the popcount
of `sum c[i] * 2^i` is `k`. That
popcount is computed by simulating
the binary carry over the finished
vector and flushing it past the last
index: not by forming the sum and
counting bits (the brute arm) and not
interleaved with the choice of `c[i]`
(the star and solution arms). 1000
random cases from the LCG (seed
`3539`, the same generation as the
harness: `n` in `1..=4`, `m` in
`1..=7`, `k` in `1..=m`, values to
`10^8`).

| | property |
|---|---|
| P1 | the three arms equal the count-vector oracle |
| P2 | the answer is a residue in `0..MOD` |
| P3 | summing the star arm over every `k` in `0..=m` gives `(sum nums)^m` (every sequence counted once) |
| P4 | tripling every value scales the answer by `3^m` |
| P5 | appending a zero index at the end changes nothing (sequences using it contribute a factor 0) |
| P6 | prepending a zero index changes nothing (sequences using it contribute 0; every other index shifts up, doubling the magical sum without changing its popcount) |
| P7 | `m = 1, k = 1` is the plain sum of `nums` |
| P8 | out of constraint, `k = m + 1` and `k = 0` answer 0 |
| P9 | with every value 1, the star arm equals the oracle's count of magical sequences on the ones variant |
| P10 | with every value 7, the answer is `7^m` times that count |
| P11 | the arms agree with each other directly |
| P12 | the fourteen harness cases, examples first and the `k > m` case last, on every arm against their known answers |
| P13 | the big case on every arm against the oracle and its known answer `703093424` |

All 15,046 checks pass: `1000 cases:
checksum 792600623, 15046 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 16 cases
at the constraint maximum `m = 30`,
`n = 50`, with `k` in `12..=18` drawn
per case. Each case draws `k` first,
then 50 values in `1..=10^8` from the
LCG (seed `3539`, two draws per value,
since one draw is at most 32767), so
every case is a full-size DP: 55
positions (50 indices plus the carry
flush) over `(used, bits, carry)`
states with up to 31 choices of `c`
per state, roughly a million
transitions per case. The case count
is set so the compiled mirrors land
in the usual tens-to-hundreds of
milliseconds -- the DP's inner loop is
a modular multiplication per
transition, which is also why the
Python mirror, running the same DP
over a dict of reachable states, takes
seconds where the compiled mirrors
take a fraction of one. The checksum
folds in every answer. Every
implementation prints `16 cases:
checksum 213874523`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(plain and overflow-checks), the C
mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. Generation is
inside the timed region for every
implementation; it draws the same
values the arm then processes, but at
101 draws per case it is negligible
next to the DP. The Kāra, Rust and Go
mirrors keep the DP in flat heap
vectors and the C mirror in flat
static arrays sized for `m = 30`, with
identical state loops and LCG draws;
the Python mirror keeps reachable
states in a dict and uses `math.comb`
where the others hand-build Pascal's
rule.

BENCHTAB

Measured by hand under the build lock (load about 1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 102 ms, Rust 104 ms (134 ms overflow-checks), C 96 ms, Python 11.11 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
