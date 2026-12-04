# 3360. Stone Removal Game

Alice and Bob take turns removing stones from a pile of `n`, Alice
first. Alice removes exactly 10 on her first turn; on every turn after,
the player removes exactly one stone fewer than the other player just
did. The player who cannot make the move due loses. Return whether
Alice wins.

```
n = 12  ->  true    (Alice takes 10; Bob cannot take 9 of the 2 left)
n = 1   ->  false   (Alice cannot take 10)
```

**Constraints:** `1 <= n <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `stones.kara` ★ | the game played out: the stones due fall from 10 by one each turn and the player to move flips, until the pile is short of what is due; Alice wins when Bob is the one left unable to move. O(1), at most 10 turns |
| `stones_formula.kara` | by formula: the first `t` turns take `10t - t(t - 1)/2` stones, so the turns played are `floor((21 - sqrt(441 - 8n)) / 2)`, worked in `f64` and cut back with `as i64`; Alice wins when that is odd. O(1) |
| `stones_recursive.kara` | by recursion on whose turn it is: the player to move wins when there are enough stones for the move due and the other player, after it, does not. O(1), at most 10 levels |
| `stones_totals.kara` | the running totals of the turns, 10, 19, 27, ..., built with `scan` over 10 down to 1, and the turns played counted as the totals no greater than `n`; Alice wins when that count is odd. O(1) |
| `stones_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut n: i32` taken down in place, the stones due in `x`, and whose turn it is kept as `turn ^= 1`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (10, just enough for Alice's first turn; 19, enough for Bob's too;
27, enough for Alice's second; and 50, the constraints' most), on one
line; then every `n` from 1 to 50 at which Alice wins; then 2000 random
`n` from 1 to 50, folded into a count and a checksum. `stones.py`
mirrors the ★ arm, and its output is byte-identical.

```
[true, false, true, false, true, true]
Alice wins at 23 of 50: [10, 11, 12, 13, 14, 15, 16, 17, 18, 27, 28, 29, 30, 31, 32, 33, 40, 41, 42, 43, 44, 49, 50]
2000 random n: 896 true, checksum 654388141
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: two players named in an array, Alice first, the one to
move removing exactly the stones due, 10 at first and then one fewer
than the other player removed; the player who cannot loses, and the
answer is whether the other one, the winner, is `"Alice"`. It draws
2000 random `n` from 1 to 50, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | false below 10, true from 10 to 18 |
| P3 | `n - 1`: the same answer, unless `n` is a running total of the turns, 10, 19, 27, 34, 40, 45 or 49, where it is the other |
| P4 | true exactly when the running totals up to `n` are odd in number |
| P5 | `n`, `n + 1` and `n + 2`, all within 50: the answer changes at most once |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 n, 896 true: checksum 654388141, 60000 checks over 5
arms: 0 failures` under every lane in Verification. A Python reading of
the same `n`, the same named players, gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M6 was first "Alice opening with 9"
(`recursive_mover_wins(n, 9)`). It crashed rather than failing a
property: from 9 the turns add to 45, so for n of 45 and up the stones
due fall to 0 and below and the recursion never ends, a stack overflow
under both backends. It was replaced by "a player with exactly the
stones due unable to move".

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each turn taking as many as the one before | P1 612, P3 306, P4 612, P6 612 |
| M2 | ★: a player with exactly the stones due unable to move | P1 263, P2 50, P3 552, P4 263, P6 263 |
| M3 | formula: the root taken from 441 - 4n | P1 1060, P2 356, P3 353, P4 1060, P6 1060 |
| M4 | formula: the turns rounded up | P1 1737, P2 723, P3 552, P4 1737, P6 1737 |
| M5 | recursive: the next turn due as many as this one | P1 612, P3 306, P4 612, P6 612 |
| M6 | recursive: a player with exactly the stones due unable to move | P1 263, P2 50, P3 552, P4 263, P6 263 |
| M7 | totals: a total equal to n not counted | P1 263, P2 50, P3 552, P4 263, P6 263 |
| M8 | totals: the turns from 9 down, not 10 | P1 777, P2 117, P3 556, P4 777, P5 44, P6 777 |
| M9 | solution: Bob's win reported as Alice's | P1 2000, P2 773, P4 2000, P6 2000 |
| M10 | solution: Alice opening with 11 | P1 749, P2 50, P3 391, P4 749, P6 749 |

## Benchmarks

The bench runs the ★ arm on 100000 random `n` from 1 to 50, the
constraints' range, drawn once; then 150 passes over all of them, in
all five languages. Every implementation prints `150 passes over 100000
n: 6890400 true, checksum 401780670`.

BENCHTAB

## Verification

All five arms print the same output as `stones.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `alice = not alice`,
`((441 - 8 * n) as f64).sqrt()` and `.floor() as i64`, a recursive
function whose body is one `and` with a `not` on the call, and `(1..11)
.rev().scan(0, |sum, take| Some((sum + take, sum + take)))` collected
and counted with `filter(..).count() % 2 == 1`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 4 fixes; a second run found nothing left. `struct Solution {}`
was added; the parameter `mut n: i32` became `n: i32` with `let mut n =
n;` as the body's first line; and in the glue `Solution::` became
`Solution.`. `turn ^= 1`, `turn == 1` and `n as i32` passed as written.
