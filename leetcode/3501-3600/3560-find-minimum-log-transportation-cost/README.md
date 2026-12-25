# 3560. Find Minimum Log Transportation Cost

You are given two logs of lengths
`n` and `m` and three trucks, each
of capacity `k` and each carrying a
single piece. A log of length `x`
may be cut into two pieces `a` and
`b` with `a + b = x`, at a cost of
`a * b`; an uncut log costs 0.
Return the minimum total cost of
transporting both logs. The input
is guaranteed to be transportable
with the three trucks.

```
n = 6, m = 5, k = 5 -> 5
n = 4, m = 4, k = 6 -> 0
```

In the first example the log of
length 6 must be cut; cutting it
into 1 and 5 costs `1 * 5 = 5` and
the pieces 1, 5 and the uncut 5
fill the three trucks. In the
second both logs already fit, so
no cut is needed.

**Constraints:** `2 <= k <= 10^5`,
`1 <= n, m <= 2k`, and the logs are
guaranteed transportable. Each arm
is `fn min_cutting_cost(n: i64, m:
i64, k: i64) -> i64` (the solution
arm as `Solution.min_cutting_cost`;
the brute arm as
`min_cutting_cost_brute`), keeping
LeetCode's own method name
(`minCuttingCost`) for the question.
The answer is at most `k * k <=
10^10`, so it fits comfortably in
an `i64`.

## Approaches

Transportability is the whole
structure of the problem. If both
logs were longer than `k`, each
would need a cut, giving four
pieces for three trucks -- so at
most one log exceeds `k`, the
shorter log always rides whole, and
since each log is at most `2k`, one
cut always suffices for the longer
log `x`. If `x <= k` the cost is 0.
Otherwise `x` is cut into `a` and
`x - a` with both pieces at most
`k`, so `a` lies in `[x - k, k]`;
the product `a * (x - a)` is concave
in `a`, so its minimum on that
interval is at an endpoint, giving
`k * (x - k)` -- cut off a piece of
exactly `k` (or, symmetrically,
exactly `x - k`). The balanced cut
is the most expensive, not the
cheapest, which is the one trap.
The arms differ in how much of this
they use: the closed form, a scan
of every legal cut position, and a
literal enumeration of both logs'
cut choices, so the differential
can check them against an oracle
that scores cut pairs
arithmetically.

| file | mechanism |
|---|---|
| `min_cutting_cost.kara` ★ | the closed form: with `x = n.max(m)`, return 0 when `x <= k` and `k * (x - k)` otherwise; the shorter log never enters the answer |
| `min_cutting_cost_solution.kara` | the Solution template's arm: if the longer log `x` exceeds `k`, scan every legal cut position `a` in `[x - k, k]` and keep the smallest product `a * (x - a)` via `best.min(...)`, with no concavity argument |
| `min_cutting_cost_brute.kara` | the statement literally: every choice for the first log (`a = 0` for no cut, `a` in `1..n` for a cut into `a` and `n - a`) combined with every choice for the second, the pieces listed in a `Vec`, a combination counting only with at most three pieces each at most `k`, cost the sum of the cut products; no use of the at-most-one-long-log guarantee, so this arm is `O(n * m)` |
| `differential.kara` | the three arms against an independent oracle (cut choices `a` in `0..n` and `b` in `0..m` enumerated independently and scored arithmetically -- piece count, largest piece by `max`, cost sum -- with no closed form, no longer-log-only scan and no piece list), fourteen more properties, and an exhaustive sweep of every valid triple with `k <= 12` |

Idiomatic probing notes. Probed and
working as written: the natural
`i64` methods `n.max(m)` and
`n.min(m)` (the star arm uses
`n.max(m)`, the differential also
`n.min(m)`), `best.min(cost)` for a
running minimum in the solution,
brute and oracle arms, and
`i64.MAX` as the no-candidate-yet
sentinel those arms start from.
Also probed working, though unused
here: the associated form
`i64.max(n, m)`, and `n.clamp(0, 5)`
and `n.abs()`. A `Vec[(i64, i64,
i64)]` of harness triples
destructures directly in
`for (n, m, k) in cases.iter()`,
and the bindings are copies, not
references: writing `*n` there
fails exactly with `error[E0209]:
unary '*' requires 'ref T', 'mut
ref T', or a raw pointer ('*const
T' / '*mut T'), found 'i64'; a
'i64' is copied, so drop the '*'`.
A tuple also works as a return type,
which is how `random_case` hands
back a generated triple. No silent
workarounds were needed: every
construct in the arms is the
natural spelling probed above.

