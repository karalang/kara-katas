# 3665. Twisted Mirror Path Count

Given an `m x n` binary grid, start at
`(0, 0)` and reach `(m - 1, n - 1)`;
both corners are `0`. At an empty cell
(`0`) you may move right or down.
Entering a mirror cell (`1`) deflects
the walk: arriving moving right forces
the next step down, and arriving moving
down forces the next step right. A path
is invalid if a deflection would exit
the grid, and a path cannot end on a
mirror. Count the paths that reach the
destination, modulo `1000000007`.

```
[[0,1,0],[0,0,1],[1,0,0]] -> 5
[[0,0],[0,0]] -> 2
[[0,1,1],[1,1,0]] -> 1
```

In the third example the only surviving
route goes right into the mirror at
`(0, 1)`, deflects down into the mirror
at `(1, 1)`, and deflects right into
the destination; going down first
deflects right into `(1, 1)` moving
right, and the next deflection exits the
grid.

**Constraints:** `2 <= m, n <= 500`,
cells `0` or `1`, start and destination
`0`. Each arm is
`fn unique_paths(grid: ref Vec[Vec[i64]])
-> i64` (the solution arm as
`Solution.unique_paths`; the brute arm
as `unique_paths_brute`). The arms also
answer degenerate cases outside the
constraints: an empty grid, a mirror
start or a mirror destination answers
`0`, and a lone empty cell answers `1`,
already there. Cells other than `1`
count as empty, and the grid is assumed
rectangular.

The direction of entry is the whole
state: it alone decides what a mirror
does next, and an empty cell forgets it
by pooling both entries. Every step
moves right or down, so arrivals at a
cell are settled before the cell is
reached in row-major order, and one
sweep counts everything. A mirror never
blocks a path outright -- it crosses the
two entry streams, rightward arrivals
leaving downward and downward arrivals
leaving rightward -- so paths die only
where a deflection points off the edge:
a mirror in the last row entered moving
right, or in the last column entered
moving down. Clearing a mirror can
therefore never lose paths, since every
forced step remains available as a
choice; the differential checks that
monotonicity directly.

## Approaches

The star arm pushes: two flat tables
count arrivals at each cell moving
right and moving down, seeded with one
arrival beside and below the start, and
one row-major sweep pushes each cell's
arrivals onward -- pooled both ways
from an empty cell, crossed from a
mirror, and simply not pushed where the
step would exit. The Solution arm pulls
instead, storing departures rather than
arrivals: the rightward departure of the
cell to the left and the downward
departure of the cell above are the
only arrivals a cell needs, so a scalar
carried along the row plus one rolling
row of downward departures is the whole
state, and each cell turns arrivals
into departures by its kind -- pooled
if empty, swapped if a mirror. The brute
arm is the statement literally: a
depth-first walk standing on a cell with
its entry direction, trying both steps
from an empty cell, taking the one
forced step from a mirror, and counting
one at the destination, with nothing
memoised. It assumes nothing about
sweeps or pooling, which is what lets it
validate the other arms' modelling of
the deflection; the price is time
exponential in the grid. The differential
checks all three against an independent
oracle: recursion with memoisation on
`(i, j, dir)`, the count of completions
from a cell entered in direction `dir`.

| file | mechanism |
|---|---|
| `unique_paths.kara` ★ | push DP: flat `right`/`down` entry tables (`Vec.filled(m * n, 0)`), one row-major sweep pooling empty cells and crossing mirrors; `O(mn)` time and space |
| `unique_paths_solution.kara` | the Solution template's arm: pull DP over departures, a scalar `right_dep` carried along the row and a rolling `down_dep` row, mirrors swapping the two departures; `O(mn)` time, `O(n)` space |
| `unique_paths_brute.kara` | literal definition: unmemoised DFS walk enumeration carrying the entry direction (0 start, 1 came right, 2 came down), forced step from a mirror, dead on exit; exponential time, `O(m + n)` stack |
| `differential.kara` | the three arms against an independent oracle (recursion with memoisation on `(i, j, dir)`, entry encoding 0 right / 1 down / 2 start -- no pushed tables, no pulled departures, no unmemoised enumeration), twenty-four properties in all, plus the structured harness cases, degenerate inputs, large empty and checkerboard grids, the 200 big-case grids, and the 1000 random cases |

Idiomatic probing notes. Flat entry
tables with `Vec.filled(m * n, 0)` and
i64 indexing `right[idx + 1]`, the
rolling-row departure swap, recursion
carrying an i64 entry direction, the
oracle's `mut ref Vec[i64]` memo with a
`-1` sentinel, triple-nested grid
literals `Vec[Vec[Vec[i64]]]` for the
harness cases, nested assignment
`grid[0][0] = 0` when clearing corners,
tuple returns `(i, j)` read back as
`fm.0`/`fm.1`, and `not corner` in a
boolean guard were all probed with
`karac check` and runs and work as
written; compound assignment on an
index (`t[1] += 5`, `grid[0][0] += 2`)
also works, though the arms write the
modular updates out in full. One natural
Rust-style form was probed and is
rejected with a guiding diagnostic:
`[0; 10]` as a `Vec` (the diagnostic
names `Vec.filled(10, 0)`). Guided
rejection, not a gap (classification:
none).

