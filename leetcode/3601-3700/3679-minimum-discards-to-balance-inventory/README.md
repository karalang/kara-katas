# 3679. Minimum Discards to Balance Inventory


You are given an array `arrivals`, where
`arrivals[i]` is the type of the item arriving
on day `i`, and integers `w` and `m`. Each
arriving item is either kept in inventory or
discarded. In any `w` consecutive days, at
most `m` kept items may share the same type.
Return the minimum number of discards.

```
arrivals = [1, 2, 1, 3, 1], w = 4, m = 2 -> 0
arrivals = [1, 2, 3, 3, 3, 4], w = 3, m = 2 -> 1
```

In the first example no type appears more than
twice in any 4 consecutive days, so everything
is kept. In the second, three items of type 3
arrive on days 2, 3 and 4, inside one window
of 3 days, so one of them must be discarded
and the rest can be kept.

This is a public (Medium) problem; the
statement, examples and constraints here
follow the LeetCode problem as briefed for
this kata. The constraints are `1 <=
arrivals.length <= 10^5`, `1 <= arrivals[i] <=
10^5`, `1 <= w <= arrivals.length` and `1 <= m
<= w`. Each arm is `fn
min_arrivals_to_discard(arrivals: ref
Vec[i64], w: i64, m: i64) -> i64` (the
solution arm as
`Solution.min_arrivals_to_discard`; the brute
arm as `min_arrivals_to_discard_brute`). The
arms also answer the empty array, outside the
constraints, with 0.

The whole problem is noticing that greedy is
optimal and that only the previous `w - 1`
days matter. Keep an arrival whenever fewer
than `m` items of its type were kept in the
previous `w - 1` days; discard it otherwise.
Discarding an earlier item of the type instead
can never help: a kept item stops blocking its
type exactly `w` days later, so the earliest-
kept items are the ones that expire soonest,
and swapping any earlier discard for this
arrival leaves every window no fuller. The
trap is the window edge: an item kept exactly
`w` days ago no longer counts, so a repeat
landing `w` days later is kept even at `m = 1`
-- and discarded items never enter the count
at all.

## Approaches


