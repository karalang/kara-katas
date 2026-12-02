# 2979. Most Expensive Item That Can Not Be Bought

You are given two **distinct** **prime** numbers `primeOne` and
`primeTwo`.

Alice and Bob are visiting a market. The market has an **infinite**
number of items, for **any** positive integer `x` there exists an item
whose price is `x`. Alice wants to buy some items from the market to
gift to Bob. She has an **infinite** number of coins in the
denomination `primeOne` and `primeTwo`. She wants to know the **most
expensive** item she can **not** buy to gift to Bob.

Return *the price of the **most expensive** item which Alice can not
gift to Bob*.

```
primeOne = 2, primeTwo = 5  ->  3
primeOne = 5, primeTwo = 7  ->  23
```

**Constraints:** `1 < primeOne, primeTwo < 10^4`; `primeOne`,
`primeTwo` are prime numbers; `primeOne * primeTwo < 10^5`.

Two different primes are coprime, so this is the Frobenius number of
two coins, which Sylvester gave as `p * q - p - q`.

## Approaches

| file | mechanism |
|---|---|
| `item.kara` ★ | Sylvester's formula, `p * q - p - q`. O(1) |
| `item_reach.kara` | the prices that can be paid marked from 0 upwards in a `Vec[bool]`, a price paid when the price one coin less is, and the largest unmarked price below `p * q` found by walking down. O(p * q) |
| `item_residues.kara` | by remainder modulo the first prime: the smallest payable price with each remainder is a multiple of the second prime, `k * q`, and the answer is p below the largest of those, found with `iter().max()`. O(p) |
| `item_count.kara` | downwards from `p * q`, each price tried by every count of the larger prime with `any`, until one has no count that leaves a multiple of the smaller. p + q prices tried, each in O(min(p, q)) |
| `item_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![false; n + 1]` filled forward from 0 by adding either prime, and the last unpaid price found by `(0..n).rev().find(\|&i\| !dp[i])`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the pair
with LeetCode's largest product, 99983 = 11 * 9089, both ways round;
then the prices' sum and a checksum over 2000 random pairs of different
primes below 10^4 with a product below 10^5. `item.py` mirrors the ★
arm and its output is byte-identical.

```
3 23
90879 90879
2000 random pairs: prices 79739332, checksum 651448207
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every price up to `p * q` tried by every count of the
first coin, the rest left for the second to divide, and the largest
that no count pays kept. It draws 2000 random pairs of different primes
below 200 with a product below 1500, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the primes given the other way round: the same price |
| P3 | the next min(p, q) prices above the answer can all be paid |
| P4 | the answer itself cannot be paid |
| P5 | from 1 to below p * q, and odd when both primes are odd |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, prices 979334: checksum
302149374, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same pairs gives the same
total and checksum. On a failure it prints the first ten and then the
count by property. The literal reading first tried every pair of coin
counts up to the price itself, which took 21 seconds even compiled; it
now tries each count of the first coin and lets the second divide what
is left, and the products stay below 1500.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first price from which all can be paid | P1 2000, P4 2000, P5 1674, P6 2000 |
| M2 | ★: only the larger prime taken off | P1 2000, P4 2000, P5 1674, P6 2000 |
| M3 | reach: the price 0 not counted as paid | P1 2000, P4 2000, P5 1674, P6 2000 |
| M4 | reach: one coin of the first prime alone not counted | P1 2000, P2 2000, P4 2000, P5 1674, P6 2000 |
| M5 | residues: the second prime taken off | P1 2000, P2 2000, P3 999, P4 2000, P5 163, P6 2000 |
| M6 | residues: the last remainder's multiple never found | P1 2000, P2 2000, P3 2000, P4 166, P5 1840, P6 2000 |
| M7 | count: the most the larger prime could take never tried | P1 2000, P4 2000, P5 731, P6 2000 |
| M8 | count: every other price skipped | P1 326, P3 326, P4 326, P5 326, P6 326 |
| M9 | solution: the cheapest price that cannot be paid | P1 1994, P3 1994, P6 1994 |
| M10 | solution: the walk started at the first prime instead of 0 | P1 2000, P2 2000, P4 2000, P5 1674, P6 2000 |

## Benchmarks

The ★ arm is a formula, so the bench makes 10^7 calls over all 31178
ordered pairs of different primes below 10^4 with a product below
10^5, each call's pair chosen by the checksum so far, so no call can be
answered before the one before it. Every implementation prints
`10000000 calls over 31178 pairs: checksum 200307083`.

BENCHTAB

## Verification

All five arms print the same output as `item.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`first.iter().max().unwrap() - prime_one` and
`(0..price / p + 1).any(|a| ..)` read as in Rust.

The count arm first tried every count of the first prime. With the
small prime first, as in 11 and 9089, each price took up to 9089 tries,
and the 2000 random pairs ran past the MIR interpreter's limit of 4 *
10^10 steps (`step limit exceeded`) after about ten minutes, and
compiled it took 14 seconds. That is the arm's cost, not a
compiler fault: it now tries the larger prime's counts, at most the
smaller prime many, and runs in 20 seconds interpreted.

LeetCode's Rust template took 8 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the two
`as usize` casts became `as i64`; `vec![false; n + 1]` became
`Vec.filled(n + 1, false)`; `|&i| !dp[i]` became `|i| not dp[i]`;
`Solution::` took `.`, and the final `as i64` went. The `as i32` on
the answer passed as written.
