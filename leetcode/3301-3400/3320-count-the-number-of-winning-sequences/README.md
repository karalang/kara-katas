# 3320. Count The Number of Winning Sequences

Alice and Bob play `n` rounds, in each summoning a Fire Dragon (`F`), a
Water Serpent (`W`) or an Earth Golem (`E`). The Dragon beats the Golem,
the Serpent beats the Dragon, the Golem beats the Serpent, and the
winner of a round takes a point; the same creature gives no point.
Alice's creatures are the string `s`. Bob never summons the same
creature in two rounds running. Return how many sequences Bob can play
that end with more points than Alice, modulo 10^9 + 7.

```
s = "FFF"    ->  3
s = "FWEFW"  ->  18
```

**Constraints:** `1 <= s.length <= 1000`, `s[i]` is `F`, `W` or `E`.

## Approaches

| file | mechanism |
|---|---|
| `winning.kara` ★ | a table by Bob's last creature and his lead over Alice, offset by `n`; each round every state passes to the two creatures Bob may play next, a fresh `Vec.filled` table per round, and the leads above 0 are summed at the end. O(9 n^2) |
| `winning_memo.kara` | recursion from the first round over (round, last creature, lead), memoized in one flat `Vec` inside a `struct` passed as `mut ref`; a lead the rounds left cannot lift above 0 has no way at once. The point from a `match` on `(bob - alice + 3) % 3`. O(9 n^2) |
| `winning_map.kara` | only the states that can still win: a `Map[(i64, i64), i64]` from last creature and lead to its count, a new map each round, the counts folded at the end. O(9 n^2) |
| `winning_back.kara` | from the last round back: for each creature Bob opens a stretch with, the count for each total it brings him; a round added in front takes the counts of the two creatures that may follow, from `(0..3).filter(..)` and `.iter().enumerate()`. O(9 n^2) |
| `winning_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![vec![0i64; 2 * n + 1]; 3]` rebuilt each round, a `Self::score` helper, `0..=2 * n` and a `const MOD` inside the function; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one round, two rounds, and the three creatures in turn three
times), on one line; then three games of 1000 rounds, the constraints'
most (all `F`, the three in turn, and drawn at random); then 2000
random games of 1 to 60 rounds, folded into a sum and a checksum.
`winning.py` mirrors the ★ arm, and its output is byte-identical.

```
[3, 18, 1, 2, 319]
[857344381, 833615050, 36320093]
2000 random games: sum 589977763999, checksum 794307658
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every one of the `3^n` sequences Bob could play, kept
when no creature comes twice in a row and his points beat Alice's,
counted one by one. It draws 2000 random games of 1 to 8 rounds, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to `3 * 2^(n - 1)`, the sequences Bob may play at all |
| P3 | every one of Alice's creatures moved on round the circle, F to W, W to E, E to F: the same answer |
| P4 | Alice's rounds reversed: the same answer |
| P5 | W and E swapped in Alice's rounds, which counts the sequences she wins: the two answers together no more than `3 * 2^(n - 1)` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 games, sum 79030: checksum 19981975, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same games, over `itertools.product` of Bob's creatures, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: Bob may play the same creature twice running | P1 1723, P2 1224, P5 1454, P6 1723 |
| M2 | ★: a tied game counted as Bob's | P1 2000, P5 2000, P6 2000 |
| M3 | memo: a lead the rounds left can lift only to 0 kept | P1 2000, P5 2000, P6 2000 |
| M4 | memo: the memo keyed without Bob's last creature | P1 1296, P3 1262, P4 1240, P5 78, P6 1296 |
| M5 | map: a round Alice wins not taken off Bob's lead | P1 1723, P5 1542, P6 1723 |
| M6 | map: a lead the rounds left can lift only to 0 kept | P1 2000, P5 2000, P6 2000 |
| M7 | back: any creature may follow, the same one too | P1 1723, P2 1224, P5 1454, P6 1723 |
| M8 | back: only totals of 2 and more summed | P1 2000, P6 2000 |
| M9 | solution: the same creature twice allowed in the second round | P1 1723, P4 1056, P5 1366, P6 1723 |
| M10 | solution: a sweep of every round left out | P1 741, P6 741 |

## Benchmarks

The bench runs the ★ arm on 5 random games of 1000 rounds, the
constraints' most, all drawn before any is answered, in all five
languages. Every implementation prints `5 games of 1000 rounds: sum
2245431473, checksum 667178807`. Each language builds a fresh table for
each round, as the ★ arm does.

BENCHTAB

## Verification

All five arms print the same output as `winning.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: a `match` on byte
literals from `s.bytes().iter()`, a `struct` holding a memo passed down
a recursion as `mut ref`, a `match` on a computed remainder, a
`Map[(i64, i64), i64]` read with `get(..).unwrap_or(0)`, walked as
`((last, lead), ways)` and folded over `values()`, an `if` chain as a
`let` value, `(0..n - 1).rev()`, and a `filter` closure over a range in
a `for` head. In the harness I first wrote `["F"].repeat(1000)`, Rust's
slice `repeat`; Kāra's `Vec` has none, which drew E0236 with no fix,
and it became `"F".repeat(1000)`. That is noted for review.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 22 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<usize>` became `Vec[i64]`, with `.iter()` added after
`.bytes()`; both `vec![vec![0i64; 2 * n + 1]; 3]` became
`Vec.filled(3, Vec.filled(2 * n + 1, 0))`; `Self::score` became
`Solution.score`, its `usize` parameters `i64`; `0i64` lost its suffix;
`dp[b][(off as i32 + d) as usize]` lost its outer cast and `(j as i32 +
..) as usize` became `as i64`; and in the glue `&String` became `ref
String`, `Solution::` became `Solution.`, and `s.clone()` and the
closing `as i64` were dropped. `const MOD: i64 = 1_000_000_007;` inside
the function and `0..=2 * n` passed as written. `dp[b][off as i32 +
d]`, an index of type `i32`, passed too; that is noted for review.
