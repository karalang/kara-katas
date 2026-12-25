# 3573. Best Time to Buy and Sell Stock V

You are given an array `prices` where
`prices[i]` is the price of a stock on day
`i`, and an integer `k`. You may complete
at most `k` transactions. A transaction is
either a normal trade -- buy on day `i`,
sell on a later day `j`, for a profit of
`prices[j] - prices[i]` -- or a short
trade -- sell on day `i`, buy back on a
later day `j`, for a profit of `prices[i]
- prices[j]`. One transaction must
complete before the next begins, and a new
transaction cannot open on the same day
the previous one closed. Return the
maximum total profit.

```
prices = [1,7,9,8,2], k = 2 -> 14
prices = [12,16,19,19,8,1,19,13,9], k = 3
  -> 36
```

In the first example, buy at `1` and sell
at `9` for `8`, then short at `8` the next
day and buy back at `2` for `6`, totalling
`14`. In the second, buy at `12` and sell
at `19` for `7`, short at `19` the next
day and buy back at `8` for `11`, then buy
at `1` the next day and sell at `19` for
`18`, totalling `36`.

**Constraints:** `2 <= n <= 1000`, `1 <=
prices[i] <= 10^9`, and `1 <= k <= n / 2`.
Each arm is `fn maximum_profit(prices: ref
Vec[i64], k: i64) -> i64` (the solution
arm as `Solution.maximum_profit`; the
brute arm as `maximum_profit_brute`),
keeping LeetCode's own method name
(`maximumProfit`) for the question. The
answer is never negative: doing nothing is
always allowed, so fewer than `k`
transactions may be used.

## Approaches

Every arm is the same state machine seen
at a different grain. A trader is flat,
holding a normal position, or holding a
short position, and has completed some
number of transactions; the one rule that
shapes everything is that no two actions
share a day, so a close and the next open
are on different days. The star arm rolls
that machine forward day by day over rows
indexed by completed transactions, the
Solution arm recurses over (day,
completed, state) with memoization, and
the brute arm enumerates the same actions
with no memo at all, so the differential
can check all three against an independent
oracle that chooses whole transactions as
intervals.

| file | mechanism |
|---|---|
| `maximum_profit.kara` ★ | rolling DP over three rows indexed by completed transactions `t`: `neutral[t]` flat, `long_pos[t]` holding a normal position, `short_pos[t]` holding a short, unreachable states at a very negative sentinel; each day's rows are computed from the previous day's rows only -- closing moves `long_pos[t]`/`short_pos[t]` into `neutral[t + 1]` at today's price, opening moves `neutral[t]` into `long_pos[t]`/`short_pos[t]` -- so an open and its close, and a close and the next open, always fall on different days; answer is the best `neutral[t]` for `t <= k`; `O(n * k)` time, `O(k)` space |
| `maximum_profit_solution.kara` | the Solution template's arm: memoized recursion over (day, done, state) with state flat/long/short, returning the best additional profit with cash flow accounted at each action (open long pays the price, close receives it, short mirrored); every action advances a day, ending still holding is invalid; one flat memo `Vec` indexed by `((day * (k + 1)) + done) * 3 + state` with a parallel `seen` `Vec`; `O(n * k)` states |
| `maximum_profit_brute.kara` | the statement literally: recursion enumerating skip/open-long/open-short when flat (opens only while fewer than `k` completed) and hold/close when holding, every action advancing a day, ending still holding invalid, no memoization, so the same (day, done, state) is recomputed exponentially often; harness keeps it on small cases |
| `differential.kara` | the three arms against an independent oracle (choose up to `k` whole intervals `[pos, j]`, `j > pos`, each worth the absolute price difference, the next interval opening at or after `j + 1`; memoized over (pos, left)), eighteen more properties, and an exhaustive sweep of every length-4 array over `[1,2,3,5]` with `k = 1` and `k = 2` plus the structured harness cases |

