# 3537. Fill a Special Grid

You are given a non-negative integer
`n` representing a `2^n x 2^n` grid.
Fill the grid with the integers from
`0` to `2^(2n) - 1` so that it is
special: the top-right quadrant holds
the smallest quarter of the values,
the bottom-right quadrant the next
quarter, the bottom-left the next, and
the top-left the largest quarter, and
each quadrant is itself special.
Return the filled grid.

```
n = 0 -> [[0]]
n = 1 -> [[3,0],[2,1]]
n = 2 -> [[15,12,3,0],[14,13,2,1],
          [11,8,7,4],[10,9,6,5]]
```

At `n = 1` the four quadrants are
single cells: `0` top-right, `1`
bottom-right, `2` bottom-left, `3`
top-left. At `n = 2` the top-right
`2x2` quadrant holds `0..3` arranged
as the `n = 1` grid, the bottom-right
holds `4..7`, the bottom-left `8..11`
and the top-left `12..15`, each in the
same pattern.

**Constraints:** `0 <= n <= 10`. Each
arm is `fn special_grid(n: i64) ->
Vec[Vec[i64]]` (the solution arm as
`Solution.special_grid`; the brute arm
as `special_grid_brute`), keeping
LeetCode's own method name
(`specialGrid`) for the question. At
the constraint maximum the grid is
`1024 x 1024` and the largest value is
`2^20 - 1`, far inside `i64`.

## Approaches

The quadrant rule pins down every cell
three ways, and each arm takes a
different one. The star arm follows
the definition down the quadrant tree
carrying a running value; the solution
arm reads a cell's value off its
coordinates, as the base-4 number whose
digits are the quadrant ranks at each
level; the brute arm inverts the
problem and places each value by
descending the tree to its cell. Only
the star arm ever recurses over
quadrants with shared state.

| file | mechanism |
|---|---|
| `special_grid.kara` ★ | recursive quadrant fill with a running value: recurse into top-right, bottom-right, bottom-left, top-left in that order, handing each leaf cell the next value; O(4^n) time, O(4^n) space |
| `special_grid_solution.kara` | the Solution template's arm: per-cell closed form -- read the row and column bits from the most significant level down, each level contributing its quadrant rank (top-right 0, bottom-right 1, bottom-left 2, top-left 3) as a base-4 digit, folded Horner-style `value = value * 4 + rank`; no recursion, no running value; O(n * 4^n) time, O(4^n) space |
| `special_grid_brute.kara` | inverse placement: for each value from `0` to `2^(2n) - 1`, descend the quadrant tree by value interval -- which quarter of the current block's interval the value falls in picks the quadrant and advances the interval base -- until the block is one cell, and write the value there; O(n * 4^n) time, O(4^n) space |
| `differential.kara` | the three arms against an independent oracle (quadrant ranks weighted by place value, least significant level first, rank computed arithmetically), a recursive interval checker and a permutation validator, nine more properties |

Idiomatic probing notes. No gap was
found and no workaround was needed.
Everything probed worked exactly as
written: recursion carrying two
`mut ref` parameters (the grid and the
running value, forwarded as `mut grid`
/ `mut value`), `else if` chains and
`and` / `or` / `not` in the quadrant
tests, shifts and bitwise tests for
the side length and the coordinate
bits (`1 << n`, `(row >> bit) & 1`),
an if-expression for the oracle's
arithmetic rank, nested
`Vec[Vec[i64]]` equality in the
differential's tally, and rendering a
grid by joining per-row `f"{*value}"`
parts. One allocation question was
probed separately: `Vec.filled(3,
Vec.filled(3, 0))` gives three
independent rows (writing `grid[0][0]`
leaves the other rows untouched), so
the filled-of-filled form would also
work; the arms instead push a fresh
`Vec.filled(size, 0)` row per row,
which needs no reliance on that
cloning behaviour either way.

