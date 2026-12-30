# 3652. Best Time to Buy and Sell Stock using Strategy


You are given two integer arrays
`prices` and `strategy` of the same
length. `prices[i]` is the price of
a stock on day `i`, and
`strategy[i]` is your action on day
`i`: `-1` buys one unit, `0` holds,
and `1` sells one unit. You are
also given an even integer `k`, and
may perform at most one
modification to `strategy`: select
exactly `k` consecutive days, set
the first `k / 2` of them to `0`
(hold) and the last `k / 2` of them
to `1` (sell). The profit is the
sum of `strategy[i] * prices[i]`
over all days. Return the maximum
possible profit. There are no
constraints on budget or stock
ownership, so all buy and sell
operations are feasible regardless
of past actions.

```
prices = [4,2,8], strategy = [-1,0,1], k = 2 -> 10
prices = [5,4,3], strategy = [1,1,0], k = 2 -> 9
```

In the first example, the original
profit is `-4 + 0 + 8 = 4`, and
modifying days 0 and 1 turns the
strategy into `[0,1,1]`, with
profit `0 + 2 + 8 = 10`. In the
second, the original profit is
`5 + 4 + 0 = 9`; modifying days
0-1 gives `0 + 4 + 0 = 4` and
modifying days 1-2 gives
`5 + 0 + 3 = 8`, so the maximum is
9, achieved without any
modification.

**Constraints:** `2 <= prices.length
== strategy.length <= 10^5`, `1 <=
prices[i] <= 10^5`, `-1 <=
strategy[i] <= 1`, `2 <= k <=
prices.length`, `k` is even. The
profit can reach `10^5 * 10^5 =
10^10` in magnitude, so answers fit
in an `i64` but not an `i32`. Each
arm is `fn max_profit(prices: ref
Vec[i64], strategy: ref Vec[i64],
k: i64) -> i64` (the solution arm
as `Solution.max_profit`; the brute
arm as `max_profit_brute`). The
arms also answer the degenerate
cases outside the constraints: when
`k` is odd, `k < 2`, `k` exceeds
the number of days, or the lengths
differ, there is no valid
modification and the base profit
over the paired days is returned.

A modification only touches its
window, so the answer is the base
profit plus the best window gain,
with gain 0 standing for making no
modification. Inside a window every
old action is erased, removing
`strategy[i] * prices[i]`, and the
sell half adds `prices[i]` back.
Note the answer can still be
negative: with prices `[100,1,1,
100]`, all buys and `k = 2`, the
best window leaves `-1`.

## Approaches


The star arm carries one window
gain across the array: the first
window's gain is summed directly,
and each one-day slide applies
three updates -- the day leaving
the hold half has its old
contribution restored, the day
crossing from the sell half to the
hold half stops adding its price,
and the day entering the sell half
has its old contribution erased and
its price added. The Solution arm
never carries a gain: it builds
prefix sums of the base profit and
of the prices, then reads each
window's profit off the tables in
O(1) -- base, minus the window's
original contribution, plus the
sell half's prices -- paying O(n)
extra space. The brute arm is the
statement literally: the unmodified
profit competes against, for every
window start, a clone of the
strategy with the first half
overwritten by 0 and the second
half by 1, summed from scratch over
all days. It assumes nothing about
base profit plus gain, which is
what lets it validate the other
arms' modelling of the
modification. The differential
checks all three against an
independent oracle: a finite-state
dynamic program scanning the days
once, carrying not-started, in the
hold half, in the sell half (each
with a count of days spent), and
finished partial profits.

| file | mechanism |
|---|---|
| `max_profit.kara` ★ | base profit plus the best sliding window gain, three O(1) updates per slide, gain 0 for no modification; `O(n)` time, `O(1)` extra space |
| `max_profit_solution.kara` | the Solution template's arm: prefix sums of base profit and of prices, each window's profit read off the tables in O(1), no gain carried between windows; `O(n)` time and space |
| `max_profit_brute.kara` | literal definition: for every window start, clone the strategy, overwrite the first half with 0 and the second with 1, sum the whole profit from scratch; `O(n * k)`, small cases only |
| `differential.kara` | the three arms against an independent oracle (finite-state DP over not-started / hold-half / sell-half / finished, with day counts -- no sliding gain, no prefix tables, no clone-and-overwrite), twenty-three properties in all, plus the structured harness cases, degenerate inputs, arrays at the `n = 10^5` ceiling, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. The base
profit as `prices.iter().zip(
strategy.iter()).map(|pair| pair.0
* pair.1).sum()`, `best_gain.max(
gain)`, destructuring the zipped
iterators with `for (p, s) in
prices.iter().zip(strategy.iter())`
while pushing prefix sums,
`strategy.clone()` followed by
indexed overwrites of the clone
leaving the borrowed original
untouched, and the oracle's
`Vec.filled(half + 1, neg)` state
arrays reassigned each day were all
probed with `karac check` and runs
and work as written. No gaps
(classification: none).

