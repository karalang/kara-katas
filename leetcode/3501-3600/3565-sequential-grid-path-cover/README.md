# 3565. Sequential Grid Path Cover

You are given an `m x n` grid and an
integer `k`. Exactly `k` cells carry
the values `1` through `k`, each
exactly once, and every other cell is
`0`. Return a path that visits every
cell exactly once, moving only to
four-neighbours (up, down, left,
right), starting anywhere, and that
visits the numbered cells in ascending
order: `1` first, then `2`, and so on
up to `k`. The answer is the list of
`[row, col]` pairs in visit order. If
several valid paths exist, any one is
accepted; if none exists, return an
empty list.

```
grid = [[1,0,0],[0,0,2],[0,0,0]], k = 2
  -> [[0,0],[0,1],[0,2],[1,2],[2,2],
      [2,1],[1,1],[1,0],[2,0]]
grid = [[1,3,2],[4,0,0],[0,0,0]], k = 4
  -> []
grid = [[1,0,0],[0,2,0],[0,0,3]], k = 3
  -> [[0,0],[0,1],[0,2],[1,2],[1,1],
      [1,0],[2,0],[2,1],[2,2]]
```

In the first example the path walks
the top row, meets `2` at `(1,2)`
after `1` at `(0,0)`, and snakes
through the remaining cells. In the
second, `1`, `3`, `2` fill the top row
and `4` sits below the `1`: any
covering path meets the numbered cells
out of order, so there is no path. The
third is the diagonal `1`, `2`, `3`,
covered by walking the top row,
stepping onto the centre `2`, and
finishing along the bottom row to `3`.

**Constraints:** the official
statement is premium, so the semantics
above and the size bound are as
reported by public mirrors of the
problem: the grid is small (at most `6
x 6`), `0 <= grid[i][j] <= k`, and
each value `1..k` appears exactly
once. The examples above are
illustrative and verified by the arms
and the differential validator, not
quoted from the official statement.
Each arm is `fn find_path(grid: ref
Vec[Vec[i64]], k: i64) ->
Vec[Vec[i64]]` (the solution arm as
`Solution.find_path`; the brute arm as
`find_path_brute`), keeping LeetCode's
own method name (`findPath`) for the
question. The arms also answer an
empty path for an empty grid or empty
first row, and handle `k = 0` (no
numbered cells, any Hamiltonian path),
as generalities.

## Approaches

This is a Hamiltonian path problem
with one extra piece of state: the
next numbered value that may be
entered. That state is also the main
pruning tool, because a step may enter
only a `0` cell or the cell carrying
exactly that next value -- every later
number is temporarily a wall. A start
cell likewise must be valued `0` or
`1`. Beyond the gate, the arms differ
in how they search: the star arm
prunes branches that strand cells, the
Solution arm orders moves by the
Warnsdorff heuristic, and the brute
arm enumerates covering paths
literally and checks the numbered
order only at the end, so the
differential can check all three
against a subset-DP oracle and an
independent path validator. Because
any valid path is accepted, the arms
may return different paths; nothing in
the harness or differential compares
paths directly (see below).

| file | mechanism |
|---|---|
| `find_path.kara` ★ | gated backtracking with pruning: starts row-major over cells valued 0 or 1, directions up/right/down/left, a step entering only a 0 cell or the next numbered cell; after each placement, prune when some unvisited cell is unreachable from the head through unvisited cells (connectivity, numbered cells counted passable), or when an unvisited cell has no enterable neighbour, or two unvisited cells have exactly one such neighbour (both would have to be the final cell), or the unique such cell's sole neighbour is the head with more than one cell remaining (dead ends) |
| `find_path_solution.kara` | the Solution template's arm: Warnsdorff-ordered DFS with the same gate and starts but no pruning; candidate moves are sorted by onward degree (enterable unvisited neighbours of the candidate, fewest first, direction order breaking ties), so constrained cells are visited before they strand; backtracking still tries every candidate |
| `find_path_brute.kara` | the statement literally: every cell as a start, every unvisited four-neighbour as a step, no gate and no pruning; only a complete covering path is checked, its numbered cells in visit order having to read exactly 1..k |
| `differential.kara` | the three arms against an independent subset-DP oracle (`dp[mask][last]`, the next numbered value forced by the count of numbered cells in `mask`) and an independent validator (coverage, adjacency, numbered order), fourteen more properties, and an exhaustive sweep of every ordered placement of 1..3 on a 3x3 plus the structured harness cases |