Idiomatic probing notes. Probed and
working as written: the three row pairs
are swapped with the multi-place
assignment `neutral, next_neutral =
next_neutral, neutral;` -- the natural
first guesses fail instructively:
`(neutral, next_neutral) = (next_neutral,
neutral)` is
`error[E_ASSIGN_TARGET_NOT_PLACE]` with a
diagnostic that itself suggests dropping
the parentheses, and
`neutral.swap(next_neutral)` resolves to
the element swap and expects `i64` indices
(`error[E0200]: expected 'i64', found
'Vec[i64]'`), so there is no whole-`Vec`
swap method; `best.max(x)`, `mn.min(x)`
and `(a - b).abs()` on `i64` values;
`Vec.filled(k + 1, neg)` and
`Vec.filled(cells, false)` for the rows
and the memo/seen tables; recursion
carrying `memo: mut ref Vec[i64]` and
`seen: mut ref Vec[bool]`, called with
`mut memo, mut seen`; a `Vec[(Vec[i64],
i64)]` of harness cases read as
`cases[i].0` and `cases[i].1`; tuple
returns `(Vec[i64], i64)` for generated
cases; and the
`Solution.maximum_profit(prices, k)` call
on the empty `struct Solution {}`. No
silent workarounds were needed: every
construct in the arms is the natural
spelling probed above.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`14` and `36`) plus
extras: a falling `[5,4,3,2,1]` with `k =
1` (one short); a rising `[1,2,3,4,5]`
with `k = 1` and with `k = 2` (the second
transaction cannot beat the single climb);
flat `[3,3,3]` with `k = 1`; the two-day
`[2,1]` and `[1,2]` with `k = 1`; the
sawtooth `[10,1,10,1,10]` with `k = 2` and
with `k = 1`; `[1,10,1,10]` with `k = 2`
(the second buy opens the day after the
first close, which is allowed);
`[1,4,2,5,3]` with `k = 2`; the extreme
`[1000000000,1]` with `k = 1` (a short
worth `999999999`); flat `[7,7]` with `k =
1`; `[5,1,5,1,5]` with `k = 2`; and
`[2,8,3,9,1,7]` with `k = 3`, in order:
`14 36 4 4 4 0 1 1 18 9 18 6 999999999 0 8
18`; a big case folding the answer for
every length-6 array over the values
`[1,2,4,7]` (4096 arrays) with `k = 2`
(`big case: checksum 119968241`); and 1000
random cases from the LCG (seed `3573`:
`n` uniform in `2..9`, then `k` uniform in
`1..n/2`, then prices uniform in `1..20`,
small enough for the brute arm) (`1000
random cases: checksum 424644015`). A
profit can exceed the checksum modulus
(the extreme extra nearly does, and `k` of
them would), so every checksum folds each
answer as `check = (check * 131 + got %
1000000007) % 1000000007`, reducing `got`
first. `maximum_profit.py` mirrors the ★
arm (the same three rolling rows and
previous-day transitions) and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
from a position `pos` with `left`
transactions remaining it either opens
nothing at `pos`, or opens at `pos` and
closes at some `j > pos`, collecting the
absolute price difference (a normal trade
when the price rose, a short when it fell)
and recursing from `j + 1`, so the next
open is strictly after the close. It is
memoized over (`pos`, `left`). No
neutral/long/short rows (the star arm), no
day-by-day cash-flow state machine (the
Solution arm), and no per-action branching
(the brute arm). Cases are 1000 random
cases from the LCG (seed `3573`, the same
generation as the harness), plus an
exhaustive sweep of every length-4 array
over `[1,2,3,5]` with `k = 1` and `k = 2`
and the structured harness cases, each
checked on all three arms.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `14` and `36`, on the star arm |
| P6 | every answer lies between `0` and `k * (max - min)` of the prices |
| P7 | every answer is at most the total variation, the sum of absolute day-to-day price changes |
| P8 | reversing the prices preserves the answer (normal and short trades swap roles) |
| P9 | shifting every price by a constant preserves the answer |
| P10 | scaling every price by `3` scales the answer by `3` |
| P11 | one transaction earns the full price range, `max - min` |
| P12 | allowing one more transaction never hurts |
| P13 | appending a repeat of the last price preserves the answer |
| P14 | prepending a repeat of the first price preserves the answer |
| P15 | each generated case is in the valid domain: `n` in `2..9`, `k` in `1..n/2`, prices in `1..20` |
| P16 | no arm mutates the caller's `prices` |
| P17 | a constant array earns `0` |
| P18 | the checksum folded from the oracle's answers is the harness random checksum |
| P19 | every length-4 array over `[1,2,3,5]` with `k = 1` and `k = 2`, plus the structured cases, all arms against the oracle |

All 17,116 checks pass: `1000 cases:
checksum 424644015, 17116 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases of `n
= 1000` prices with `k = 250` generated in
the loop from the LCG (seed `3573`,
continuing across cases): each price
combines two draws as `(hi * 32768 + lo) %
1000000000 + 1`. Generation is inside the
timed region for every implementation. The
sink folds every answer as `check = (check
* 131 + got % 1000000007) % 1000000007`,
reducing `got` first because a profit can
exceed the modulus. Every implementation
prints `40 cases: checksum 304658348`;
that sink was verified on the Kara bench
source (via `karac __mir-run`), the Rust
mirror (`rustc -O`, and with overflow
checks on), the C mirror (`clang -O3`) and
the Python mirror, and `bench.sh` checks
the compiled Kara sink against the Rust, C
and Go mirrors before timing. The Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.4-4.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 29 ms, Rust 34 ms (34 ms overflow-checks), C 31 ms, Python 10156 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
