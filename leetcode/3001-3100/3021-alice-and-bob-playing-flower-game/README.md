# 3021. Alice and Bob Playing Flower Game

Alice and Bob are playing a turn-based game on a circular field
surrounded by flowers. The circle represents the field, and there are
`x` flowers in the clockwise direction between Alice and Bob, and `y`
flowers in the anti-clockwise direction between them.

The game proceeds as follows:

1. Alice takes the first turn.
2. In each turn, a player must choose either the clockwise or
   anti-clockwise direction and pick one flower from that side.
3. At the end of the turn, if there are no flowers left at all, the
   **current** player captures their opponent and wins the game.

Given two integers, `n` and `m`, the task is to compute the number of
possible pairs `(x, y)` that satisfy the conditions:

- Alice must win the game according to the described rules.
- The number of flowers `x` in the clockwise direction must be in the
  range `[1, n]`.
- The number of flowers `y` in the anti-clockwise direction must be in
  the range `[1, m]`.

Return *the number of possible pairs* `(x, y)` *that satisfy the
conditions mentioned in the statement*.

```
n = 3, m = 2  ->  3
n = 1, m = 1  ->  0
```

**Constraints:** `1 <= n, m <= 10^5`.

Every turn takes one flower, so whoever moves when one is left wins:
Alice, moving first, wins exactly when `x + y` is odd.

## Approaches

| file | mechanism |
|---|---|
| `flowers.kara` ★ | of the n * m pairs, those with an odd sum: half, rounded down when n and m are both odd. O(1) |
| `flowers_parity.kara` | the odd and even counts in each lane, multiplied across: odd with even, even with odd. O(1) |
| `flowers_lanes.kara` | lane by lane: for each x, the y of the other parity, summed with `map` over `1..n + 1`. O(n) |
| `flowers_sums.kara` | by the total: for each odd total s up to n + m, the x that leave a y in range, `max(1, s - m)` to `min(n, s - 1)`, counted at once. O(n + m) |
| `flowers_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(n as i64 * m as i64) / 2`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
flowers each way, LeetCode's most, 10^5 against 1, and 99999 each way;
then the counts' sum and a checksum over 20000 random games of 1 to
1000 flowers each way. `flowers.py` mirrors the ★ arm and its output
is byte-identical.

```
3 0
5000000000 50000 4999900000
20000 random games: 2469855618 pairs, checksum 858083862
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every x and y, the game played out by search, each
turn taking one flower from either side, the player who takes the last
one winning, Alice first and both playing to win, with a `Map[(i64,
i64), bool]` memo of who wins from each position, and the pairs Alice
wins counted. It draws 2000 random games of 1 to 9 flowers each way,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | n and m swapped: the same count |
| P3 | two more flowers in the first lane: m more pairs |
| P4 | the first lane doubled: n * m pairs |
| P5 | 0 <= the count <= n * m |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 games, pairs 24104: checksum 76438648,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same games gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. A first M7, the totals started at 1, was
equivalent: the total 1 leaves no x in range, so it adds nothing. It is
replaced.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: half rounded up | P1 587, P6 587 |
| M2 | ★: half the first lane only | P1 957, P2 1477, P6 957 |
| M3 | parity: the odd count of the first lane rounded down | P1 957, P2 1477, P6 957 |
| M4 | parity: like parities paired | P1 587, P6 587 |
| M5 | lanes: the last x left out | P1 1879, P2 1569, P4 2000, P6 1879 |
| M6 | lanes: the y of the same parity | P1 587, P6 587 |
| M7 | sums: the largest total left out | P1 996, P4 1092, P6 996 |
| M8 | sums: the even totals | P1 587, P6 587 |
| M9 | solution: one lane widened, the product halved first | P1 957, P2 1477, P6 957 |
| M10 | solution: one pair too many | P1 2000, P4 2000, P6 2000 |

## Benchmarks

The bench draws 10^6 games of up to 10^5 flowers each way, LeetCode's
most, all first, then answers each 10 times by the ★ arm in all five
languages, every answer folded into the checksum. Every implementation
prints `1000000 games, 10 rounds: checksum 650466546`. The answer is
one multiply and one shift, so what this times is mostly the walk over
the games and the fold.

BENCHTAB

## Verification

All five arms print the same output as `flowers.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `n * m / 2`, a
tuple `let (odd_x, even_x) = ((n + 1) / 2, n / 2)`, a `map` closure
with an `if` as its body, and `1.max(s - m)` on an integer literal. The
differential's search took `for (nx, ny) in [(x - 1, y), (x, y - 1)]`
and a `Map` keyed by a tuple, read with `memo.get((x, y))`.

LeetCode's Rust template took 2 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`, and
`Solution::` took `.`. The `as i64` on each lane before the product,
which keeps the `i32`s from overflowing, passed as written and drew no
`lossless_cast` warning.