Idiomatic probing notes. Probed and
working as written: recursion carrying
`visited: mut ref Vec[bool]` and
`path: mut ref Vec[Vec[i64]]`, called
with `mut visited, mut path`;
`Vec.filled(m * n, false)` for the
visited and flood-fill tables;
`stack.pop().unwrap()` for the
connectivity flood; a
`Vec[(Vec[Vec[i64]], i64)]` of harness
cases read as `cases[i].0` and
`cases[i].1` -- destructuring `let
(grid, k) = cases[i]` fails with
`error[E_INDEX_MOVE_NON_COPY]` because
the tuple is not `Copy`, so the fields
are read in place; `moves.sort()` on
`Vec[(i64, i64, i64)]` ordering
Warnsdorff candidates by (onward
degree, direction, cell)
lexicographically; tuple returns
`(i64, i64)` for direction steps and
`(Vec[Vec[i64]], i64)` for generated
cases; and in the differential, `1 <<
total`, `mask & (1 << u)` and `mask |
(1 << v)` for the subset DP,
`dr.abs()` in the validator's
adjacency check, and `p0[i].clone()`
where a path element must be copied
out of the vector (a plain
`short.push(p0[i])` fails with
`error[E0515]`, cannot move a
non-`Copy` value out of a collection
element). No silent workarounds were
needed: every construct in the arms is
the natural spelling probed above. One
documented gap: the official examples
and exact constraint bounds could not
be read from the premium statement, so
the examples here are illustrative
(verified valid / impossible by the
validator and oracle) and the size
bound is the mirrors' "at most 6 x 6";
the arms themselves impose no size
limit beyond the exponential search.

All three arms print the same 3 lines.
Because any valid path is accepted and
the arms search in different orders,
the harness prints only canonical
quantities: the returned path's
length, which is `m * n` when a path
exists and `0` when none does. The
first line is the three examples above
(lengths `9`, `0`, `9`) plus extras:
`[[1]]` k = 1, `[[0]]` k = 0,
`[[2,1]]` k = 2, `[[1,2,3,4]]` k = 4,
`[[1,3,2,0]]` k = 3 (no path), a 2x2
of zeros k = 0, `[[2,0],[0,1]]` k = 2,
a 2x4 with 1 and 2 at opposite ends, a
3x3 with 1 in the centre and 2 in a
corner, `[[3,0,1],[0,0,0],[0,2,0]]` k
= 3, `[[1,2],[3,4]]` k = 4 and
`[[4,3],[2,1]]` k = 4 (both no path),
a 4x4 whose first row is `1 2 3 4`
with k = 4, and a 3x3 with only a
central 1, in order: `9 0 9 1 1 2 4 0
4 4 8 9 9 0 0 16 9`; a big case
folding the canonical length of every
ordered placement of 1..4 on a 3x3
(3024 placements, many with no path)
and every ordered placement of 1..3 on
a 3x4 (1320 placements) (`big case:
checksum 481410124`); and 1000 random
cases from the LCG (seed `3565`: a
shape drawn from eight small shapes of
at most twelve cells, `k` uniform in
`1..min(5, m * n)`, cells shuffled by
Fisher-Yates draws and 1..k placed on
the first k shuffled cells, small
enough for the brute arm) (`1000
random cases: checksum 190049525`).
Every checksum folds the canonical
length as `check = (check * 131 + got
% 1000000007 + 1) % 1000000007`.
`find_path.py` mirrors the ★ arm with
the identical deterministic search
order (same starts, directions, gate
and prunes, so the same path, not
merely a valid one) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms, an independent oracle
and an independent validator. The
oracle is subset dynamic programming:
`dp[mask][last]` records whether the
cells of `mask` can be walked in some
order ending at `last` respecting the
value gate, where the next numbered
value is one plus the count of
numbered cells already in `mask`;
transitions extend `mask` by one
enterable neighbour, and a path exists
exactly when a full-mask state is
reachable with every number visited.
No gated DFS (the star arm), no
Warnsdorff ordering (the Solution
arm), no literal complete-path check
(the brute arm). The validator checks
a returned path on its own terms:
length `m * n`, every cell in bounds
and visited exactly once, consecutive
cells four-adjacent, and numbered
cells met in the order 1..k. Since any
valid path is accepted, paths are
never compared across arms; each arm
must agree with the oracle on
existence and pass the validator (or
be empty exactly when the oracle says
no path exists), and the checksum
folds only the canonical quantity, the
oracle's existence times `m * n`.
Cases are 1000 random grids from the
LCG (seed `3565`, the same generation
as the harness), plus an exhaustive
sweep of every ordered placement of
1..3 on a 3x3 (504 placements) and the
structured harness cases; the one 4x4
structured case (sixteen cells) is
checked by validation and arm
agreement only, the subset oracle
being kept to at most twelve cells.