All three arms print the same 3
lines: the two examples above plus
`(1, 1, 2)` and `(2, 2, 2)` (both
fit, 0), `(3, 1, 2)` (cut 1 + 2,
cost 2), `(4, 1, 2)`, `(4, 2, 2)`
and `(1, 4, 2)` (cut 2 + 2, cost 4,
in either order), `(5, 5, 5)` (0),
`(6, 1, 5)` (cut 1 + 5, cost 5),
`(10, 5, 5)` (cut 5 + 5, cost 25),
`(9, 1, 5)` (cut 4 + 5, cost 20),
`(7, 3, 4)` (cut 3 + 4, cost 12),
`(8, 2, 5)` (cut 5 + 3, cost 15),
`(101, 50, 100)` (cut 100 + 1, cost
100) and `(200, 100, 100)` (cut
100 + 100, cost 10000), in order:
`5 0 0 0 2 4 4 4 0 5 25 20 12 15
100 10000`; a big case of, for each
`k` in {2, 3, 4, 5, 7, 10, 25, 50,
100, 250, 500, 1000}, the seven
triples `(k, k, k)`, `(2k, k, k)`,
`(k, 2k, k)`, `(k + 1, k, k)`,
`(1, 2k - 1, k)`, `(2k - 1, k - 1,
k)` and `(k - 1, k - 1, k)`,
lengths at most 2000 so the brute
arm's `O(n * m)` enumeration stays
feasible, folding every answer
(`big case: checksum 926010276`);
and 1000 random cases from the LCG
(seed `3560`: `k` uniform in 2..60,
then one mode in three -- both logs
at most `k`, the first log in
`k + 1..2k` with the second at most
`k`, or the mirror image -- so
every triple is transportable and
moderate enough for the brute arm)
(`1000 random cases: checksum
440276359`). Every checksum folds
as `check = (check * 131 + got %
1000000007 + 1) % 1000000007`.
`min_cutting_cost.py` mirrors the ★
arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: the cut choices of the two
logs are enumerated independently
(`a` in `0..n`, `b` in `0..m`, with
0 meaning no cut) and each pair is
scored arithmetically -- piece count
`(1 or 2) + (1 or 2)`, largest piece
a `max` of the two logs' largest
pieces, cost the sum of the cut
products -- keeping the minimum
over pairs with at most three
pieces all at most `k`. No closed
form (the star arm), no scan of
only the longer log's legal cuts
(the Solution arm), no literal
piece list (the brute arm). 1000
random valid triples from the LCG
(seed `3560`, the same generation
as the harness), plus an exhaustive
sweep of every valid triple with
`2 <= k <= 12` and `1 <= n, m <= 2k`
(at most one log over `k`) and the
structured harness cases, each
checked against the oracle on all
three arms.

| | property |
|---|---|
| P1 | the three arms equal the oracle |
| P2 | the answer is non-negative and at most `k * k` |
| P3 | the answer is 0 exactly when both logs already fit |
| P4 | symmetry in the two logs |
| P5 | the two examples, on every arm |
| P6 | lengthening the longer log by one raises the answer by exactly `k` once it reaches `k`, and by 0 before (monotonic in the longer log, exact step) |
| P7 | a larger truck capacity never raises the answer |
| P8 | the shorter log is irrelevant while it fits: replacing it by 1 or by `k` changes nothing |
| P9 | the endpoint cut into `k` and `x - k` attains the answer when `x > k` |
| P10 | no legal cut of the longer log beats the answer |
| P11 | the answer is a multiple of `k` |
| P12 | each generated case is in the valid domain: `k` in 2..60, lengths in `1..2k`, at most one log over `k` |
| P13 | the arms agree with each other |
| P14 | scaling every length by two scales the answer by four |
| P15 | every valid triple with `k <= 12`, plus the structured cases, all arms against the oracle |

All 30,555 checks pass: `1000
cases: checksum 440276359, 30555
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on
5,000,000 valid triples generated
in the loop from the LCG (seed
`3560`): `k` uniform in 2..100000,
then one mode in three -- both logs
at most `k`, the first log in
`k + 1..2k` with the second at most
`k`, or the mirror image -- so every
triple is transportable and the
full constraint range is covered.
Generation is inside the timed
region for every implementation;
the star arm itself is O(1), so the
loop is mostly LCG and checksum
work, which is what sizes it: at
5,000,000 triples the compiled
mirrors run in the low hundreds of
milliseconds. Every implementation
prints `5000000 cases: checksum
216062394`; that sink was verified
on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang
-O3`) and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing.

BENCHTAB

Measured by hand under the build lock (load about 1.7-2.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 104 ms, Rust 105 ms (104 ms overflow-checks), C 103 ms, Python 9556 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