All three arms print the same 3
lines. The first line is the two
examples (10, 9) plus extras, in
order: the whole array as the
window, both buys (1) and already
hold-then-sell (7); a dear middle
window between cheap buys (98);
all sells, no modification wins
(12); all holds, the window sells
the dear day (9); buys at both
ends leaving even the best answer
negative (-1); the price ceiling
(100000); a `k = 4` window over
five buys (4); tied windows (-5);
the best window at the end (62);
hold then hold modified to sell
(3); sell then hold, modification
loses (9); buy then hold modified
(1); `k = n = 4` over falling
prices, all buys (3) and already
hold-hold-sell-sell (3); minimum
prices buy-sell (1) and sell-buy
(1); an alternating strategy with
`k = 4` (9) and `k = n = 6` (15);
all holds with `k = n = 4` selling
the dear half (70); all sells with
`k = n` keeping the base (100);
and a flat buy-hold-sell (14): `10
9 1 7 98 12 9 -1 100000 4 -5 62 3
9 1 3 3 1 1 9 15 70 100 14`; a big
case folding 200 deterministic
cases on `n = 12` days,
`prices[i] = 1 + (7i + 11t) % 20`,
`strategy[i] = (3i + 5t) % 3 - 1`
and `k = 2 + 2 * (t % 5)` for `t`
in `0..200` (`big case: checksum
845392819`); and 1000 random cases
from the LCG (seed `3652`: `n`
uniform in `2..12`, `k = 2 * (1 +
draw % (n / 2))` so `k` is even and
at most `n`, prices uniform in
`1..50`, strategy uniform in
`-1..1`, drawn in that order, with
920 of the 1000 modifications
improving on the base profit, 20
answers negative and 208 cases at
`k = n`) (`1000 random cases:
checksum 84997958`). Every checksum
folds an answer as `check = (check
* 131 + ans + 1000) % 1000000007`,
the `+1000` keeping the fold
positive since random answers are
at least -600 and big-case answers
at least -240. `max_profit.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential


`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it is a
finite-state dynamic program that
scans the days once carrying four
kinds of partial profit -- window
not yet started, inside the hold
half (with a count of hold days
spent), inside the sell half (with
a count of sell days spent), and
window finished -- moving every
state forward each day by that
day's contribution under the
state's coefficient, and answering
with the best of never starting,
finishing exactly at the last day,
and having finished earlier. No
sliding gain, no prefix tables, no
clone-and-overwrite enumeration.
The brute arm, which rewrites the
strategy literally, is what
validates the shared modelling of
the modification against the
statement, and it agrees with the
oracle on every case. Cases are
1000 random cases from the LCG
(seed `3652`, the same generation
as the harness), the 200
deterministic big cases, the
structured harness cases,
degenerate inputs (a single day
with `k` beyond it, an odd `k`,
`k = 0`, `k` beyond the number of
days), and arrays at the ceiling
(`n = 10^5` days at price `10^5`:
all buys with `k = n` answering
5000000000, all buys with `k = 2`
answering -9999700000, and all
sells with `k = n` answering
10000000000; star and Solution
arms, since the brute arm's
enumeration and the oracle's
`O(n * k)` states are for small
cases). The checksum folds in each
oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal modification check) |
| P4 | the arms agree with each other |
| P5 | the examples, 10 and 9 |
| P6 | the answer is at least the base profit and at most the sum of prices |
| P7 | scaling every price by 3 scales the answer by 3 |
| P8 | the star arm is deterministic |
| P9 | each generated case is in the valid domain |
| P10 | appending a hold day never lowers the answer |
| P11 | prepending a hold day never lowers the answer |
| P12 | an all-sell strategy earns the sum of prices |
| P13 | an all-hold strategy agrees with the oracle |
| P14 | the `k = 2` answer matches its adjacent-pair definition |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P17 | degenerate inputs against the oracle, and arrays at the `n = 10^5` ceiling on the star and Solution arms |
| P18 | raising the first price by 1 moves the answer by at most 1 |
| P19 | forcing the first day to sell never lowers the answer and raises it by at most twice its price |
| P20 | modifying the first window bounds the answer below |
| P21 | modifying the last window bounds the answer below |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | improving modifications (920), non-improving (80), negative answers (20) and `k = n` (208) all actually occur among the random cases |

All 17,699 checks pass: `1000
cases: checksum 84997958, 17699
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 200
cases generated in the loop. Each
case has `n = 20000` days drawn
from the LCG seeded `3652` (`state
= (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across cases. Per case,
in order: `k = 2 * (1 + draw %
5000)`, an even window of
`2..10000` days; then prices
uniform in `1..100000`; then
strategy uniform in `-1..1`. The
star arm sums the base profit,
builds the first window's gain, and
slides it across the array with
three O(1) updates per step, so
every case is a full generation
pass plus a full scan and no case
can finish early. Generation is
inside the timed region for every
implementation. The sink folds
every answer as `check = (check *
131 + ans + 2000000001) %
1000000007`, the offset keeping the
fold positive since `|ans| <= 20000
* 100000 = 2000000000`. Every
implementation prints `200 cases:
checksum 895824287`; that sink was
verified on the Kara bench source
(`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang
-O3`) and the Python mirror. The
Kara bench binary is built and
measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 43 ms |
| Rust (`rustc -O`) | 81 ms |
| Rust (`rustc -O`, overflow-checks) | 83 ms |
| C (`clang -O3`) | 38 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 5.41 s |
