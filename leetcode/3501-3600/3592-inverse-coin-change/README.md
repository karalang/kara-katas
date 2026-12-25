# 3592. Inverse Coin Change

You are given an integer array `numWays`
of length `n`. There is a set of distinct
coin denominations, each a positive integer
at most `n`, with an unlimited number of
coins of each denomination. For each `i`
from `1` to `n`, `numWays[i - 1]` is the
number of combinations of those coins
(order does not matter) that sum to `i`.
Return the denominations in sorted order,
or an empty array if no such set exists.

```
numWays = [0,1,0,2,0,3,0,4,0,5] -> [2,4,6]
numWays = [1,2,2,3,4] -> [1,2,5]
numWays = [1,2,3,4,15] -> []
```

In the first example no coin makes `1`, one
combination makes `2` (a coin `2`), none
makes `3`, two make `4` (`2+2` and a coin
`4`), and so on up to `[2,4,6]`. In the
second, coins `1` and `2` account for the
first four entries and amount `5` is one
combination short, forcing a coin `5`. In
the third, the first four entries force
coins `1`, `2` and `3`, which already make
`5` in five ways, so `15` at amount `5` is
unreachable and the answer is `[]`.

**Constraints:** `1 <= n <= 100`,
`0 <= numWays[i] <= 2 * 10^8`. Each arm is
`fn find_coins(num_ways: ref Vec[i64]) ->
Vec[i64]` (the solution arm as
`Solution.find_coins`; the brute arm as
`find_coins_brute`). Note the empty coin
set produces the all-zero array, so `[]`
is both its correct answer and the
impossible answer; the statement returns
`[]` either way and every arm follows it.
Denominations are a subset of `1..n`, so a
genuine entry is at most the partition
number `p(100) = 190569292` at the ceiling,
inside both the entry bound and `i64`. The
empty input (below the constraint floor)
answers `[]` in every arm.

## Approaches

Decide denominations from small to large.
When amount `i` is reached, every
denomination below `i` is already decided
and no denomination above `i` can affect
amount `i`, so the only freedom left is
denomination `i` itself, whose inclusion
adds exactly one combination to amount `i`
(the single coin `i`). That one fact drives
the star arm: maintain `dp[a]`, the
combinations summing to `a` from the coins
found so far; at amount `i` a gap of zero
against `numWays[i - 1]` excludes coin
`i`, a gap of exactly one forces it (and
the unbounded-knapsack update `dp[a] +=
dp[a - i]`), and any other gap is
impossible. Later coins never change
earlier amounts, so a completed scan
matches every entry, and the all-zero
input completes with no coins. The
Solution arm never counts combinations at
all: from `prod 1 / (1 - x^c) = sum dp[a]
x^a` the logarithmic derivative gives
divisor sums `s[m]` (the denominations
dividing `m`) forced one at a time by `m *
dp[m] = s[1] dp[m-1] + ... + s[m]`, and
`s[m]` minus the decided proper divisors
of `m` is `m` exactly when `m` is a coin,
`0` when it is not, and impossible
otherwise. The brute arm guesses whole
subsets of `{1, ..., n}` and checks each
one's counts from scratch, so the
differential can check all three against an
independent recursive-counting oracle.