| | property |
|---|---|
| P1 | existence agrees with the subset-DP oracle, on every arm |
| P2 | each arm's path passes the independent validator, or is empty exactly when the oracle says no path exists |
| P3 | canonical lengths: every arm returns length `m * n` or 0 |
| P4 | the arms agree with each other on existence (their paths may differ) |
| P5 | the three examples, lengths 9, 0, 9, and the first example's path validates |
| P6 | transposing the grid preserves existence, by oracle and by the star arm |
| P7 | dropping every number (k = 0) always has a valid path |
| P8 | keeping only the 1 (k = 1) always has a valid path |
| P9 | a returned path starts on a cell valued 0 or 1 |
| P10 | each generated case is in the valid domain: at most twelve cells, k in 1..min(5, m * n), each of 1..k exactly once, the rest 0 |
| P11 | dropping the last number preserves existence |
| P12 | the canonical length folded by the harness is the oracle's existence times `m * n` |
| P13 | the validator rejects a truncated path |
| P14 | for k >= 2, a valid path never ends on the 1 cell |
| P15 | every ordered placement of 1..3 on a 3x3, plus the structured cases, all arms against the oracle and validator |

All 30,728 checks pass: `1000 cases:
checksum 190049525, 30728 checks over
3 arms: 0 failures`. The checksum
folds in each oracle canonical length
as in the harness.

## Benchmarks

The bench runs the ★ arm on 4,000
grids of 4x5 generated in the loop
from the LCG (seed `3565`): `k`
uniform in 1..4, the twenty cells
shuffled by Fisher-Yates draws and
1..k placed on the first k shuffled
cells. Generation is inside the timed
region for every implementation. The
sink folds each result as `got = 0`
for no path, else `path length * 1000
+ first cell id * 40 + last cell id`
(cell id `row * 5 + col`); unlike the
harness this uses the actual first and
last cells, which is sound here
because every bench mirror runs the
identical deterministic search order
as the star arm, so all of them find
the same path. Every implementation
prints `4000 cases: checksum
90021824`; that sink was verified on
the Kara bench source (via `karac
__mir-run`), the Rust mirror (`rustc
-O`), the C mirror (`clang -O3`) and
the Python mirror, and `bench.sh`
checks the compiled Kara sink against
the Rust, C and Go mirrors before
timing. The Go mirror is untested, no
Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 467 ms, Rust 439 ms (445 ms overflow-checks), C 298 ms, Python 15940 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
