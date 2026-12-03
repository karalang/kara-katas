# 3222. Find the Winning Player in Coin Game

You are given two **positive** integers `x` and `y`, denoting the
number of coins with values 75 and 10 respectively. Alice and Bob are
playing a game. Each turn, starting with **Alice**, the player must
pick up coins with a **total** value 115. If the player is unable to do
so, they **lose** the game. Return the **name** of the player who wins
the game if both players play **optimally**.

```
x = 2, y = 7   ->  "Alice"
x = 4, y = 11  ->  "Bob"
```

**Constraints:** `1 <= x, y <= 100`.

LeetCode names the function `losingPlayer`, though it returns the
winner; every arm keeps the name, as `losing_player`.

## Approaches

The only way to make 115 from 75s and 10s is one 75 and four 10s, so
every turn takes the same coins and the game has no choices in it.

| file | mechanism |
|---|---|
| `winner.kara` ★ | the game lasts `min(x, y / 4)` turns, and Alice, who moves first, wins when that count is odd. O(1) |
| `winner_play.kara` | the game played out: one 75 and four 10s paid per turn while the coins last, the player to move flipping each time. O(min(x, y)) |
| `winner_recursive.kara` | the player to move wins when a move exists and it leaves the other player losing; `mover_wins` follows the chain. O(min(x, y)) |
| `winner_table.kara` | whether the player to move wins with `a` 75s and `b` 10s, for every `a <= x` and `b <= y`, filled bottom-up in a `Vec[Vec[bool]]`. O(x * y) |
| `winner_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let k = x.min(y / 4)` and its parity; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (no move at all, one move, the 10s running out first, and the
constraints' most); every `x` and `y` from 1 to 100, with how many
games Alice wins and the winners folded into a checksum; then 3000
random games with `x` and `y` of 1 to 100, folded into a checksum.
`winner.py` mirrors the ★ arm, and its output is byte-identical.

```
[Alice, Bob, Bob, Alice, Alice, Alice]
x and y of 1 to 100: Alice wins 4936 of 10000, checksum 279783783
3000 random games: name length sum 11836, checksum 657415321
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the player to move tries every count of 75s and 10s
they hold, keeps those worth exactly 115, and wins when one of them
leaves the other player without a winning move, searched in full with
no memo. It draws 2000 random games with `x` and `y` of 1 to 40, all
before any arm answers.

| | property |
|---|---|
| P1 | the winner is the literal reading's |
| P2 | `y` rounded down to a multiple of 4: the same winner |
| P3 | `x` and `y / 4` traded, `x' = y / 4` and `y' = 4x`: the same winner |
| P4 | one more 75 and four more 10s: the other player wins |
| P5 | the answer is Alice or Bob |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 games, Alice wins 1005: checksum
651913167, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same games gives the same count
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: four tens read as three | P1 958, P2 802, P3 1005, P4 561, P6 958 |
| M2 | ★: the parity read the wrong way | P1 2000, P6 2000 |
| M3 | play: a turn played with three tens | P1 454, P2 454, P3 403, P6 454 |
| M4 | play: the player to move named the winner | P1 2000, P6 2000 |
| M5 | recursive: a move needing five tens | P1 436, P2 1216, P3 677, P6 436 |
| M6 | recursive: a move taking three tens | P1 808, P2 766, P3 891, P4 532, P6 808 |
| M7 | table: the column of exactly four tens skipped | P1 436, P2 1216, P3 677, P6 436 |
| M8 | table: the cell three tens back read | P1 808, P2 766, P3 891, P4 532, P6 808 |
| M9 | solution: the larger stock counted | P1 937, P6 937 |
| M10 | solution: a game with no move given to Alice | P1 145, P4 145, P6 145 |

## Benchmarks

The bench runs the ★ arm on 100000 games with `x` and `y` of 1 to 100,
the constraints' range, all drawn before any is answered, each answered
250 rounds over, in all five languages. Each answer is a fresh string,
as LeetCode's signature returns one; the C mirror `strdup`s it and
frees it, and Go returns a string constant, which allocates nothing.
Every implementation prints `100000 games, 250 rounds: Alice wins
12356500, checksum 996948513`.

BENCHTAB

## Verification

All five arms print the same output as `winner.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: `x.min(y / 4)`, an array of the two
names indexed by the player to move, a recursion joined by `and` and
`not`, and a table built with `Vec.filled` nested in `Vec.filled`.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 2 fixes; a second run found nothing left. `struct Solution {}`
was added, and `Solution::` became `Solution.` in the glue. `x.min(y /
4)` on `i32`, the `if` returning `"Alice".to_string()` and the `as i32`
casts passed as written.

The bench's first draft wrote `losing_player(*x, *y)` over
`games.iter()`; `karac check` refused it (E0209: an `i64` is copied, so
drop the `*`), and the `as i64` on `name.len()` drew a redundant-cast
warning. Both were taken as told.