| file | mechanism |
|---|---|
| `inverse_coin_change.kara` ★ | greedy reconstruction with an incremental knapsack table: scan amounts `1..n`, force coin `i` exactly when `dp[i]` is one short of `numWays[i - 1]` and apply `dp[a] += dp[a - i]` for `a >= i`, exclude it on a zero gap, return `[]` on any other gap; `O(n^2)` time |
| `inverse_coin_change_solution.kara` | the Solution template's arm: generating-function divisor sums -- `s[m]` is forced by `m * dp[m] = sum s[k] dp[m-k]`, and `s[m]` minus the already-decided proper divisors of `m` that are coins must be `m` (coin) or `0` (no coin), else `[]`; no combination is ever counted; `O(n^2)` time |
| `inverse_coin_change_brute.kara` | the statement literally: every subset of `{1, ..., n}` is enumerated as a bit mask, its counts computed from scratch with the coin-outer unbounded knapsack, and the first subset matching `numWays` exactly is returned (`[]` if none, with the empty subset matching exactly the all-zero input); no denomination is ever forced; `O(2^n * n^2)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (enumerate every subset and count combinations for each amount by plain recursion over its denominations -- take another coin of this denomination or move to the next; no knapsack table, no forced step, no divisor sums), eighteen properties in all, and an exhaustive sweep of every array of length at most 5 with entries in `0..3` plus the structured harness cases |

Idiomatic probing notes. `Vec.filled(n + 1,
0)` and `Vec.filled(n + 1, false)` build the
zeroed tables directly, `Vec[i64]` compares
with `==` elementwise (used for the
regeneration and no-mutation properties),
and an answer list prints as `f"[{parts
.join(",")}]"` over `got.iter().map(|x|
f"{*x}").collect()`, the empty list giving
`[]` with no special case. A probe of all
three idioms checked and ran as written.
No silent workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (`[2,4,6]`, `[1,2,5]`, `[]`)
plus extras, in order: `[0]` and
`[0,0,0,0]` (all zero, the empty coin set,
`[]`); `[1]` (`[1]`); `[2]` (one amount,
two ways, but the only possible coin
contributes one way, `[]`); `[0,0,1]`
(`[3]`); `[1,1,1,1]` (`[1]` alone); the
ways of `[1,2,3]` up to 6; the ways of
`[3,5]` up to 10; the ways of `[1,5,10]` up
to 10; `[1,2,2,3,5]`, the second example
with its last entry bumped by one (`[]` --
the gap at amount 5 is two, and one coin
can only add one way); `[0,2]` (`[]`);
`[1,0]` (coin 1 is forced by the first
entry and then amount 2 has a way, `[]`);
`[0,1,1]` (`[2,3]`); the ways of
`[1,2,3,4,5]` up to 10; the ways of
`[4,6,9]` up to 12; the first example with
its last entry bumped by one, forcing a
coin 10 as well (`[2,4,6,10]`); the empty
input (below the constraint floor, `[]`);
and the ways of `[1,10]` up to 10:
`[2,4,6] [1,2,5] [] [] [1] [] [] [3] [1]
[1,2,3] [3,5] [1,5,10] [] [] [] [2,3]
[1,2,3,4,5] [4,6,9] [2,4,6,10] [] [1,10]`;
a big case folding the answer for every
array of length 6 with entries in `0..2`
(729 arrays, valid and impossible alike)
(`big case: checksum 481780160`); and 1000
random cases from the LCG (seed `3592`: `n`
uniform in `1..9`, each denomination `1..n`
included with probability `1/3`, the ways
computed from that coin set, and then with
probability `1/4` one entry nudged up or
down by one, so valid inputs mix with
near-miss impossible ones) (`1000 random
cases: checksum 960205545`). Every checksum
folds an answer list as `check = (check *
131 + (len + 1)) % 1000000007` and then
`check = (check * 131 + coin) % 1000000007`
for each coin, the length prefix keeping
list boundaries (and the empty answer)
distinct. `inverse_coin_change.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm: it
enumerates every subset of `{1, ..., n}`
and counts combinations for each amount by
plain recursion over the subset's
denominations (take another coin of this
denomination, or move to the next). No
knapsack table, no forced greedy step, and
no divisor sums. Cases are 1000 random
cases from the LCG (seed `3592`, the same
generation as the harness), plus an
exhaustive sweep of every array of length
at most 5 with entries in `0..3`, the
structured harness cases, degenerate
inputs, and the `n = 100` ceiling, each
checked on all three arms where applicable
(the brute arm is not fed `n = 100`).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `[2,4,6]`, `[1,2,5]` and `[]`, on the star arm |
| P6 | bounds: the answer is strictly increasing with every coin in `1..n` |
| P7 | a non-empty answer regenerates the input exactly, and an all-zero input answers `[]` (the empty coin set) |
| P8 | truncating a solvable input to its first `m` entries keeps exactly the coins at most `m` |
| P9 | an impossible prefix (empty answer, not all zero) makes the whole input impossible |
| P10 | doubling every denomination doubles the answer: the scaled input (original ways at even amounts, zero at odd) answers the doubled coins, `[]` staying `[]` |
| P11 | extending a solvable input by the correct next entry leaves the answer unchanged, and extending an all-zero input by zero stays `[]` |
| P12 | the smallest coin is the first amount with a positive entry, and that entry is exactly `1` |
| P13 | no arm mutates the caller's `num_ways` |
| P14 | each generated case is in the valid domain: `n` in `1..9`, entries in `0..31` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every array of length at most 5 with entries in `0..3`, all arms against the oracle |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | degenerate inputs (`[]`, all-zero, small impossible) answer `[]`; at the ceiling every denomination `1..100` is recovered by the star and Solution arms (last entry `p(100) = 190569292`), bumping it by one makes both answer `[]`, and 100 zeros answer `[]` on both |

All 17,746 checks pass: `1000 cases:
checksum 960205545, 17746 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer list as in the harness.

## Benchmarks

The bench runs the ★ arm on 10000 cases of
`n = 100` (the constraint ceiling)
generated in the loop: for case `c`,
denomination `d` is a coin when `(d * 37 +
c * 101) % 11 < 3` (about 27 of the 100
denominations, a different set per case),
its ways are computed with the coin-outer
knapsack, and every tenth case has its
last entry bumped by one, which either
forces a coin 100 or makes the case
impossible depending on whether 100 was
already a coin. Generation is inside the
timed region for every implementation, so
the generation knapsack and the
reconstruction knapsack do comparable work.
The sink folds every answer list as `check
= (check * 131 + (len + 1)) % 1000000007`
and then `check = (check * 131 + coin) %
1000000007` per coin. Every implementation
prints `10000 cases: checksum 951370633`;
that sink was verified on the Kara bench
source (via `karac __mir-run`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The Go
mirror is untested, no Go toolchain. The C
mirror uses fixed-size stack arrays reused
across cases, where the other mirrors
allocate a fresh list per case, so its time
is not like-for-like on allocation.

BENCHTAB

Measured by hand under the build lock (load
about 2.3-2.5, sibling work on the same VM, so
medians are soft), one warmup then medians
of 5 whole-process runs (Python 3): Kara
35 ms, Rust 45 ms (59 ms
overflow-checks), C 25 ms, Python 2407
ms. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no
Go toolchain.
