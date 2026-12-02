# 2660. Determine the Winner of a Bowling Game

You are given two 0-indexed integer arrays `player1` and `player2`, the
number of pins each player hit in each of `n` turns. The value of the
i-th turn for a player is `2 * x` if the player hit 10 pins in either the
(i - 1)th or the (i - 2)th turn, and `x` otherwise, where `x` is the
pins hit in that turn. A player's score is the sum of their turns'
values. Return 1 if the first player's score is higher, 2 if the
second's is, and 0 in case of a draw.

```
player1 = [4,10,7,9], player2 = [6,5,2,3]  ->  1
player1 = [3,5,7,6], player2 = [8,10,10,2]  ->  2
player1 = [2,3], player2 = [4,1]            ->  0
```

**Constraints:** `n == player1.length == player2.length`;
`1 <= n <= 1000`; `0 <= player1[i], player2[i] <= 10`.

## Approaches

| file | mechanism |
|---|---|
| `bowling.kara` ★ | each turn counts double when either of the player's two turns before it was a strike of 10; the larger total wins, 1 or 2, and equal totals give 0. O(n) |
| `bowling_countdown.kara` | a countdown: a strike sets the number of turns still to be doubled back to 2, and every turn after it spends one; the totals are compared with `cmp` and a `match` on `Ordering`. O(n) |
| `bowling_naive.kara` | for every turn, every earlier turn of the same player looked at, the turn doubled when one of them was a strike at most two turns back. O(n^2) |
| `bowling_rec.kara` | recursion: a recursion over the turns carries the pins of the two turns before, doubling the turn when either was a strike. Depth: n |
| `bowling_iter.kara` | iterators: each turn `enumerate`d and `map`ped to its pins, doubled when `any` of the one or two turns before was a strike, and `sum`med; the winner is `find` over 0, 1 and 2 |
| `bowling_solution.kara` | LeetCode's Rust template: two `Vec<i32>` in, `i32` out, an associated `fn score(p: &[i32]) -> i32` called as `Self::score(&player1)`, `&&` and `\|\|`, and `match a.cmp(&b)` over `std::cmp::Ordering`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's four examples and three
more (a strike each, a strike that doubles a gutter ball, and strikes
that double each other), then 2000 random games of 1 to 10 turns and 3
of 1000, each turn a strike three times in ten and 0 to 9 pins
otherwise, as the count of each answer and a checksum. `bowling.py`
mirrors the ★ arm and its output is byte-identical. The mirror was
checked against the statement's rule applied turn by turn over a window
of the two turns before, on 5000 random games of 1 to 10 turns, and the
two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `use std::cmp::Ordering;`, `Vec<i32>` four times,
`Self::score(&player1)` twice, `a.cmp(&b)`, three `Ordering::` paths,
`&[i32]`, `&&` and `||`, `struct Solution;`, two `|&x|` closures and a
`Solution::` call. `check` reports 21 errors and `karac fix` carries the
arm in one call, reporting 28 edits. The `use` goes, as `Ordering` is in
Kāra's prelude, and the line with it; `Self::score` becomes
`Solution.score` and the `&`s leave the arguments, which Kāra borrows
with no sigil; `&[i32]` becomes `Slice[i32]`; `&&` and `||` become `and`
and `or`; the `::` paths become `.`; and `let mut s = 0` is annotated
`s: i32`, as a bare literal keeps the default `i64` and the function
returns `i32`. The generic brackets, the struct and the closures' `&`
take Kāra's spelling, and the adapter's `as i64` goes, as the `i32`
result widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the value of each turn is twice its pins if the player hit 10
in the turn one or two before, and its pins otherwise; each player's
score is the sum of the values, and the higher score wins. It checks 400
random games of 1 to 6 turns, each turn a strike four times in ten, all
drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the players swapped: 1 and 2 swapped, 0 kept |
| P3 | the first player's game played by both: 0 |
| P4 | two gutter turns placed in front of both games: the same answer |
| P5 | a strike added at the end for the first player and a gutter turn for the second: 1, when the answer was not 2 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 games, total 562: checksum 414195614, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against the rule
applied in Python. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: the second never winning | P1 183, P2 379, P5 81, P6 183 |
| M5 | ★: a 9 taken as a strike one turn back | P1 8, P6 8 |
| M6 | ★: the first turn never scored | P1 93, P4 93, P6 93 |
| M9 | countdown: the second's win given to the first | P1 183, P2 379, P5 4, P6 183 |
| M10 | countdown: the turns not doubled scoring nothing | P1 123, P5 66, P6 123 |
| M11 | countdown: the strike doubling itself | P1 23, P6 23 |
| M12 | naive: three turns back looked at too | P1 11, P6 11 |
| M14 | naive: five pins or more taken as a strike | P1 38, P6 38 |
| M15 | naive: the turn itself looked at | P1 14, P6 14 |
| M18 | rec: a strike before the first turn of the first player | P1 82, P2 154, P3 392, P4 82, P6 82 |
| M19 | rec: doubled only after two strikes | P1 25, P6 25 |
| M21 | rec: the winners swapped | P1 379, P5 127, P6 379 |
| M22 | iter: one turn back only | P1 21, P6 21 |
| M24 | iter: a tie given to the first | P1 21, P2 21, P3 400, P6 21 |
| M25 | iter: each turn not doubled one pin short | P1 6, P6 6 |
| M28 | solution: never doubled | P1 31, P6 31 |
| M30 | solution: the last turn never scored | P1 114, P5 72, P6 114 |

P1 and P6 kill all seventeen, P5 five, P2 four, and P3 and P4 two each.
A slip in the scoring rule applies to both players alike, so swapping
them, playing one game twice or padding both with gutter turns hides
it: those properties catch slips in the comparison and at the edges of
a game, and the scoring slips are left to P1 and P6.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Twelve fail with the same counts as a kept edit, because the same slip
fails alike in every arm: two turns back never looked at, or one turn
back only, in the ★, countdown, naive, rec and template arms (M1, M7,
M13, M17, M29, as M22); a tie given to one player (M3, M16, M26, M27, as
M24); three turns doubled (M8, as M12); and the turn itself looked at
in the iter arm (M23, as M15). The first player's score taken for both
(M20, M31) fails alike in the rec and template arms, and the ★ arm's
doubled turns tripled (M2) fails in a way of its own but would leave
that arm with four.

## Verification

Every arm prints the same output as `bowling.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 0.6 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 1.3 s; the differential
takes 0.45 to 0.64 s.

## Benchmarks

The bench builds one game of 200000 turns, each a strike three times in
ten, once from its own generator and gives it to both players, then
makes 150 passes, each drawing 10 turns the generator picks again in
each game and asking for the winner, and folds every answer plus the
pass into the checksum. As the two games start equal and drift apart a
few turns at a time, the winner changes from pass to pass. It uses the
★ arm's scoring in all five languages. Every implementation prints
`150 passes over two games of 200000 turns: checksum 924954804`, under
both a `KARAC_AUTO_PAR=0` build and a default one. Measured by hand,
the `rustc -O` binary ran close to ten times faster than the `rustc -O
-C overflow-checks=on` one and every other compiled row (0.03 s against
0.22 to 0.33 s); why was not looked into.

BENCHTAB
