# 1926. Nearest Exit from Entrance in Maze

You are given an `m x n` matrix `maze` (0-indexed) with empty cells
(represented as `'.'`) and walls (represented as `'+'`). You are also
given the `entrance` of the maze, where `entrance = [entrancerow,
entrancecol]` denotes the row and column of the cell you are initially
standing at. In one step, you can move one cell up, down, left, or
right. You cannot step into a cell with a wall, and you cannot step
outside the maze. Your goal is to find the nearest exit from the
entrance. An exit is defined as an empty cell that is at the border of
the maze. The entrance does not count as an exit. Return the number of
steps in the shortest path from the entrance to the nearest exit, or
`-1` if no such path exists.

```
maze = [["+","+",".","+"],[".",".",".","+"],["+","+","+","."]], entrance = [1,2]  ->  1
maze = [["+","+","+"],[".",".","."],["+","+","+"]], entrance = [1,0]              ->  2
maze = [[".","+"]], entrance = [0,0]                                              -> -1
```

**Constraints:** `maze.length == m`, `maze[i].length == n`, `1 <= m, n
<= 100`, `maze[i][j]` is either `'.'` or `'+'`, `entrance.length == 2`,
`0 <= entrancerow < m`, `0 <= entrancecol < n`, `entrance` will always
be an empty cell.

The arms are `fn nearest_exit(maze: Vec[Vec[char]], entrance: Vec[i64])
-> i64`.

## Approaches

| file | mechanism |
|---|---|
| `nearest_exit.kara` ★ | a breadth-first search from the entrance with a `VecDeque` of `(row, column, steps)`, a cell marked when it is queued; the first border cell reached, other than the entrance, is the nearest exit. O(mn) |
| `nearest_exit_levels.kara` | the search a level at a time: the cells `d` steps away in one list, the next level built from it, and an exit looked for on each level. O(mn) |
| `nearest_exit_exits.kara` | the search run backwards: every exit queued at distance 0, and the entrance's distance read off when the search reaches it. O(mn) |
| `nearest_exit_flat.kara` | the cells numbered row by row, the queue a flat list read from a moving head, and the distances a flat list that doubles as the visited mark. O(mn) |
| `nearest_exit_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ search over `i32` positions, the maze itself marked), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 2 -1`);
five edges, one cell, the entrance, a row of two, the entrance at one
end, the entrance on the border with its one open neighbour inside and
walled in, the entrance walled in, and an exit only a long way round
(`-1 1 -1 -1 8`); the constraints' most, 100 by 100, open with the
entrance at the centre, a serpentine walled all round but for one exit,
and a maze with about 3 cells in 10 walls (`the most: 49 4754 61`); and
3000 random mazes of 1 to 6 by 1 to 6 cells, 0 to 5 in 10 of them walls,
the entrance an open cell at random (`3000 random cases: 375 with no
exit, checksum 958392445`). `nearest_exit.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, below, agrees with
it on 3000 more random mazes. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 26 fixes by `karac fix`'s count, and its diff
is: `use std::collections::VecDeque;` to `struct Solution {}`; `mut
maze: Vec<Vec<char>>` to `maze: own Vec[Vec[char]]` with `let mut maze =
maze;` at the method's start, as a parameter's mode is written in its
type; `Vec<i32>` to `Vec[i32]`; `VecDeque::new()` to `VecDeque.new()`;
the steps `[(0, 1), (1, 0), (0, -1), (-1, 0)]` to `[(0i32, 1i32), (1,
0), (0, -1), (-1, 0)]`, as an unsuffixed literal beside an `i32` keeps
its `i64` default; `||` to `or` eight times; and in the harness,
`Vec<Vec<char>>` to `Vec[Vec[char]]`, `|&x|` to `|x|`, `Solution::` to
`Solution.`, and the answer's `as i64` dropped. Its `maze[nr as
usize][nc as usize]` stays as written (B-2026-12-02-215). The solution
takes the entrance as `i32`s, so its harness narrows it. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every open cell's fewest steps from the entrance, found by
relaxing every cell against its neighbours until nothing changes, and
the least of them over the open border cells other than the entrance. It
runs 2000 random mazes drawn as the harness draws them. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the maze turned on its diagonal, the entrance with it |
| P3 | the maze mirrored left to right, the entrance with it |
| P4 | one more wall, on a cell at random that is not the entrance, never brings an exit nearer |
| P5 | no way out, or between 1 step and the number of open cells; and with every wall gone, no farther |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 362523015, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. M10, the solution's entrance left open, fails only 4
cases: those where the way back into the entrance, a border cell, is the
nearest way out.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the step onto an exit not counted | P1 1746, P5 1698, P6 6984 |
| M2 | ★: no step up, two to the left | P1 218, P2 397, P6 872 |
| M3 | levels: the entrance counted as an exit | P1 1738, P5 1738, P6 1738 |
| M4 | levels: walls walked through | P1 224, P6 224 |
| M5 | exits: the entrance queued as an exit | P1 1738, P5 1738, P6 1738 |
| M6 | exits: each step counted twice | P1 1746, P6 1746 |
| M7 | flat: walls walked through to the right | P1 97, P2 140, P3 123, P6 97 |
| M8 | flat: no step up into the top row | P1 111, P2 197, P6 111 |
| M9 | solution: the right border not an exit | P1 108, P2 199, P3 226, P6 108 |
| M10 | solution: the entrance left open behind it | P1 4, P6 4 |

## Benchmarks

The bench builds 20 mazes of 100 by 100 once, about 3 inside cells in 10
walls, walled all round but for one exit on the bottom row, and makes
4000 calls of the ★ arm, each call's maze and entrance drawn from the
checksum so far, a wall drawn as the entrance counting as no call. Each
call is handed the maze itself, not a copy, and builds its own visited
grid; C, which has no growable queue, takes a ring of `m * n` entries.
It checks clean as first written. Every implementation prints `4000
calls: checksum 194963289`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.43 s against Rust's 0.46 s (0.47 s with
overflow checks on), C's 0.36 s and Go's 0.83 s; Python takes 10.3 s.
