# 1872. Stone Game VIII

Alice and Bob take turns playing a game, with Alice starting first.
There are `n` stones arranged in a row. On each player's turn, while the
number of stones is more than one, they will do the following: choose an
integer `x > 1`, and remove the leftmost `x` stones from the row; add
the sum of the removed stones' values to the player's score; place a new
stone, whose value is equal to that sum, on the left side of the row.
The game stops when only one stone is left in the row. The score
difference between Alice and Bob is `(Alice's score - Bob's score)`.
Alice's goal is to maximize the score difference, and Bob's goal is to
minimize it. Given an integer array `stones` of length `n`, where
`stones[i]` is the value of the `i`th stone from the left, return the
score difference between Alice and Bob if they both play optimally.

```
stones = [-1,2,-3,4,-5]          ->  5
stones = [7,-6,5,10,5,-2,-6]     ->  13
stones = [-10,-12]               ->  -22
```

**Constraints:** `n == stones.length`, `2 <= n <= 10^5`, `-10^4 <=
stones[i] <= 10^4`.

The arms are `fn stone_game_viii(stones: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `stone_game_viii.kara` ★ | the stone put back holds the sum of every stone taken so far, so a take that ends at place `i` scores the prefix sum through `i`; one pass from the right keeps the most the player to move can win by when the take may end there or later. O(n) |
| `stone_game_viii_table.kara` | the same recurrence kept in a table, one entry for each place the first take may end at or after. O(n) |
| `stone_game_viii_fold.kara` | the prefix sums by a running total in a closure, then a `fold` over them from the right. O(n) |
| `stone_game_viii_recursive.kara` | the recurrence as a recursion from the first place a take can end at, one call deep for each place, 10^5 deep at the most. O(n) |
| `stone_game_viii_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm over `i32` prefix sums in a `vec!`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`5 13
-22`); five edges, two stones, three stones where taking all at once is
best and where taking two first is, every stone negative, and a large
stone last (`7 6 -1 1 10000`); the constraints' most, 10^5 stones of
10^4, of -10^4, and of 10^4 and -10^4 in turn (`the most: 1000000000
10000 10000`); and 3000 random cases of 2 to 12 stones from -20 to 20
(`3000 random cases: Alice ahead in 2598, checksum 267780769`).
`stone_game_viii.py` mirrors the ★ arm, and its output is
byte-identical; a Python search that plays every game out by the rules
agrees with it on the examples, the small edges and 3000 more random
cases. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 8 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `vec![0; n]` to
`Vec.filled(n, 0)`; and in the harness, `Vec<i32>` to `Vec[i32]`,
`Solution::` to `Solution.` and an `as i64` dropped. The solution takes
`i32`s and gives an `i32`, so its harness narrows the list; the largest
sum, 10^9, fits. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the player to move tries every take of the leftmost `x > 1`
stones, puts a stone of their sum back on the left, and the other player
then plays the rest of the game the same way. It runs 2000 random cases
of 2 to 10 stones from -20 to 20. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the first two stones merged into one forbid only the shortest first take, so the difference never grows |
| P3 | taking every stone at once is always a move, so the difference is at least the total |
| P4 | the first two stones swapped leave the sum of every take as it was, and the difference |
| P5 | every stone tripled triples the difference |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 892246726, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a first take of two stones never tried | P1 255, P6 1020 |
| M2 | ★: every take forced to end at the earliest place, never left for later | P1 1611, P2 849, P3 860, P6 6444 |
| M3 | table: the last take scored without the last stone | P1 1873, P3 600, P4 215, P6 1873 |
| M4 | table: the worse of ending here and ending later kept | P1 1768, P2 223, P3 1016, P6 1768 |
| M5 | fold: the other player's gain added, not taken away | P1 1657, P6 1657 |
| M6 | fold: each stone kept as it is, not summed with those before it | P1 1933, P3 674, P4 518, P6 1933 |
| M7 | recursive: the take of every stone scored as nothing | P1 1871, P3 614, P6 1871 |
| M8 | recursive: a first take of one stone allowed | P1 262, P4 378, P6 262 |
| M9 | solution: the second prefix sum left at 0 | P1 1398, P2 409, P3 648, P6 1398 |
| M10 | solution: the worse move kept at every place | P1 1768, P2 223, P3 1016, P6 1768 |

## Benchmarks

The bench builds 200 lists of 10^4 stones from -10^4 to 10^4 once, and
makes 10^4 calls of the ★ arm, each call's list drawn from the checksum
so far. Each call is handed the list itself, not a copy, and copies it
into its prefix sums, as every implementation does. It checks clean as
first written. Every implementation prints `10000 calls: checksum
328137039`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.47 s against Rust's 0.22 s (0.48 s with overflow checks
on), C's 0.21 s and Go's 0.68 s; Python takes 15.4 s.
