# 1778. Shortest Path in a Hidden Grid

This is an interactive problem. There is a hidden grid, and a
robot starts at some cell and wants to reach a target cell. The
grid is not given; instead a `GridMaster` object answers three
questions about the robot's current cell:

- `canMove(direction)` — whether the robot can move in
  `direction` (`'U'`, `'D'`, `'L'`, `'R'`); a move is possible
  when the neighbouring cell exists and is not blocked.
- `move(direction)` — move the robot one cell in `direction`;
  returns whether the move happened.
- `isTarget()` — whether the robot's current cell is the target.

Return the minimum distance from the start cell to the target
cell, or `-1` if the target cannot be reached. The robot may
probe and move freely while exploring; only the distance counts.

```
[[1,2],[-1,0]]                 ->  2
[[0,0,-1],[1,1,1],[2,0,0]]     ->  4
[[-1,0],[0,2]]                 ->  -1
```

**Constraints:** `1 <= n, m <= 500` in the original, with exactly
one start and one target cell. The harness encoding of the hidden
grid is `-1` start, `0` blocked, `1` empty, `2` target; the grid
is used only to build the master (and by the brute oracle, which
reads it directly and is therefore not a legal interactive
solution). The harness big line is a 200x200 snake (even rows
fully open, odd rows a single alternating connector, 20100 open
cells in one corridor); the bench uses 200x200 random grids.

Each arm is `fn find_shortest_path(grid: Vec[Vec[i64]]) -> i64`
(the solution arm as `Solution.find_shortest_path`, taking
`own Vec[Vec[i64]]`), building its `GridMaster { grid, r, c }`
internally and exploring through `can_move` / `move` /
`is_target` with `char` directions only.

## Approaches

| file | mechanism |
|---|---|
| `find_shortest_path.kara` ★ | iterative DFS exploration through the master in relative coordinates (start = `(0, 0)`): explicit frame stack, discovered cells in a `Map[(i64, i64), i64]`, backtrack with the reverse move; then BFS over the discovered map. O(cells) probes |
| `find_shortest_path_solution.kara` | the Solution template's arm: recursive DFS through the master, recording the best known distance per relative coordinate in a `Map` and pruning revisits that cannot improve it; the target's recorded distance is the answer |
| `find_shortest_path_brute.kara` | known-grid BFS **oracle** — reads the harness grid directly, which the interactive problem forbids; ground truth, not a legal solution. O(rows * cols) |
| `differential.kara` | the three arms against an independent relaxation oracle, bounds/parity/invariance properties |

Recursion depth is the design constraint on the big grid: a
recursive DFS down the 200x200 snake corridor is 20099 frames
deep. The ★ arm (and therefore the bench, in every language) is
iterative — the frame stack is a heap `Vec`, so depth is bounded
by memory, not the call stack. The solution arm keeps the
canonical recursive DFS; the MIR interpreter runs its 20099-deep
snake fine, but that depth is exactly what the ★ arm avoids for
native code and the Python mirror.

Ownership note: the ★ arm's bare `grid` parameter borrows, and
the master needs an owned grid, so it builds the master from
`grid.clone()` (the checker suggests exactly this or `own`); the
solution arm takes `own` and hands the grid over with no copy.
`mut ref self` methods, `char` direction literals, and tuple-key
`Map`/`Set` all work as written — no workarounds needed.

All three arms print the same 3 lines: LeetCode's three examples
plus `[[-1,2]]` and `[[1,-1,1],[1,0,1],[2,1,1]]`
(`2 | 4 | -1 | 1 | 3`); the 200x200 snake
(`200x200 snake: 20099`); and 2000 random grids of 2..7 x 2..7
with 30% blocked cells, start and target placed at distinct
drawn cells (`2000 random cases: checksum 458549818`, folding
`check = (check * 131 + ans + 2) % 1000000007` — the `+2` offset
keeps the `-1` unreachable answer positive in the fold).
`find_shortest_path.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
independent oracle: repeated relaxation (Bellman-Ford style) over
the known grid, no queue and no master. 1500 random grids of
2..9 x 2..9 with blocked density drawn from 0/15/30/45%. Every
case is drawn before any arm answers.

| | property |
|---|---|
| P1 | ★ arm = oracle |
| P2 | solution arm = oracle |
| P3 | brute arm = oracle |
| P4 | bounds: `-1`, or `1 <= ans <= open cells - 1` |
| P5 | parity: `ans` and the start-target Manhattan distance have the same parity |
| P6 | padding with a blocked border changes nothing |
| P7 | transposing the grid changes nothing |
| P8 | unblocking one drawn cell never hurts (reachable stays reachable, no longer) |

All 12,000 checks pass: `1500 cases: checksum 705446811, 12000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 rounds of a 200x200 random grid
(25% blocked, LCG-drawn, start `(0, 0)`, target `(199, 199)`):
iterative DFS exploration through the master, then BFS over the
discovered map. Every implementation prints `20 rounds of
200x200 random grid: checksum 109686473`. Rust and Go mirror the
tuple-key map (`HashMap<(i64, i64), i64>`, `map[[2]int64]int64`);
Python uses a dict of tuples; C keeps the discovered map and BFS
distances in flat arrays over relative coordinates offset by
+200, the C idiom for the bounded coordinate range.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