All three arms print the same 3 lines.
The first line is the three examples (5,
2, 1) plus extras, in order: an empty
3x3, the binomial count 6; both
off-corners mirrors in a 2x2, each
deflecting into the destination, 2; one
mirror beside the start, right or below
it, 2 each; a mirror right of the start
in a 2x3, killing the right-right
opening, 2; a mirror in the far top
corner of a 3x3, which only reroutes
paths and kills none, 6; a centre mirror
in a 3x3, 4; two mirrors along the top
of a 2x4, 2; empty 4x2 and 2x4 grids, 4
each; a mirror column under the start's
right neighbour in a 3x4, 4; a mirror
pair across the middle row of a 3x3, 3;
a mirror column beside the start in a
3x2, 2; a mirror column above the
destination in a 3x3, 5; mirrors right
of and below the start in a 3x3, 4;
three mirrors clustered in a 4x4, 8;
already at the destination, 1; a single
empty row and a single empty column, 1
each; a single row and a single column
blocked by a mirror, whose deflection
exits the grid, 0 each; three mirrors
along the top of a 2x5, 2; and an empty
5x5, 70: `5 2 1 6 2 2 2 2 6 4 2 4 4 4 3
2 5 4 8 1 1 1 0 0 2 70`; a big case
folding 200 deterministic 7x7 grids,
cell `(i, j)` a mirror when
`(3i + 7j + 5t) % 4 == 0` for `t` in
`0..200`, corners cleared after the
pattern is laid (`big case: checksum
254217849`); and 1000 random cases from
the LCG (seed `3665`: `m` and `n`
uniform in `2..5`, drawn in that order,
then each cell row by row a mirror when
its draw `% 3 == 0`, corners cleared
after drawing, with 56 answers of 0 and
944 nonzero) (`1000 random cases:
checksum 159122958`). Every checksum
folds an answer as `check = (check * 131
+ answer) % 1000000007`.
`unique_paths.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle is recursion with memoisation
on `(i, j, dir)` -- the count of
completions from a cell entered moving
in direction `dir` (0 moving right, 1
moving down, 2 the start) -- sharing no
mechanism with any arm: no pushed entry
tables as in the star arm, no pulled
departures or rolling row as in the
Solution arm, and no unmemoised walk
enumeration as in the brute arm, whose
entry encoding (1 right, 2 down) is
deliberately not the oracle's. Cases are
1000 random cases from the LCG (seed
`3665`, the same generation as the
harness), the 200 deterministic big-case
grids, the structured harness cases,
degenerate inputs (empty grid and row,
lone cells, single rows and columns,
mirror start and destination), and large
grids: empty 30x30 and 60x60 grids
against the binomial count modulo
`1000000007`, where the count wraps many
times over, and a 40x40 checkerboard,
star and Solution arms against the
oracle (the brute arm is not fed the
large grids; it enumerates walks). The
checksum folds in each oracle answer as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, `5`, `2` and `1` |
| P6 | the answer is a residue, 0..1000000006 |
| P7 | no more paths than move sequences, the binomial bound |
| P8 | transposing the grid changes nothing |
| P9 | clearing every mirror gives the binomial count |
| P10 | clearing a mirror never loses paths |
| P11 | adding a mirror never gains paths |
| P12 | every non-corner cell a mirror agrees with the oracle |
| P13 | a checkerboard of mirrors agrees with the oracle |
| P14 | a lone mirror right of the start forbids exactly the right-right opening |
| P15 | a lone mirror below the start forbids exactly the down-down opening |
| P16 | a lone mirror left of the destination kills exactly the paths reaching it moving right |
| P17 | a lone mirror above the destination kills exactly the paths reaching it moving down |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate inputs and large grids, arms against the oracle and the binomial count |
| P22 | the 200 big-case grids, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | zero and nonzero answers both actually occur among the random cases (56 and 944) |

All 18,727 checks pass: `1000 cases:
checksum 159122958, 18727 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 100 cases
generated in the loop. Each case is a
100x100 binary grid with cell values
drawn from the LCG seeded `3665`
(`state = (state * 1103515245 + 12345)
% 2147483648`, `draw = state / 65536`),
a cell a mirror when `draw % 3 == 0`,
row by row, continuing across cases,
with the start and destination corners
cleared after drawing. Every case runs
the full push sweep over both entry
tables; there is no early exit, so every
case does the full work whether or not
many paths survive. Generation is inside
the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans)
% 1000000007`. Every implementation
prints `100 cases: checksum 705147595`;
that sink was verified on the Kara bench
source (`karac check` and
`karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and
the Python mirror. The C mirror keeps
the grid and the two entry tables in
fixed static arrays, where the other
mirrors allocate theirs; the sweep
itself is the same. The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB


Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~6.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 21 ms |
| Rust (`rustc -O`) | 50 ms |
| Rust (`rustc -O`, overflow-checks) | 52 ms |
| C (`clang -O3`) | 17 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.18 s |
