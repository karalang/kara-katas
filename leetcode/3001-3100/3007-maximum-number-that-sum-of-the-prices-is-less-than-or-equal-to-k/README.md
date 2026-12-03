# 3007. Maximum Number That Sum of the Prices Is Less Than or Equal to K

You are given an integer `k` and an integer `x`. The price of a number
`num` is calculated by the count of set bits at positions `x`, `2x`,
`3x`, etc., in its binary representation, starting from the least
significant bit, which is position 1.

The **accumulated price** of `num` is the total price of numbers from
`1` to `num`. `num` is considered **cheap** if its accumulated price is
less than or equal to `k`.

Return *the **greatest** cheap number*.

```
k = 9, x = 1  ->  6
k = 7, x = 2  ->  9
```

**Constraints:** `1 <= k <= 10^15`; `1 <= x <= 8`.

## Approaches

| file | mechanism |
|---|---|
| `cheap.kara` ★ | the prices of 1 to n summed bit by bit, since bit j is set in 2^j of every 2^(j + 1) numbers counting up from 0, and only bits j + 1 a multiple of x are priced; the total only grows with n, so a binary search finds the largest n it keeps within k. O(60^2) |
| `cheap_greedy.kara` | the answer built a bit at a time from the top: with the bits taken so far fixing a prefix p, the next 2^j numbers from p cost 2^j for each priced bit p already holds, plus 2^(j - 1) for each priced bit below j; the bit is taken while the running total of 0 to the block's end stays within k, and the largest A whose 0 to A - 1 stays within k gives A - 1. O(60) |
| `cheap_digits.kara` | the prices of 0 to n by a walk over n's bits from the top: each set bit splits off a block of the numbers below n with that bit clear, costing the priced bits set above it once each and the priced bits below it half the block each, and n itself last; a binary search over n. O(60^2) |
| `cheap_memo.kara` | the prices of 0 to n by a digit DP over n's bits from the top, memoized in a `Map[(i64, bool), (i64, i64)]` on the bit and whether still tight against n, each state returning how many numbers it completes and their priced bits; a galloping search doubles n until the total passes k, then halves back. O(60^2) |
| `cheap_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `check` closure summing the prices of 1 to num block by block with `std::cmp::max`, and a binary search over 1 to 2^50, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and k 1 with
x 8, where everything below 128 costs nothing; k 10^15, LeetCode's
most, with every x from 1 to 8; then a checksum over 2000 random k of 1
to 15 digits with x 1 to 8. `cheap.py` mirrors the ★ arm and its output
is byte-identical.

```
6 9 128
[44470852534271, 87743644184575, 133933641163718, 175556110774958, 223671893455685, 253657567778409, 320446066360319, 343778878348159]
2000 random cases: checksum 238313179
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each number's price as its set bits i, counted from 1
at the right, with i a multiple of x, the prices of 1, 2, 3 and on
added up while the sum stays within k, and the last number added. It
draws 2000 random k of 1 to 300 with x 1 to 8, all before any arm
answers. P3 reads the prices of 1 to the answer from a table of the
literal prices summed up to 1999.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | k one more: an answer at least as large |
| P3 | k made the prices of 1 to the answer exactly: the same answer |
| P4 | x doubled, for x up to 4: an answer at least as large, since the priced bits of 2x are among those of x |
| P5 | at least 2^(x - 1) - 1, since every number below 2^(x - 1) costs nothing, and with x 1 at most k |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, answers 455217: checksum
324938863, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 is killed by a crash under both: with
tightness never released the totals stay small, so the galloping search
doubles n until the check on integer overflow stops it.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the full cycles counted over 0 to n - 1 | P1 293, P3 72, P6 293 |
| M2 | ★: the priced bits one place too high | P1 1448, P3 1429, P5 4, P6 1448 |
| M3 | greedy: the priced bits below j counted one place up | P1 1999, P3 1421, P5 103, P6 1999 |
| M4 | greedy: the built bound returned, not the number below it | P1 2000, P3 2000, P5 2, P6 2000 |
| M5 | digits: n itself never counted | P1 2000, P3 2000, P5 2, P6 2000 |
| M6 | digits: a lower priced bit counted over the whole block | P1 1797, P3 1585, P6 1797 |
| M7 | memo: tightness never released | killed under both: runtime error: integer overflow |
| M8 | memo: the priced bits one place too low | P1 1693, P3 1693, P5 103, P6 1693 |
| M9 | solution: the highest block's bit skipped | P1 866, P3 866, P5 2, P6 866 |
| M10 | solution: a sum exactly k refused | P1 1563, P3 1997, P6 1563 |

## Benchmarks

The bench draws 50000 cases, each k of 15 digits, LeetCode's most, with
x 1 to 8, all first, then answers each twice by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `50000 cases of 15 digits, 2 rounds: checksum 112065996`.

BENCHTAB

## Verification

All five arms print the same output as `cheap.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `1 << 56` and
`(n >> j) & 1 == 1` on `i64`, `((n + 1) % cycle - half).max(0)`, an `if
j > 0 { .. } else { 0 }` inside a sum, `for j in (0..56).rev()`, and a
recursive walk memoized in a `Map[(i64, bool), (i64, i64)]`, read back
by `if let Some(known) = memo.get((j, tight))` and `*known`, with its
pair taken apart by `let (count, below) = walk(..)` and `.1`.

LeetCode's Rust template took 13 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the
closure's `-> bool` went, since a closure's return type is inferred;
`&&` became `and`; `std::cmp::max(..)` became `max(..)`; `1i64 <<` lost
its suffix; `let (mut l, mut r)` became `let mut (l, r)`; the `i += x as
i64` widening went; `Solution::` took `.`. The closure reading `x` and
`k` from the method, `let mut i = x as i64` and `(l + r + 1) >> 1`
passed as written.
