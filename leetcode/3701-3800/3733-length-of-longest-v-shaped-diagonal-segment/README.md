# 3733. Length of Longest V-Shaped Diagonal Segment

Given an `n x m` grid whose cells each
hold `0`, `1` or `2`, a V-shaped
diagonal segment starts with `1`,
continues with the infinite sequence `2,
0, 2, 0, ...`, runs along one diagonal
direction, and makes at most one
clockwise 90-degree turn to another
diagonal direction while maintaining the
sequence. Return the length of the
longest such segment, or `0` if none
exists.

```
grid = [[2,2,1,2,2],[2,0,2,2,0],
        [2,0,1,1,0],[1,0,2,2,2],
        [2,0,0,2,2]] -> 5
grid = [[2,2,2,2,2],[2,0,2,2,0],
        [2,0,1,1,0],[1,0,2,2,2],
        [2,0,0,2,2]] -> 4
grid = [[1,2,2,2,2],[2,2,2,2,0],
        [2,0,0,0,0],[0,0,2,2,2],
        [2,0,0,2,0]] -> 5
grid = [[1]] -> 1
```

**Statement and examples verified**
against the official LeetCode problem
page (read 2027-01-01): the four
examples above are the official ones,
with the official explanations --
example 1 runs `(0,2) -> (1,3) ->
(2,4)`, turns clockwise at `(2,4)` and
continues `(3,3) -> (4,2)`; example 2
runs `(2,3) -> (3,2)`, turns at `(3,2)`
and continues `(2,1) -> (1,0)`; example
3 is the straight diagonal `(0,0) ->
(1,1) -> (2,2) -> (3,3) -> (4,4)` with
no turn; example 4 is the single cell.
Official constraints: `1 <= n, m <= 500`
and `grid[i][j]` is `0`, `1` or `2`.
Each arm takes `grid: ref Vec[Vec[i64]]`
and returns `i64` (the Solution arm as
`Solution.len_of_v_diagonal`, the brute
arm as `len_of_v_diagonal_brute`). The
arms also answer outside those bounds:
an empty grid, or one with an empty
first row, answers 0.

Directions are numbered clockwise -- 0 =
SE `(1, 1)`, 1 = SW `(1, -1)`, 2 = NW
`(-1, -1)`, 3 = NE `(-1, 1)` -- so the
clockwise turn from `d` is `(d + 1) % 4`
(rows increase downwards; example 1's
SE-to-SW and example 2's SW-to-NW are
both `+1` in this numbering). The traps
are turning counterclockwise instead
(one structured case would answer 5 with
a counterclockwise turn but correctly
answers 3), restarting the `2, 0`
pattern after the turn (the sequence is
maintained across it, so what follows
the turn cell is forced by the total
length so far), expecting `2` at every
step, and treating a mid-segment `1` as
a match (only position 0 holds `1`; odd
positions hold `2` and even positions
past 0 hold `0`). A single row or column
can only answer 1 however the sequence
reads along it, because every step is
diagonal; an all-`1` grid answers 1 and
a grid with no `1` answers 0. Length
parity is load-bearing state: the next
value is forced by the length so far
(odd length -> next is `2`, even -> next
is `0`), so a shorter segment of the
other parity can extend where the
longest cannot.

## Approaches

The star arm is directional DP tables,
one pass per (turned, direction) pair:
`tab[d][turned][p][cell]` is the longest
segment ending at the cell whose last
step is along `d`, which has turned iff
`turned` is 1, and whose length has
parity `p`. An unturned segment can
start fresh at any `1`; a turned segment
extends either a turned segment along
the same `d` or an unturned segment
along `(d + 3) % 4` ending at the
previous cell, that second case being
the turn itself. Each pass visits cells
in the order `d` moves so the previous
cell is final, and unturned passes run
first because turned entries read
unturned entries of another direction.
The Solution arm is memoized DFS over
(cell, direction, turned, expected
value): 0 out of bounds or on a value
mismatch, else 1 plus the best of
continuing straight and, if the turn is
unspent, turning clockwise at that cell;
every `1` is tried as a start in all
four directions. The brute arm
enumerates candidates literally by start
cell, initial direction, first-leg
length and second-leg length (second leg
0 is the no-turn segment), extending
each leg while cells match their
position's sequence value. The
differential oracle keeps an explicit
stack of partial segments (cell,
direction, turned, length) seeded from
every `1` and extends them one step at a
time -- no DP table, no memo, no leg
enumeration.

| file | mechanism |
|---|---|
| `length_of_longest_v_shaped_diagonal_segment.kara` ★ | directional DP tables over (direction, turned, length parity), one pass per pair; `O(n * m)` time and space |
| `length_of_longest_v_shaped_diagonal_segment_solution.kara` | memoized DFS over (cell, direction, turned, expected value), 24 states per cell; `O(n * m)` |
| `length_of_longest_v_shaped_diagonal_segment_brute.kara` | literal enumeration by start, direction, first-leg and second-leg length; `O(n * m * min(n, m)^2)` worst case |
| `differential.kara` | three arms against an explicit partial-segment stack oracle; structured cases, every 3x3 grid over {0, 1, 2}, 200 big cases, 1000 random cases, scale cases |

