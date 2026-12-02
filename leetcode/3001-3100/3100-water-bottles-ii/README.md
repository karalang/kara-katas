# 3100. Water Bottles II

You are given two integers `numBottles` and `numExchange`.

`numBottles` represents the number of full water bottles that you
initially have. In one operation, you can perform one of the following
operations:

- Drink any number of full water bottles turning them into empty
  bottles.
- Exchange `numExchange` empty bottles with one full water bottle. Then,
  increase `numExchange` by one.

Note that you cannot exchange multiple batches of empty bottles for the
same value of `numExchange`. For example, if `numBottles == 3` and
`numExchange == 1`, you cannot exchange `3` empty water bottles for `3`
full bottles.

Return *the **maximum** number of water bottles you can drink*.

```
numBottles = 13, numExchange = 6  ->  15
numBottles = 10, numExchange = 3  ->  13
```

**Constraints:** `1 <= numBottles <= 100`; `1 <= numExchange <= 100`.

## Approaches

Drinking early never hurts, since a full bottle can do nothing but be
drunk, so every arm drinks whatever is full and trades while the
empties allow; t trades cost r + (r + 1) + ... + (r + t - 1) empties.

| file | mechanism |
|---|---|
| `bottles.kara` ★ | only the empties are tracked: while they reach the rate, the trade takes rate of them, the new bottle is drunk at once (one empty back) and the rate rises. O(sqrt n) trades |
| `bottles_steps.kara` | the operations one at a time, as the statement lists them, with full, empty, rate and drunk all counted: drink one full bottle if there is one, else trade if the empties reach the rate, else stop. O(n) |
| `bottles_search.kara` | counted, not simulated: before the t-th trade the bottles drunk have left n + t - 1 empties, so t trades fit exactly when t r + t(t - 1)/2 <= n + t - 1, which only gets harder as t grows; a binary search finds the largest t. O(log n) |
| `bottles_recursive.kara` | recursive: the bottles still to come from some empties at some rate are none when the empties fall short, else one plus what follows from the empties left, the new bottle's empty and the rate one higher. O(sqrt n) deep |
| `bottles_solution.kara` | a Rust solution as LeetCode's Rust users write it: the rate a `mut` parameter, each trade folded into `empty -= num_exchange - 1`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; every pair
from 1 to 100 of each, the answers summed with a checksum; then 5000
random pairs of up to 10^4 bottles and a rate up to 100, the answers
summed and a checksum. `bottles.py` mirrors the ★ arm, and its output
is byte-identical.

```
15 13
10000 pairs up to 100: drunk 518326, checksum 709518771
5000 random pairs: drunk 25337325, checksum 31239266
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from the state (full, empty, rate) either operation may
be taken whenever it is allowed, drinking one full bottle or trading
rate empties for a full one and raising the rate, and the most bottles
any order of them drinks is searched for, memoized in a `Map`. It draws
2000 random pairs of 1 to 40 bottles and a rate of 1 to 15, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the bottles given, and exactly them when the rate is above |
| P3 | one more bottle never drinks fewer |
| P4 | a rate one higher never drinks more |
| P5 | t = answer - n trades fit, t r + t(t - 1)/2 <= n + t - 1, and t + 1 do not |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, drunk 45801: checksum 9856634,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same pairs, the same search
under `lru_cache`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a trade needing one empty more | P1 239, P5 239, P6 239 |
| M2 | ★: the traded bottle's empty not kept | P1 489, P5 489, P6 489 |
| M3 | steps: the rate raised by two | P1 679, P5 679, P6 679 |
| M4 | steps: the last full bottle left undrunk | P1 2000, P2 405, P5 2000, P6 2000 |
| M5 | search: trades capped at half the bottles | P1 21, P5 21, P6 21 |
| M6 | search: the traded bottle counted before it is drunk | P1 241, P2 47, P5 241, P6 241 |
| M7 | recursive: a trade needing one empty more | P1 239, P5 239, P6 239 |
| M8 | recursive: the traded bottle's empty not kept | P1 489, P5 489, P6 489 |
| M9 | solution: the traded bottle's empty not kept | P1 489, P5 489, P6 489 |
| M10 | solution: each trade counted twice | P1 1648, P5 1648, P6 1648 |

## Benchmarks

The statement stops at 100 bottles; the bench runs the ★ arm on 64000
pairs, pair x being 25 x bottles at a rate of 1 + x % 100, up to
1600000 bottles, in all five languages, every answer summed and folded
into the checksum. Every implementation prints `64000 pairs up to
1600000 bottles: drunk 51274069023, checksum 793139036`.

BENCHTAB

## Verification

All five arms print the same output as `bottles.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The steps arm first declared its four counters Rust's way, `let (mut
full, mut empty, mut rate, mut drunk) = ..`; `karac check` refused each
`mut` inside the pattern with E0001, and `karac fix` wrote `let mut
(full, empty, rate, drunk) = ..`, one `mut` before the whole pattern.
The other three arms of my own and the differential checked clean as
written. The harness first drew up to 10^6 bottles per random pair,
which the steps arm, one operation at a time, walks in O(n): about
2.5 * 10^9 steps for the interpreter lane, so the pairs draw up to
10^4.

LeetCode's Rust template took 5 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the `mut num_exchange`
parameter became a plain `num_exchange: i32` with `let mut
num_exchange = num_exchange;` at the body's start, as E0002 names; in
the glue `Solution::` became `Solution.` and the `as i64` on the `i32`
answer was dropped.
