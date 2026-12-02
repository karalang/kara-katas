# 1958. Check if Move is Legal

You are given a 0-indexed `8 x 8` grid `board`, where `board[r][c]`
represents the cell `(r, c)` on a game board. On the board, free cells
are represented by `'.'`, white cells are represented by `'W'`, and
black cells by `'B'`. Each move in this game consists of choosing a free
cell and changing it to the color you are playing as (either white or
black). However, a move is only legal if, after changing it, the cell
becomes the endpoint of a good line (horizontal, vertical, or diagonal).
A good line is a line of three or more cells (including the endpoints)
where the endpoints of the line are one color, and the remaining cells
in the middle are the opposite color (no cells in the line are free).
Given two integers `rMove` and `cMove` and a character `color`
representing the color you are playing as (white or black), return
`true` if changing cell `(rMove, cMove)` to color `color` is a legal
move, or `false` if it is not legal.

```
board, by rows:  ...B....  ...W....  ...W....  ...W....
                 WBB.WWWB  ...B....  ...B....  ...W....
rMove = 4, cMove = 3, color = "B"  ->  true

board, by rows:  ........  .B..W...  ..W.....  ...WB...
                 ........  ....BW..  ......W.  .......B
rMove = 4, cMove = 4, color = "W"  ->  false
```

**Constraints:** `board.length == board[r].length == 8`; `0 <= rMove,
cMove < 8`; `board[rMove][cMove] == '.'`; `color` is either `'B'` or
`'W'`.

The arms are `fn check_move(board: Vec[Vec[char]], r_move: i64, c_move:
i64, color: char) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `check_move.kara` ★ | each of the eight directions walked from the move over the other color's pieces; the move is legal when at least one is passed and the walk then stops on a piece of its own color. O(1), at most 7 cells a direction |
| `check_move_recursive.kara` | each direction, from a fixed list of eight pairs, tried by a recursion that walks one cell a call, counting the other color's pieces passed. O(1) |
| `check_move_strings.kara` | each direction read out from the move into a `String`, the other color's pieces stripped from its front one by one with `strip_prefix`, and what is left matched with `starts_with`. O(1) |
| `check_move_iter.kara` | the eight directions a list of pairs under `any`; each one's cells read by `map` over the steps 1 to 7 and `take_while` on the board, and the other color's counted by a second `take_while`. O(1) |
| `check_move_solution.kara` | a Rust solution as LeetCode's Rust users write it (a list of eight direction pairs, each walked while on the board with a running line length, stopping at a free cell and closing at the move's color), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); six edges, each a move at the corner but the last, a good line
of three along the top, one broken by a free cell, one that never
closes, the move's own color first, the long diagonal closed at the far
corner, and a white move whose eight neighbours are all white (`true
false false false true false`); the most the fixed board allows, every
free cell of 200 random boards tried with each color (`the most: 4782
legal of 8482 moves, checksum 956758653`); and 3000 random cases, a
board free 1 to 4 cells in 6, a random cell cleared for the move, and a
random color (`3000 random cases: 1391 legal, checksum 192230574`).
`check_move.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, the piece placed and every segment of three or
more cells searched for a good line with the move at one end, agrees
with it on 20000 random boards drawn the same way. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the ★, recursive and iter arms and the harness check
clean as first written. The strings arm first stripped the other color's
pieces with `line.trim_start_matches(other)`; Kāra has no such method,
and check refuses it (E0236) with a note that a prefix is stripped by
`strip_prefix`, one at a time, repeated in a loop for every one, which
is what the arm now does. The Rust solution takes 8 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added;
`Vec<Vec<char>>` to `Vec[Vec[char]]`; each `&&` to `and`; and in the
adapter, `Solution::` to `Solution.`. Its `board[r as usize][c as
usize]` stands as written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the piece placed on a copy of the board, then every segment
of three or more cells along a row, a column or a diagonal tried, a good
line having endpoints of one color and every cell between them of the
other, and the move legal when it is one end of one. It runs 2000 random
cases drawn as the harness's random ones are. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the board turned a quarter clockwise, the move with it, gives the same answer |
| P3 | every piece's color and the move's swapped give the same answer |
| P4 | a legal move has a piece of the other color beside it |
| P5 | every other free cell filled with the move's color keeps a legal move legal, as a good line has no free cell to fill |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 432301010,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. One first
edit survived as equivalent, and the table holds the second edit tried
in its place: the iter arm's `cells[passed] == color` as `cells[passed]
!= '.'`, since the cell after the other color's pieces is either free or
of the move's color.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a piece of the move's own color right beside it taken as closing a line | P1 889, P4 251, P6 3556 |
| M2 | ★: the directions to the left never walked | P1 262, P2 386, P6 1048 |
| M3 | recursive: a piece of the move's own color right beside it taken as closing a line | P1 889, P4 251, P6 889 |
| M4 | recursive: a free cell walked over as if of the other color | P1 947, P4 281, P5 412, P6 947 |
| M5 | strings: a line that runs off the board taken as closed | P1 354, P6 354 |
| M6 | strings: the last row never read | P1 64, P2 116, P6 64 |
| M7 | iter: no piece of the other color needed | P1 889, P4 251, P6 889 |
| M8 | iter: the cell beside the move skipped | P1 684, P4 86, P6 684 |
| M9 | solution: a line of two taken as good | P1 889, P4 251, P6 889 |
| M10 | solution: a free cell walked over as if of the other color | P1 947, P4 281, P5 412, P6 947 |

## Benchmarks

The bench draws 100 random boards once, each cell free one time in 3,
and makes 3 · 10^6 calls of the ★ arm, each on the board, the cell and
the color the checksum so far picks; the cell need not be free, which
every implementation treats alike. Each language holds the board its own
way: Kāra and Rust nested `Vec`s of `char`, C a `char[8][8]`, Go slices
of bytes, Python lists of strings. Every implementation prints `3000000
calls: checksum 383166294`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.20 s against Rust's 0.21 s (0.20 s with overflow checks
on), C's 0.15 s and Go's 0.23 s; Python takes 6.9 s.