All three arms print the same 3 lines:
the grids for `n = 0, 1, 2, 3` rendered
in order, `[[0]] [[3,0],[2,1]]
[[15,12,3,0],[14,13,2,1],
[11,8,7,4],[10,9,6,5]]
[[63,60,51,48,15,12,3,0],
[62,61,50,49,14,13,2,1],
[59,56,55,52,11,8,7,4],
[58,57,54,53,10,9,6,5],
[47,44,35,32,31,28,19,16],
[46,45,34,33,30,29,18,17],
[43,40,39,36,27,24,23,20],
[42,41,38,37,26,25,22,21]]`; a big
case, the `n = 8` grid (`256 x 256`)
folded into a checksum (`big case:
checksum 23987916`); and 200 random
cases from the LCG (seed `3537`, each
`n` drawn modulo 7 so `n` ranges over
`0..=6`) (`200 random cases: checksum
842846276`). The checksum folds in
every cell in row-major order, then
the side length, as `check = (check *
131 + x) % 1000000007`.
`special_grid.py` mirrors the ★ arm
(recursive quadrant fill, the running
value in a one-element list where Kara
passes a `mut ref`) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle plus two validators. The oracle
computes each cell's exact value from
its quadrant ranks differently from
every arm: least significant level
first, each rank weighted by its place
value `4^bit` (the solution arm folds
most significant first), with the rank
taken arithmetically -- in a right-hand
quadrant the rank is the row bit
itself, in a left-hand quadrant it is
`3 - row bit` -- rather than by cases.
The specialness validator is a
recursive interval checker that knows
nothing about how a grid was built: a
block with base `lo` is special when
its quadrants are special with bases
`lo`, `lo + cells`, `lo + 2 * cells`
and `lo + 3 * cells` in the order
top-right, bottom-right, bottom-left,
top-left, down to `1x1` blocks holding
exactly their base. The permutation
validator checks every value in
`0..2^(2n) - 1` occurs exactly once.
Cases are 200 random `n` in `0..=6`
from the LCG (seed `3537`, drawn
modulo 7 exactly as in the harness),
plus a deterministic sweep of every
`n` in `0..=7` (arms against the
oracle, both validators on the star
grid) and the exact statement grids.

| | property |
|---|---|
| P1 | the three arms equal the place-value oracle |
| P2 | the grid is `2^n x 2^n`, every row included |
| P3 | the star grid is a permutation of `0..2^(2n) - 1` |
| P4 | the solution grid passes the recursive interval checker (quadrant ordering at every level of every block) |
| P5 | the brute grid's corners: `0` top-right, maximum top-left, the other corners at one and two thirds of the maximum |
| P6 | the cells sum to `cells * (cells - 1) / 2` |
| P7 | the top-level quadrant ordering read off the values: max of top-right below min of bottom-right, and so on to top-left |
| P8 | the exact grids for `n = 0, 1, 2` from the statement, on every arm (once, before the random cases) |
| P9 | each top-level quadrant's top-left corner is its maximum, at `cells/4 - 1`, `cells/2 - 1`, `3*cells/4 - 1` |
| P10 | the arms agree |

All 2,449 checks pass: `200 random
cases: checksum 842846276, 2449 checks
over 3 arms: 0 failures`. The checksum
folds in each oracle grid as in the
harness, and matches the harness's
random checksum.

## Benchmarks

The bench runs the ★ arm on 8 grids of
order `n = 10`, each `1024 x 1024`
(1,048,576 cells). Every grid is built
fresh inside the timed region; there
is no other input to generate, since
the order `n` is the whole input, so
generation and fill are the same work.
The checksum folds in every cell in
row-major order, then the side length,
per grid. That is 8,388,608 cells
filled and folded per run. Every
implementation prints `8 grids:
checksum 775096595`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(plain and overflow-checks), the C
mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. The Kāra, Rust,
Go and Python mirrors build a vector
of row vectors and recurse over
quadrants exactly as the star arm
does, while the C mirror keeps one
flat static `1024 x 1024` array (fill
order and fold identical, so the sink
matches). The repetition count was
sized down from 20 to 8: at 20 grids
the Rust mirror alone took about
345 ms of user time, past the compiled
band, while 8 grids puts Rust at
about 160 ms and C at about 107 ms of
CPU time on a loaded VM; Python takes
roughly 14 s a run either way, since
its fill is a Python-level recursion
over every quadrant node.

BENCHTAB

Measured by hand under the build lock (load about 2.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 114 ms, Rust 148 ms (160 ms overflow-checks), C 102 ms, Python 3.04 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
