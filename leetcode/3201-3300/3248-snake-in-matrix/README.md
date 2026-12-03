# 3248. Snake in Matrix

There is a snake in an `n x n` matrix `grid` and can move in **four
possible directions**. Each cell in the `grid` is identified by the
position: `grid[i][j] = (i * n) + j`. The snake starts at cell 0 and
follows a sequence of commands. You are given an integer `n`
representing the size of the `grid` and an array of strings `commands`
where each `command[i]` is either `"UP"`, `"RIGHT"`, `"DOWN"`, and
`"LEFT"`. It's guaranteed that the snake will remain within the `grid`
boundaries throughout its movement. Return the position of the final
cell where the snake ends up after executing `commands`.

```
n = 2, commands = ["RIGHT", "DOWN"]        ->  3
n = 3, commands = ["DOWN", "RIGHT", "UP"]  ->  1
```

**Constraints:** `2 <= n <= 10`, `1 <= commands.length <= 100`,
`commands` consists only of `"UP"`, `"RIGHT"`, `"DOWN"`, and `"LEFT"`,
the input is generated such that the snake will not move outside of
the boundaries.

## Approaches

| file | mechanism |
|---|---|
| `snake.kara` ★ | the row and column, moved by a `match` on `command.as_str()`; the cell is `row * n + col`. O(k) |
| `snake_index.kara` | the cell number itself, moved by `n` for a row and 1 for a column, the commands told apart by comparing whole strings in an `if` chain. O(k) |
| `snake_table.kara` | a `Map[String, (i64, i64)]` from each command to its step, built once and indexed by each command. O(k) |
| `snake_fold.kara` | a `fold` over the commands carrying the row and column, each command told by its first `char`. O(k) |
| `snake_solution.kara` | a Rust solution as LeetCode's Rust users write it: the cell number moved by `n` or 1, a `match` on the first byte against `b'U'`, `b'D'`, `b'L'`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and two more
(round the edge of a 3 by 3 grid and back to 0, and down the diagonal
of a 10 by 10 grid to its last cell), one line each; then 20000 random
walks of 1 to 100 commands on grids of 2 by 2 to 10 by 10, each command
drawn until one keeps the snake in the grid, folded into a checksum.
`snake.py` mirrors the ★ arm, and its output is byte-identical.

```
3
1
0
99
20000 random walks: cell sum 347770, checksum 190060485
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the grid is laid out cell by cell with `grid[i][j] = i
* n + j`, the snake steps from cell to neighbouring cell, and the
answer is read off the grid where it stops. It draws 2000 random walks
of 1 to 30 commands on grids of 2 by 2 to 10 by 10, all before any arm
answers.

| | property |
|---|---|
| P1 | the cell is the literal reading's |
| P2 | the cell is in the grid, `0` to `n * n - 1` |
| P3 | the walk followed by its own undoing, each step reversed in reverse order: back at cell 0 |
| P4 | every UP read as LEFT and DOWN as RIGHT, and back: the cell mirrored across the diagonal |
| P5 | a RIGHT and a LEFT put in front: the same cell |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 walks, cell sum 24648: checksum
632660964, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same walks gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: UP read as DOWN | P1 1697, P2 1256, P3 1917, P4 1837, P6 1697 |
| M2 | ★: the cell numbered down the columns | P1 1490, P6 1490 |
| M3 | index: UP moving one cell back, not one row | P1 1697, P2 714, P3 1917, P4 1732, P6 1697 |
| M4 | index: LEFT and RIGHT swapped | P1 1426, P2 392, P4 1813, P6 1426 |
| M5 | table: DOWN stepping right | P1 1917, P2 1603, P3 1917, P4 1793, P6 1917 |
| M6 | table: the row's step added to the column | P1 1490, P4 1490, P6 1490 |
| M7 | fold: DOWN stepping down and right | P1 1917, P2 392, P3 1917, P4 1944, P6 1917 |
| M8 | fold: RIGHT ignored | P1 1901, P2 607, P3 1901, P4 1927, P5 2000, P6 1901 |
| M9 | solution: LEFT moving a whole row | P1 1712, P2 1094, P3 1901, P4 1691, P5 2000, P6 1712 |
| M10 | solution: RIGHT taken for DOWN and DOWN for RIGHT | P1 1646, P2 458, P3 1793, P4 770, P5 2000, P6 1646 |

## Benchmarks

The bench runs the ★ arm on 20000 random walks of 100 commands on a 10
by 10 grid, the constraints' most, all drawn before any is answered,
each walk answered 30 times, in all five languages. Each command is its
own string in every language (`strdup` in C), and C tells them apart
with `strcmp`. Every implementation prints `20000 walks of 100
commands, 30 rounds: cell sum 28550580, checksum 838245915`.

BENCHTAB

## Verification

All five arms print the same output as `snake.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: `let mut (row, col) =
(0, 0)`, a `match` on `command.as_str()` with string patterns and
compound assignments as its arms, `command == "UP"` between a `ref
String` and a literal, `steps[command]` into a `Map[String, (i64, i64)]`
with a `ref String` key, and a `fold` whose closure takes a tuple
pattern and matches `command.chars().next().unwrap()` against `char`
patterns. In the harness I first wrote a closure `|words: Array[Str,
_]|` to turn the examples into `Vec[String]`s, which `karac check`
refused with E0001 "Expected type, found `_`" (and a second error, "a
`;` after an item", from its recovery, though a closure is not an item);
a plain `fn strings(words: Slice[Str])`, to which an array literal
passes, replaced it. In the differential, `match command.as_str() { ..
}.to_string()` as a function's tail was refused with E0001, which
explains that a `match` at the start of a statement ends there, and
`karac fix` put the `match` in parentheses.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 12 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<String>` became `Vec[String]`; `let mut ans = 0` became
`let mut ans: i32 = 0`; `for c in &commands` became `for c in ref
commands`; `c.as_bytes()[0]` became `c.bytes()[0]`; and in the glue
`&Vec<String>` became `ref Vec[String]`, `Solution::` became
`Solution.`, and the `commands.clone()` and the `as i64` were dropped,
the solution borrowing its parameter and its `i32` widening to the
glue's `i64`. The `b'U'`, `b'D'` and `b'L'` byte patterns passed as
written.