The star arm runs the greedy pass with a
sliding window: per-type kept counts in a
`Map`, plus a kept-flags array so the item
kept on day `i - w` can leave the window (and
decrement its type's count) before day `i` is
decided. The Solution arm makes the same
decisions but indexes a count array directly
by type, sized one past the largest arrival,
trading hashing for an `O(max type)` zeroing
pass the constraints cap at the same order as
`n`. The brute arm maintains nothing between
days: each day it recounts the kept items of
today's type in the previous `w - 1` days by
rescanning the kept flags. The differential
checks all three against an independent oracle
that remembers the days each type was kept and
keeps today exactly when the `m`-th most
recent kept day of its type is at least `w`
days back.

| file | mechanism |
|---|---|
| `min_discards.kara` ★ | sliding window: per-type kept counts in a `Map` plus kept flags, the day `i - w` item expiring before day `i` is decided; expected `O(n)` time, `O(n)` space |
| `min_discards_solution.kara` | the Solution template's arm: the same greedy decisions with counts in a direct-index array sized `max type + 1`; `O(n + max type)` time and space |
| `min_discards_brute.kara` | literal recount: each day rescans the kept flags over the previous `w - 1` days for today's type, keeping nothing between days; `O(n * w)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (per-type kept-day lists, keep iff the `m`-th most recent kept day is at least `w` days back -- no window counts, no recounts), twenty-four properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `Map[i64, i64]` with
`counts.get(x).unwrap_or(0)`, `Vec.filled(n,
false)` for the kept flags, tuple returns
`(Vec[i64], i64, i64)` destructured in the
harness, parallel `ws`/`ms` case arrays,
`arrivals.iter().max() ?? 0` and
`Vec.filled(hi + 1, 0)` with `counts[x] += 1`
/ `-= 1` in the Solution arm, and `Map[i64,
Vec[i64]]` with
`last.get(x).cloned().unwrap_or([])`,
`Vec.filled(n, 7)` and `m.min(n % w)` in the
differential were all probed with `karac
check` and runs and work as written. Writing
the oracle's lookup without `.cloned()` is
rejected with a diagnostic pointing at
`.cloned()` -- a guided rejection, not a gap.
No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
space-separated: the examples `[1, 2, 1, 3,
1]` with `w = 4, m = 2` and `[1, 2, 3, 3, 3,
4]` with `w = 3, m = 2`; the empty array and a
lone 7, both with `w = m = 1`; `[5, 5]` with
`w = 2` and `m = 1`, then `m = 2`; `[5, 5, 5]`
with `w = 2, m = 1` and with `w = 3, m = 2`;
four 1s with `w = 3, m = 1`; alternating 1, 2
with `w = 3, m = 1`; `[1, 2, 3, 1, 2, 3]` with
`w = 3, m = 1`, where every repeat lands
exactly `w` days later and is kept; three
100000s at the type ceiling with `w = 3, m =
2`; `[1, 1, 2, 1, 1]` with `w = 2, m = 1`;
five 3s with `w = 4, m = 3`; `[1, 2, 3, 4, 5]`
all distinct with `w = 5, m = 1`; `[2, 2, 1,
2, 2]` with `w = 4, m = 2`; alternating 1, 3
with `w = 4, m = 2`; and four 9s with `w = m =
1`, where the window is a single day and
nothing is discarded: `0 1 0 0 1 0 1 1 2 2 0 1
2 1 0 1 0 0`; a big case of 200 deterministic
cases, case `t` of length `6 + t % 7` with `w
= 2 + (7 * t) % (n - 1)`, `m = 1 + t % 2` and
element `i` equal to `1 + (37 * i + 11 * t) %
3` -- 106 cases answer 0 and 94 answer more
(`big case: checksum 218914820`); and 1000
random cases from the LCG (seed `3679`: length
uniform in `1..12`, a type count uniform in
`1..4`, `w` uniform in `1..n`, `m` uniform in
`1..w`, each arrival uniform in `1..types` --
620 cases answer 0, 380 answer more, `w` is 1
in 242 and `n` in 248, `m` is 1 in 457 and `w`
in 450, and 242 draw from a single type)
(`1000 random cases: checksum 440558390`).
Every checksum folds each answer as `check =
(check * 131 + ans) % 1000000007`.
`min_discards.py` mirrors the ★ arm and its
output is byte-identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it maintains
no sliding-window counts as in the star and
Solution arms, and it recounts no window as in
the brute arm. Instead it remembers, per type,
the days its items were kept, and keeps
today's item exactly when the `m`-th most
recent kept day of its type is at least `w`
days back (or fewer than `m` were ever kept)
-- a lookback at kept positions rather than a
count over a window. Cases are 1000 random
cases from the LCG (seed `3679`, the same
generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and boundary
inputs (the empty array, and the type ceiling
`100000`). The checksum folds each oracle
answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples |
| P6 | the answer is between 0 and `n` |
| P7 | the oracle's kept set is valid: every `w` consecutive days hold at most `m` kept items of any one type, checked window by window |
| P8 | every discarded day was blocked by exactly `m` kept items of its type in the previous `w - 1` days, so the kept set cannot be grown greedily |
| P9 | kept plus discarded is `n` |
| P10 | relabelling every type by +1000 leaves the answer unchanged |
| P11 | with `m = w` the cap can never bind and the answer is 0 |
| P12 | with `w = m = 1` the answer is 0 |
| P13 | a larger `m` does not increase the discards |
| P14 | a larger `w` does not decrease the discards |
| P15 | appending a brand-new type leaves the answer unchanged |
| P16 | prepending a brand-new type leaves the answer unchanged |
| P17 | a single type matches the closed form: `m` kept per block of `w` days |
| P18 | all-distinct types answer 0 even at `m = 1` |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain (`1 <= n <= 12`, `1 <= types <= 4`, `1 <= w <= n`, `1 <= m <= w`, arrivals in `1..types`) |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and boundary inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum, and zero and positive answers, `w = 1` and `w = n`, `m = 1` and `m = w`, and single-type draws all actually occur among the random cases (620, 380, 242, 248, 457, 450 and 242) |

All 19,684 checks pass: `1000 cases: checksum
440558390, 19684 checks over 3 arms: 0
failures`. The checksum folds each oracle
answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 20 cases generated
in the loop. Each case is 100000 arrivals --
the length ceiling -- drawn from about 100
types by the LCG seeded `3679` (`state =
(state * 1103515245 + 12345) % 2147483648`,
continuing across cases, one step per arrival
giving type `1 + (state / 65536) % 100`), with
`w = 1000` and `m = 5`: a type expects about
10 arrivals per window against a cap of 5
kept, so over half of all arrivals are
discarded (about 56237 per case) and both the
keep and discard paths run hot. Each case runs
the full star arm, the sliding-window `Map`
counts with kept flags; generation is inside
the timed region for every implementation. The
sink folds every answer as `check = (check *
131 + ans) % 1000000007`. Every implementation
prints `20 cases: checksum 477204635`; that
sink was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the overflow-
checks twin), the C mirror (`clang -O3`, with
the window counts in a small open-addressing
table and the arrivals and kept flags in flat
static arrays where the other mirrors allocate
per case) and the Python mirror. The Kara
bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.9-2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 223 ms |
| Rust (`rustc -O`) | 128 ms |
| Rust (`rustc -O`, overflow-checks) | 124 ms |
| C (`clang -O3`) | 47 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.28 s |
