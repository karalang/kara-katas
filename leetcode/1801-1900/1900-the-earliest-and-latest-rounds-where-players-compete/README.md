# 1900. The Earliest and Latest Rounds Where Players Compete

There is a tournament where `n` players are participating. The players
are standing in a single row and are numbered from `1` to `n` based on
their initial standing position (player `1` is the first player in the
row, player `2` is the second player in the row, etc.).

The tournament consists of multiple rounds (starting from round number
`1`). In each round, the `i`th player from the front of the row competes
against the `i`th player from the end of the row, and the winner
advances to the next round. When the number of players is odd for the
current round, the player in the middle automatically advances to the
next round. For example, if the row consists of players `1, 2, 4, 6, 7`,
player `1` competes against player `7`, player `2` competes against
player `6`, and player `4` automatically advances to the next round.

After each round is over, the winners are lined back up in the row based
on the original ordering assigned to them initially (ascending order).

The players numbered `firstPlayer` and `secondPlayer` are the best in
the tournament. They can win against any other player before they
compete against each other. If any two other players compete against
each other, either of them might win, and thus you may choose the
outcome of this round.

Given the integers `n`, `firstPlayer`, and `secondPlayer`, return an
integer array containing two values, the earliest possible round number
and the latest possible round number in which these two players will
compete against each other, respectively.

```
n = 11, firstPlayer = 2, secondPlayer = 4   ->  [3,4]
n = 5,  firstPlayer = 1, secondPlayer = 5   ->  [1,1]
```

**Constraints:** `2 <= n <= 28`, `1 <= firstPlayer < secondPlayer <= n`.

The arms are `fn earliest_and_latest(n: i64, first_player: i64,
second_player: i64) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `earliest_and_latest.kara` ★ | the other players are interchangeable, so the state is the line's length and the two players' places; after a round the first's place is one more than the winners before it, and the second's one more again than the winners between them, so only those two counts matter, carried over the other matches as a set of pairs; memoized recursion over the states, the earliest and latest taken over every way the round can go |
| `earliest_and_latest_outcomes.kara` | the same memoized recursion, every outcome of the round's other matches tried as one bit each and the winners lined up to read off the two players' places. O(2^(n/2)) a state at most |
| `earliest_and_latest_levels.kara` | round by round, a `SortedSet` of every pair of places the two players can hold, the line halving each time; the first and last rounds where some pair faces off |
| `earliest_and_latest_table.kara` | bottom up: the line's lengths down to two, and for each, from the shortest, a table of every pair of places' earliest and latest rounds, the counts of winners kept in a table of flags |
| `earliest_and_latest_solution.kara` | a Rust solution as LeetCode's Rust users write it (the state mirrored so the first two are no further back than the front ones, the counts of winners before and between them as ranges, the middle of the line's winners counted directly, memoized in a `vec!` of 29^3), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[3, 4] [1,
1]`); seven edges, two players, three with the middle one going through,
the ends of three, the front two of four and of six, the ends of 28, and
the front two of 28 (`[1, 1] [2, 2] [1, 1] [2, 2] [3, 3] [1, 1] [5,
5]`); the constraints' most, 28 players with the middle two, the two
either side of them, who face each other too, the front one of those
with the back one of the middle, and a pair far apart (`the most: [1, 1]
[1, 1] [2, 5] [2, 5]`); and every input the constraints allow, each line
of 2 to 28 players and each pair of places in it (`every input, 3654 of
them: 196 meeting in the first round, checksum 887924491`).
`earliest_and_latest.py` mirrors the ★ arm, and its output is
byte-identical; Python's play of every outcome of every round agrees
with it on every input of up to 13 players. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the outcomes, levels and table arms and the harness check
clean as first written. The ★ arm takes one fix, from a warning: its
closure `place` was bound with `let mut`, and is never written
(`W0301`). The Rust solution's ranges were checked in Python against the
mirror on every input before it was carried over; a first recollection
of a published range formula disagreed on 284 of the 3654 and was
dropped. It takes 26 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<i32>` to `Vec[i32]`;
`vec![vec![vec![(0, 0); 29]; 29]; 29]` to `Vec.filled(29, Vec.filled(29,
Vec.filled(29, (0, 0))))`; `&mut Vec<Vec<Vec<(i32, i32)>>>` to `mut ref
Vec[Vec[Vec[(i32, i32)]]]`; `Self::dp` to `Solution.dp` twice, with
`&mut memo` and `memo` to `mut memo`; `vec![e, l]` to `[e, l]`; `let
(mut earliest, mut latest) = (i32::MAX, 0)` to `let mut (earliest,
latest) = (i32.MAX, 0i32)`; and in the harness, `Vec<i64>` to
`Vec[i64]`, `|&x|` to `|x|`, and `Solution::` to `Solution.`. Its `as
usize` casts stay as written. Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the line of players by number, every outcome of every round
played out, the line's ends paired inward, the two players winning every
match but their own, the middle of an odd line going through, and the
winners keeping their order; the earliest and latest rounds where the
two face off. It runs 2000 random cases of a line of 2 to 12 players and
two places in it. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the line read from the back gives the same answer |
| P3 | round one, then the earliest, then the latest, then the last round the line has |
| P4 | round one exactly when the two face each other in it |
| P5 | one round further on: the arm's own answers for every pair of places one round of the line can leave them at, one round later |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 622275300, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The first M4
tried, the middle player of an odd line dropped from the outcomes arm's
winners, left the two players' counts short of the next line, so the
recursion ran past a line of one and overflowed the stack, a crash; it
was replaced by the edit below. The first M10 tried, the solution's memo
keeping each state's earliest round as its latest too, survived, and it
is equivalent: Python runs both over all 3654 inputs and they agree on
every one. The memo is read back for states whose two rounds differ,
64,412 times over those inputs, but no answer changes. It was replaced
by the edit below.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a later round never taken for the latest | P1 1576, P3 1576, P4 1576, P5 1576, P6 6304 |
| M2 | ★: only the first way each match can go kept | P1 695, P2 457, P5 644, P6 2780 |
| M3 | outcomes: every free match won by its back | P1 695, P2 457, P5 675, P6 695 |
| M4 | outcomes: the earliest taken from the latest one round on | P1 79, P5 79, P6 79 |
| M5 | levels: the earliest overwritten by each later meeting | P1 695, P5 616, P6 695 |
| M6 | levels: every free match won by its front | P1 695, P2 457, P5 644, P6 695 |
| M7 | table: a winner between the two not counted | P1 544, P2 193, P5 452, P6 544 |
| M8 | table: the latest taken from the earliest one round on | P1 69, P5 69, P6 69 |
| M9 | solution: the earliest taken from the latest one round on | P1 79, P5 79, P6 79 |
| M10 | solution: the memo's test turned around, so a state not yet worked out reads as worked out | P1 1576, P3 1576, P5 1576, P6 1576 |

## Benchmarks

The bench lists the 3654 inputs the constraints allow once and makes
73080 calls of the ★ arm, twenty for each, each call's input drawn from
the checksum so far. Each call starts its own memo: Kāra, Rust, Go and
Python use a hash map, and C an array stamped with each call's number.
It checks clean as first written. Every implementation prints `73080
calls: checksum 683044733`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.83 s against Rust's 0.73 s (0.76 s with overflow checks
on), C's 0.25 s and Go's 1.8 s; Python takes 11.4 s.
