# 1861. Rotating the Box

You are given an `m x n` matrix of characters `boxGrid` representing a
side-view of a box. Each cell of the box is one of the following: a
stone `'#'`, a stationary obstacle `'*'`, or empty `'.'`. The box is
rotated 90 degrees clockwise, causing some of the stones to fall due to
gravity. Each stone falls down until it lands on an obstacle, another
stone, or the bottom of the box. Gravity does not affect the obstacles'
positions, and the inertia from the box's rotation does not affect the
stones' horizontal positions. It is guaranteed that each stone in
`boxGrid` rests on an obstacle, another stone, or the bottom of the box.
Return an `n x m` matrix representing the box after the rotation
described above.

```
boxGrid = [["#",".","#"]]                                  ->  [["."],["#"],["#"]]
boxGrid = [["#",".","*","."],["#","#","*","."]]            ->  [["#","."],["#","#"],["*","*"],[".","."]]
boxGrid = [["#","#","*",".","*","."],
           ["#","#","#","*",".","."],
           ["#","#","#",".","#","."]]                      ->  [[".","#","#"],[".","#","#"],["#","#","*"],
                                                                ["#","*","."],["#",".","*"],["#",".","."]]
```

**Constraints:** `m == boxGrid.length`, `n == boxGrid[i].length`, `1 <=
m, n <= 500`, `boxGrid[i][j]` is either `'*'`, `'#'`, or `'.'`.

The arms are `fn rotate_the_box(grid: Vec[Vec[char]]) ->
Vec[Vec[char]]`; the harness prints a box as its rows joined by `/`.

## Approaches

| file | mechanism |
|---|---|
| `rotate_the_box.kara` ★ | each row walked from the right, the stones laid straight into the turned box, each at `land`, the place just left of the last obstacle or stone it meets; row `i` becomes column `m - 1 - i`. O(m n) |
| `rotate_the_box_count.kara` | each row cut at its obstacles, the stones of a stretch counted and laid at its right end, then the settled rows turned by two nested `map`s. O(m n) |
| `rotate_the_box_turn.kara` | the box turned first, then gravity pulls each column's stones down by a `match` on each place, the lowest free place filled from the bottom up. O(m n) |
| `rotate_the_box_sort.kara` | each stretch between obstacles sorted in place through its index range, `row[start..j].sort_by(..)`, with empty places before stones, which is descending character order; then the rows turned. O(m n log n) |
| `rotate_the_box_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm's walk, its landing place an `i32` cast to `usize`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 5 lines: LeetCode's three examples; six edges,
one place of each kind, a row of stones already at rest, stones behind
an obstacle at the right end, and one column (`# * . ././#/# ./#/#/*
*.#`); the constraints' most, 500 by 500 at random and 500 by 500 of
stones but the first column, empty, as one checksum (`the most: checksum
896400946`); and 3000 random cases of 1 to 6 rows of 1 to 6 places
(`3000 random cases: checksum 536421572`). `rotate_the_box.py` mirrors
the ★ arm, and its output is byte-identical. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, count and turn arms and the harness check clean as
first written. The sort arm was first written as Rust writes it, `for
stretch in row.split_mut(|c| *c == '*') { stretch.sort_by(..) }`; Kāra
has `split` (read-only runs) and `split_at_mut`, but no `split_mut`, and
`karac check` answers "no method 'split_mut' on type 'Vec', did you mean
'split_at'?", which cannot write through the runs. That is
B-2026-12-02-4 in the compiler's bug ledger. The arm is written with
what Kāra has, a sort of each stretch's index range, which checks clean.
The Rust solution takes 11 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<Vec<char>>` to `Vec[Vec[char]]`
twice; `vec![vec!['.'; m]; n]` to `Vec.filled(n, Vec.filled(m, '.'))`;
and in the harness, `Solution::` to `Solution.` and a `.clone()`
dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the box turned a quarter clockwise, then any stone with an
empty place under it falls one place, over and over, until none can. It
runs 2000 random cases of 1 to 6 rows of 1 to 6 places, each a stone, an
obstacle or empty. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | `n` rows of `m` places |
| P3 | each row of the box, now a column, keeps its stones' count and its obstacles where they were |
| P4 | no stone has an empty place under it |
| P5 | the box's rows in reverse order give each row of the answer reversed |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 612310516, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a stone landing on the obstacle it meets, not just left of it | P1 1131, P3 1131, P4 534, P6 4524 |
| M2 | ★: each stone left where it was | P1 1039, P4 1039, P6 4156 |
| M3 | count: one stone of each stretch lost | P1 1799, P3 1799, P6 1799 |
| M4 | count: row `i` turned into column `i`, not `m - 1 - i` | P1 1578, P3 1575, P6 1578 |
| M5 | turn: obstacles not stopping the stones | P1 1131, P3 1019, P6 1131 |
| M6 | turn: a falling stone also left where it was | P1 1039, P3 1039, P4 352, P6 1039 |
| M7 | sort: each stretch sorted stones first | P1 1278, P4 1278, P6 1278 |
| M8 | sort: each stretch after the first taken from the obstacle itself | P1 1149, P3 1149, P4 488, P6 1149 |
| M9 | solution: each stone left where it was | P1 1039, P4 1039, P6 1039 |
| M10 | solution: every stone of a stretch landing on one place | P1 1033, P3 1033, P6 1033 |

## Benchmarks

The bench builds 10 boxes of 500 by 500 places once, each a stone, an
obstacle or empty at random, the later boxes with fewer obstacles so
stones fall further, and makes 200 calls of the ★ arm, each call's box
drawn from the checksum so far, the checksum taking one row of each
answer. Each call is handed the box itself, not a copy. It checks clean
as first written. Every implementation prints `200 calls: checksum
163847812`. C keeps each box as one block of places; the others keep a
list for each row.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.43 s against Rust's 0.47 s (0.45 s with overflow checks on)
and Go's 0.54 s; C, with each box one block, takes 0.30 s, and Python
6.2 s.
