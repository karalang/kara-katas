# 3001. Minimum Moves to Capture The Queen

There is a **1-indexed** `8 x 8` chessboard containing `3` pieces.

You are given `6` integers `a`, `b`, `c`, `d`, `e`, and `f` where:

- `(a, b)` denotes the position of the white rook.
- `(c, d)` denotes the position of the white bishop.
- `(e, f)` denotes the position of the black queen.

Given that you can only move the white pieces, return *the **minimum**
number of moves required to capture the black queen*.

**Note** that:

- Rooks can move any number of squares either vertically or
  horizontally, but cannot jump over other pieces.
- Bishops can move any number of squares diagonally, but cannot jump
  over other pieces.
- A rook or a bishop can capture the queen if it is located in a square
  that they can move to.
- The queen does not move.

```
a = 1, b = 1, c = 8, d = 8, e = 2, f = 3  ->  2
a = 5, b = 3, c = 3, d = 4, e = 5, f = 2  ->  1
```

**Constraints:** `1 <= a, b, c, d, e, f <= 8`; no two pieces are on
the same square.

## Approaches

| file | mechanism |
|---|---|
| `capture.kara` ★ | two moves always do, so the answer is 1 exactly when one piece reaches the queen now: the rook on its row or column unless the bishop stands strictly between, the bishop on its diagonal unless the rook does. O(1) |
| `capture_rays.kara` | each piece's four rays walked a square at a time, over an array literal of `(dr, dc)` tuples, until the edge or the other white piece; meeting the queen first is a capture. O(8) |
| `capture_board.kara` | the pieces set on a `[[0; 8]; 8]` board and each white piece's moves cast across it until a piece or the edge, the two pieces and their directions in one list of `(row, column, directions)` tuples; a cast that stops on the queen captures. O(8) |
| `capture_squares.kara` | every square each white piece can move to now gathered in a `Set[(i64, i64)]` by sliding along its directions, and the queen's square looked up. O(28) |
| `capture_solution.kara` | a Rust solution as LeetCode's Rust users write it: both pieces' directions packed as `[[-1, 0, 1, 0, -1], [-1, 1, 1, -1, -1]]` and read in consecutive pairs, each ray stepped in a `loop`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; then every
placement of the three pieces on distinct squares, 64 * 63 * 62 of
them, which is the whole of the input, with the count answered in one
move and a checksum. `capture.py` mirrors the ★ arm and its output is
byte-identical.

```
2 1
249984 placements: 79856 in one move
checksum 984362455
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a breadth-first search over the white pieces'
positions, the queen still, each move one piece sliding any number of
squares along its lines while they are empty and ending on an empty
square or on the queen, and the fewest moves until one lands on the
queen. It draws 2000 random placements on distinct squares, all before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the board mirrored left to right: the same answer |
| P3 | the board turned a quarter: the same answer |
| P4 | the board transposed, rows for columns: the same answer |
| P5 | the answer is 1 or 2, and 1 whenever the rook shares a row with the queen and the bishop is not on that row |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 placements, 655 in one move: checksum
786757810, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same placements gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. The first M2 counted an end of a range as
between it. It survived, and it is equivalent: a piece between two
others on a line is never on either's square, since no two pieces share
one. It was replaced by the M2 below.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the bishop never blocking the rook on a row | P1 2, P3 11, P4 11, P6 2 |
| M2 | ★: a bishop on any diagonal or unblocked enough | P1 1345, P6 1345 |
| M3 | rays: the other white piece taken as a capture | P1 493, P6 493 |
| M4 | rays: the rook's fourth direction lost | P1 94, P2 184, P3 183, P4 176, P5 91, P6 94 |
| M5 | board: the rook moving as a bishop and the bishop as a rook | P1 1109, P5 182, P6 1109 |
| M6 | board: any piece stopping a cast taken as a capture | P1 493, P6 493 |
| M7 | squares: a slide passing through the other white piece | P1 15, P6 15 |
| M8 | squares: the bishop's squares never asked | P1 226, P6 226 |
| M9 | solution: one bishop direction lost | P1 61, P2 114, P3 118, P6 61 |
| M10 | solution: the bishop never stopped by the rook | P1 4, P6 4 |

## Benchmarks

The bench answers every placement of the three pieces, 249984 of them,
400 times by the ★ arm in all five languages, every answer folded into
the checksum. Every implementation prints `249984 placements, 400
rounds: checksum 668766048`.

BENCHTAB

## Verification

All five arms print the same output as `capture.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three of the four arms of my own checked clean as written: `[[0; 8];
8]` indexed twice, a `for (r, c0, dirs) in [..]` over tuples holding
list literals, `(x, y) != friend` on tuples, and `Set[(i64, i64)]`. The
rays arm named the other piece's square `(or, oc)`; `or` is a keyword
(E_RESERVED_KEYWORD), and the check offered `r#or`. The parameters
became `fr` and `fc` instead.

The differential took three `karac fix` edits. A function parameter
written `fn(i64, i64) -> (i64, i64)`, Rust's function-pointer type,
became `Fn(..)`; `flat_map(|s| [s / 8 + 1, s % 8 + 1])` took the
`.into_iter()` an iterator over a list literal needs; and `let dirs =
if piece == 0 { straight } else { diagonal }` inside a loop was refused
as a move in a loop (E0500), since a list literal is a `Vec` in Kāra
rather than Rust's `Copy` array, and became `straight.clone()` and
`diagonal.clone()`.

LeetCode's Rust template took 14 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `let (mut
x, mut y) = ..` became `let mut (x, y) = ..`; `||` became `or` and
`&&` `and`; `Solution::` took `.`, and the final `as i64` went. The
nested list literal of directions, the `loop` with its `break`s and
the tuple chosen by `if k == 0 { (a, b) } else { (c, d) }` passed as
written.