Idiomatic probing notes. `Vec[Vec[i64]]`
grid indexing `grid[i][j]`,
`Vec[Vec[Vec[i64]]]` case literals, a
flat `Vec[i64]` table with computed
slots, direction-order index flips (`i =
n - 1 - ti` when the direction moves
up), a recursive helper taking `memo:
mut ref Vec[i64]` with `-1` as the
uncomputed sentinel, nested `while true`
loops with `break` on the first
mismatching cell, 5-tuples `(i64, i64,
i64, i64, i64)` as stack entries popped
with `stack.remove(stack.len() - 1)`,
and `continue` were probed with `karac
check` and runs and work as written. The
kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in this karac (kara-wt-
kata, checked `--help` 2027-01-01); the
mend loop here is `karac check
--output=json` plus `karac fix` on
copies of the star arm in `/tmp` with
likely user mistakes introduced. Three
probes were run. (1) Python length,
`len(grid)` for `grid.len()`:
`error[E0100]: undefined name 'len':
'len' is a method: 'v.len()'`, with a
machine-applicable fix to `grid.len()`;
`karac fix` applies it and the fixed
copy checks and runs byte-identical. (2)
Python range, `for d in range(4)`:
`error[E0100]: 'range(n)' is Python:
Kara writes the range '0..n' ...`, with
a machine-applicable fix to `0..4`;
`karac fix` applies it and the fixed
copy checks and runs byte-identical. (3)
Python maximum, `ans = max(ans, 1)` for
the explicit comparison: this checks and
runs byte-identical as written, with no
diagnostics at all -- `max` is accepted.
All three mistakes are either accepted
or diagnosed with the exact checking
spelling and a fix that lands it, so
there are no gap candidates. Gaps filed:
none; duplicate: none (no gap candidates
arose, so no ledger search was needed);
unfiled: none.

All three arms print the same 3 lines:
the structured cases `5 4 5 1 0 0 0 1 1
1 2 1 3 3 3 6 0 0 3 3 1`, a big case of
200 generated 24x24 grids (values in
0..2; LCG seed 3733; answers range
6..12) (`big case: checksum 888270084`),
and 1000 random cases (rows and columns
each in 1..8, values in 0..2, seed
fresh; 286 answers are at least 4)
(`1000 random cases: checksum
548692386`). The structured cases after
the four examples are: `[[0]]` and
`[[2]]` and a no-`1` grid (0), an
all-`1` grid (1), a single row and a
single column spelling the sequence (1
each), `[[1,0],[0,2]]` (2), a diagonal
`0` where `2` is due (1), `1, 2, 2` on
the diagonal rescued by turning to a `0`
(3), a straight `1, 2, 0` (3), the
counterclockwise-turn trap (3, not 5),
the 6x6 row-pattern grid (6), the empty
grid and `[[]]` (0), NW and NE starts (3
each), and a `0` where the second cell
must be `2` (1). The checksum fold is
`((check * 131 + ans) % 1000000007 +
1000000007) % 1000000007`, so every
language agrees. `length_of_longest_v_sh
aped_diagonal_segment.py` mirrors the ★
arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the partial-segment stack oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is 0 iff no cell holds `1`, is at most `2 * min(n, m) - 1`, and is invariant under 180-degree rotation (which preserves clockwise turns; a transpose or mirror would not) |
| P6 | the LeetCode examples and structured cases: 5, 4, 5, 1, 0, 0, 0, 1, 1, 1, 2, 1, 3, 3, 3, 6, 0, 0, 3, 3, 1 |
| P7 | every 3x3 grid over {0, 1, 2} (19683 grids), exhaustively |
| P8 | the 200 big cases fold to 888270084, answers ranging 6..12 (arms agree; no oracle at 24x24) |
| P9 | the 1000 random cases fold to 548692386 |
| P10 | 286 of the random answers are at least 4 |
| P11 | the star arm is deterministic |
| P12-P15 | scale: the row-pattern grid (row 0 all `1`s, odd rows `2`s, even rows past 0 all `0`s) of size `s` answers `s` -- 500x500 through the star arm, 200x200 through the Solution arm, 60x60 through the brute arm, and the oracle on the 6x6 pattern |

The row-pattern answer is exact: a
segment starting in row 0 and moving
down every step (SE then SW, say)
matches the sequence for `s` cells, and
none can be longer -- the first leg must
move down (the only `1`s are in row 0),
so either both legs move down and rows
strictly increase, or the legs are SW
then NW and columns strictly decrease;
either way the length is at most `s`.

All 146,763 checks pass: `1000 cases:
checksum 548692386, 146763 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 cases
generated in the loop, each a 40x40 grid
with values in 0..2, LCG seeded 3733
continuing across cases; generation is
inside the timed region. Every
implementation prints `200 cases:
checksum 390296351`, verified on Kara
(`karac check` and `karac run`), Rust
(with and without overflow checks), C
and Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 45 ms |
| Rust (`rustc -O`) | 39 ms |
| Rust (`rustc -O`, overflow-checks) | 44 ms |
| C (`clang -O3`) | 31 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.46 s |
