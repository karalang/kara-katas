# 3552. Grid Teleportation Traversal

You are given an `m x n` grid
`matrix` of characters: `'.'` is an
empty cell, `'#'` is an obstacle,
and an uppercase letter is a
portal. You start at the top-left
cell `(0, 0)` and want to reach the
bottom-right cell `(m - 1, n - 1)`.
In one move you may step to an
adjacent cell (up, down, left or
right) that is not an obstacle.
When you step on a portal cell you
may teleport for free to any other
cell carrying the same letter, but
each letter can be used for
teleporting at most once. Return
the minimum number of moves, or
`-1` if the destination cannot be
reached.

```
matrix = ["A..", ".A.", "..."] -> 2
matrix = [".#...", ".#.#.", ".#.#.",
          "...#."] -> 13
```

In the first example you start on
an `A`, teleport for free to the
centre `A`, and walk two more steps
to the corner. In the second there
are no portals and the walls force
a snake: across the top, down the
right side, back along the third
row, and down and across the
bottom, 13 moves in all.

**Constraints:** `1 <= m, n <=
10^3`, each cell is `'.'`, `'#'` or
an uppercase letter, and the start
cell is not an obstacle. Each arm
is `fn min_moves(matrix: ref
Vec[String]) -> i64` (the solution
arm as `Solution.min_moves`; the
brute arm as `min_moves_brute`),
keeping LeetCode's own method name
(`minMoves`) for the question. A
walled destination is never entered
and answers `-1`; the degenerate
1x1 grid answers 0, already there,
whatever its cell. The arms also
answer `-1` for an empty grid or
empty first row, as a generality.

## Approaches

Walking edges cost 1 and teleport
edges cost 0, so this is a shortest
path problem on the cells. The one
twist is the once-per-letter rule,
and it dissolves under the right
observation: the first time any
cell of a letter is reached at the
cheapest possible distance, every
mate can be taken at that same
distance, and no later use of the
letter can do better -- a route
that teleports with one letter
twice can shortcut from its first
entry cell straight to its last
exit cell at no greater cost. So
each letter is consumed at its
cheapest entry, and the three arms
differ in how they find those
entries: a 0-1 deque, a Dijkstra
priority queue, and literal
relaxation sweeps that never
consume anything. The differential
validates all three against
breadth-first search by move layers
with teleport closure, on 1000
random grids and an exhaustive
sweep of every 2x3, 1x5 and 5x1
grid over `'.'`, `'#'`, `'A'` and
`'B'` (P15).

| file | mechanism |
|---|---|
| `min_moves.kara` ★ | 0-1 BFS: a `VecDeque` of flat cell ids, teleport targets pushed to the front and walked-to cells to the back, portal cells indexed into 26 per-letter `Vec` lists, each letter consumed when its first cell is popped (its cheapest entry); O(m * n) time and space |
| `min_moves_solution.kara` | the Solution template's arm: Dijkstra with a smallest-first `PriorityQueue` of `(distance, cell id)` pairs, portal cells indexed in a `Map` from letter number to mate ids, stale queue entries skipped against the distance table, each letter consumed when its first cell is settled; O(m * n * log(m * n)) |
| `min_moves_brute.kara` | the statement literally: repeated Bellman-Ford-style relaxation sweeps over every cell -- walking edges of cost 1, teleport edges of cost 0 to every same-letter cell found by scanning the whole grid -- until a full sweep improves nothing; no queue, no portal index, no consumed-letter flag (the clique fixed point equals the once-per-letter optimum by the shortcut argument above), O((m * n)^3) worst case |
| `differential.kara` | the three arms against an independent oracle (breadth-first search by move layers, each layer closed under teleporting before stepping), fourteen more properties, and an exhaustive sweep of every 2x3, 1x5 and 5x1 grid over four symbols |

Idiomatic probing notes. The deque,
queue and index mechanisms worked
as written: `VecDeque` push-front /
push-back / pop-front keeps 0-1 BFS
order, `PriorityQueue` pops
`(distance, id)` tuples
smallest-first, and
`Vec.filled(26, [])` gives 26
independent per-letter lists that
accept pushes in place. Two gaps
were found and are documented
rather than silently worked around.
First, reading a portal list out of
the Solution arm's `Map` with a
default, `let got = index.get(0)
?? [];`, is rejected:
`error[E0200]: a reference to a
temporary outlives its statement
(core-semantics.md §5.5): the value
this let keeps borrows from a
temporary that is dropped at the ;.
Bind the temporary to a variable
first, or copy the item out with
.cloned() so the default is not
borrowed` -- so the arm matches on
`index.get(...)` with `Some` /
`None` instead. Second, turning a
drawn letter number into a `char`
with `(65 + 2) as char` is
rejected: `error[E_INT_AS_CHAR]:
cannot cast i64 to char directly
because not every integer is a
valid Unicode scalar (surrogate
range, values above 0x10FFFF);
help: char.try_from(n) returns
Result[char, _]` -- so generated
letters are indexed out of a
`"ABC...".chars().collect()` table
instead of being cast.

All three arms print the same 3
lines: the two examples above plus
a lone `'.'`, `'A'` and `'#'` (0,
0, 0), an open 2x2 (2), `[".#",
".."]` around the wall (2),
`[".#", "#."]` sealed (-1),
`["..", ".#"]` with a walled goal
(-1), `["A.", ".A"]` teleporting
straight to the goal (0),
`[".A", "A."]` (2 either way),
`["A#", "#A"]` across the walls
(0), `["B#", "#A"]` with no mate
for the start `B` (-1), `[".B.",
"##B", "..."]` (2 via the `B`
pair), a lone row of five (4), a
walled row (-1), `["A...A"]` (0),
`["..A.."]` with a mateless portal
(4), a lone column `["A", ".",
"A"]` (0), `["..", ".A"]` with the
portal on the goal (2), nine
distinct portals `["ABC", "DEF",
"GHI"]` that never pair up (4), and
a chain teleporting with `A` then
with `B` (3), in order:
`2 13 0 0 0 2 2 -1 -1 0 2 0 -1 2 4
-1 0 4 0 2 4 3`; a big case folding
every 3x3 grid over `'.'`, `'#'`
and `'A'` -- 19683 grids, a `'#'`
start read as `'.'`
(`big case: checksum 179338768`);
and 1000 random cases from the LCG
(seed `3552`: height and width each
1..6 drawn first, then each cell
drawn mod 12 -- two draws in
twelve are walls, three are portals
`'A'`..`'C'`, the rest open -- with
a walled start read as `'.'`, small
enough for the brute arm's sweeps)
(`1000 random cases: checksum
99680778`). Every checksum folds as
`check = (check * 131 + got + 2) %
1000000007` (the +2 keeps the -1
answer's contribution positive).
`min_moves.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: breadth-first search by
move layers, where the frontier of
cells reachable in exactly `d`
moves is first closed under
teleporting -- every mate of a
portal cell in the frontier joins
it at the same `d`, each letter
closing at most once, at the first
layer any of its cells is reached
-- the goal is checked, and only
then does the frontier step to
unreached neighbours. No 0-1 deque
(the star arm), no priority queue
or settled order (the Solution
arm), no relaxation sweeps (the
brute arm). 1000 random cases from
the LCG (seed `3552`, the same
generation as the harness), plus
every 2x3 grid over `'.'`, `'#'`,
`'A'`, `'B'` and every 1x5 and 5x1
grid over the same alphabet, each
checked against the oracle on all
three arms.

| | property |
|---|---|
| P1 | the three arms equal the layer-BFS oracle |
| P2 | the answer is -1 or between 0 and `m * n - 1` |
| P3 | with no walls the answer is between 0 and the Manhattan distance `m + n - 2` |
| P4 | the answer is 0 exactly for the 1x1 grid or when start and goal carry the same portal letter |
| P5 | stripping every portal to `'.'` never helps, and stays -1 when the answer is -1 |
| P6 | the two examples, on every arm |
| P7 | walling off the first interior `'.'` never helps |
| P8 | opening the first `'#'` never hurts a reachable goal |
| P9 | renaming the portal letters A -> B -> C -> A changes nothing |
| P10 | transposing the grid changes nothing |
| P11 | rotating 180 degrees (start and goal swapped, routes reversible) changes nothing, unless the goal is walled |
| P12 | the generated case is in the constraint domain: sides 1..6, rectangular, start not a wall, cells `'.'`, `'#'` or `'A'`..`'C'` |
| P13 | the arms agree with each other |
| P14 | a walled goal answers -1 unless it is also the start, and the 1x1 grid answers 0 |
| P15 | every 2x3, 1x5 and 5x1 grid over `'.'`, `'#'`, `'A'`, `'B'`, all arms against the oracle |

All 40,432 checks pass: `1000
cases: checksum 99680778, 40432
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200
grids of 120x120 generated in the
loop from the LCG (seed `3552`).
Each cell draws once: 15 draws in
100 are walls, 2 are portals with
the letter taken from the draw over
`'A'`..`'Z'`, the rest are open;
the start and goal cells are forced
open after their draws. Generation
is inside the timed region for
every implementation. Every
implementation prints `200 cases:
checksum 797090404`; that sink was
verified on the Kara bench program
run under the MIR interpreter and
compiled with `KARAC_AUTO_PAR=0
karac build --release`, the Rust
mirror (plain and
overflow-checks), the C mirror and
the Python mirror, and `bench.sh`
checks the compiled Kara sink
against the Rust, C and Go mirrors
before timing. The Go mirror is
untested here, no Go toolchain.

BENCHTAB

Measured by hand under the build
lock (load about 1.8-2.5,
sibling work on the same VM, so
medians are soft), one warmup then
medians of 5 whole-process runs
(Python 3): Kara 107 ms, Rust
126 ms (124 ms
overflow-checks), C 93 ms,
Python 3794 ms. Sinks identical
across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
</content>
